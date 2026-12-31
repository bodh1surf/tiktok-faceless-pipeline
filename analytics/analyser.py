"""Analyser bot: what is working on @xnqds, from our own TikTok Studio numbers.

Run:  python analytics/analyser.py
Reads analytics/studio/snapshots.csv (Studio pulls, one row per video per pull)
and analytics/tracker.csv (what each video IS: style, length, sound, cover, hook, theme).
Writes analytics/latest.md (the ONE report; bot.py only collects public counts and draws trend.svg) and prints the headline.
The do-more / stop calls that come out of it are written by hand into
analytics/RULES-FROM-DATA.md after each run (that file is what every role reads).
"""
import csv, os, re, statistics as st
from collections import defaultdict
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
MIN_AGE_H = 24          # only judge videos at least this old
MIN_GROUP = 3           # a group smaller than this is never ranked: it's a story, not a result
BASE_N = 10             # each post is compared with the median of the 10 judged posts before it
HOLD_RATIO = 0.85       # views "hold" if recent median >= 85% of earlier median
FLOOR = 0.70            # ... and no recent post below 70% of earlier median


def f(x):
    try:
        return float(str(x).replace(',', ''))
    except (TypeError, ValueError):
        return None


def load():
    meta = {r['id']: r for r in csv.DictReader(open(os.path.join(HERE, 'tracker.csv'), encoding='utf-8'))}
    latest = {}
    for r in csv.DictReader(open(os.path.join(HERE, 'studio', 'snapshots.csv'), encoding='utf-8')):
        # merge pulls: newer non-empty values win, so a public-count pull keeps older Studio-only fields
        prev = latest.get(r['tid'], {})
        newer = not prev or r['pulled_utc'] >= prev['pulled_utc']
        merged = dict(prev)
        for k, v in r.items():
            if v not in ('', None) and (newer or merged.get(k) in ('', None)):
                merged[k] = v
        latest[r['tid']] = merged
    rows = []
    for tid, s in latest.items():
        m = meta.get(tid, {})
        v = f(s['views']) or 0
        L = f(m.get('length_s'))
        aw = f(s.get('avg_watch_s', ''))
        rows.append(dict(
            tid=tid, posted=s['posted_local'], age=f(s['age_h']) or 0, views=v,
            like_pct=100 * (f(s['likes']) or 0) / v if v else None,
            save_pct=100 * (f(s.get('saves', '')) or 0) / v if v and s.get('saves', '') else None,
            share_pct=100 * (f(s.get('shares', '')) or 0) / v if v and s.get('shares', '') else None,
            avg_watch=aw, watch_pct=100 * aw / L if aw and L else None,
            full=f(s.get('full_watch_pct', '')), follows=f(s.get('new_followers', '')), fyp=f(s.get('fyp_pct', '')),
            slot=s['posted_local'][-5:], length=L,
            length_b=None if L is None else ('<35s' if L < 35 else '35-55s' if L <= 55 else '56s+'),
            type=family(m.get('style', '')), sound=(m.get('sound') or '?').split(' @')[0][:40],
            cover=m.get('cover_style') or '?', look=m.get('look') or '?', series=m.get('series') or '-', hold3=f(s.get('hold_3s_pct', '')), theme=m.get('theme') or '?',
            hook=hook_kind(m.get('hook', '')),
            ai='AI label OFF' if 'AI label OFF' in m.get('notes', '') else 'AI label ON' if 'AI label ON' in m.get('notes', '') else '?',
        ))
    return sorted(rows, key=lambda r: r['posted'])


def family(style):
    s = style.lower()
    for key, name in (('motivxmab', 'motiv blue look'), ('money', 'money explainer'), ('people', 'people story'),
                      ('hype', 'growth hype'), ('growth', 'growth'), ('study', 'growth')):
        if key in s:
            return name
    return '?'


def hook_kind(h):
    h = h.strip().lower()
    tags = []
    if re.match(r"(you|your|you're|you'll)\b", h):
        tags.append('you-first')
    if re.search(r'\d|thousand|hundred|million|percent', h):
        tags.append('number')
    if '?' in h:
        tags.append('question')
    return '+'.join(tags) or 'statement'


def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None


def fmt(x, unit=''):
    return '-' if x is None else (f'{x:.0f}{unit}' if abs(x) >= 20 else f'{x:.1f}{unit}')


def table(rows, key):
    g = defaultdict(list)
    for r in rows:
        g[r[key]].append(r)
    out = [f'| {key} | posts | median views | avg watch s | watch % | likes % | saves % |', '|---|---|---|---|---|---|---|']
    small = {k: rs for k, rs in g.items() if len(rs) < MIN_GROUP}
    g = {k: rs for k, rs in g.items() if len(rs) >= MIN_GROUP}
    for k, rs in sorted(g.items(), key=lambda kv: -(med([r['views'] for r in kv[1]]) or 0)):
        out.append(f"| {k} | {len(rs)} | {fmt(med([r['views'] for r in rs]))} | {fmt(med([r['avg_watch'] for r in rs]))} | "
                   f"{fmt(med([r['watch_pct'] for r in rs]), '%')} | {fmt(med([r['like_pct'] for r in rs]), '%')} | "
                   f"{fmt(med([r['save_pct'] for r in rs]), '%')} |")
    if len(g) < 2:
        out = [f'_Nothing to compare: fewer than two groups with {MIN_GROUP}+ posts._', ''] + (out if g else [])
    if small:
        out += ['', f'Not ranked (under {MIN_GROUP} posts): ' + ', '.join(f'{k} ({len(rs)})' for k, rs in small.items()) + '.']
    return '\n'.join(out)


def holding(rows):
    """Are per-post views holding? Compare the last 3 judged posts with the 3 before."""
    v = [r['views'] for r in rows]
    if len(v) < 6:
        return None, 'not enough posts (need 6 judged posts)'
    early, late = st.median(v[-6:-3]), v[-3:]
    ok = st.median(late) >= HOLD_RATIO * early and min(late) >= FLOOR * early
    return ok, f'last 3 median {st.median(late):.0f} vs previous 3 median {early:.0f}'


def versus_last(rows):
    """{tid: views / median views of the BASE_N judged posts before it} (needs 5+ before it)."""
    out = {}
    for i, r in enumerate(rows):
        prev = [x['views'] for x in rows[max(0, i - BASE_N):i]]
        if len(prev) >= 5:
            out[r['tid']] = r['views'] / st.median(prev)
    return out


def followers():
    p = os.path.join(HERE, 'studio', 'followers.csv')
    rs = [r for r in csv.DictReader(open(p, encoding='utf-8')) if f(r['followers'])] if os.path.exists(p) else []
    if not rs:
        return 'Followers: never logged. Add a row to analytics/studio/followers.csv every run.'
    a, b = rs[0], rs[-1]
    return f"Followers: {f(b['followers']):.0f} on {b['date_uk']} ({f(b['followers']) - f(a['followers']):+.0f} since {a['date_uk']}). Next goal 2,000."


def main():
    allrows = load()
    rows = [r for r in allrows if r['age'] >= MIN_AGE_H]
    young = [r for r in allrows if r['age'] < MIN_AGE_H]
    ok, why = holding(rows)
    views = [r['views'] for r in rows]
    spread = (max(views) / min(views)) if views else 0
    lines = [f'# Analyser run {datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC', '',
             f'Judged posts (24 h+): {len(rows)}. Too young to judge: {", ".join(r["tid"] for r in young) or "none"}.', '',
             '## Headline']
    if views:
        lines.append(f'- Views per post: median {st.median(views):.0f}, range {min(views):.0f}-{max(views):.0f} '
                     f'(best/worst = {spread:.2f}x).')
        if spread < 1.3:
            lines.append('- FLAT CEILING: every post stops at the same first test batch. Nothing has broken out, so '
                         'type/time/sound/cover differences are noise. Fix the first 1-3 seconds before anything else.')
    lines.append(f'- Views holding: {"YES" if ok else "NO" if ok is False else "UNKNOWN"} ({why}).')
    call = 'follow the T9 ladder in analytics/TESTS.md (baseline, six posts per step, pass 85%, drop only if the 6-post median is under 75%); the "holding" line above is only the quick check.'
    lines.append('- Posts/day call: ' + call)
    fl=[r['full'] for r in rows if r['full'] is not None]; sh=[r['share_pct']*10 for r in rows if r['share_pct'] is not None]
    lines.append(f"- Watched to the end: median {fmt(med(fl), '%')}; shares per 1,000 views: median {fmt(med(sh))} (read these first; compare with views once posts under 30 s go out).")
    lines.append('- ' + followers())
    if rows:
        top = max(rows, key=lambda r: r['views'])
        lines.append(f"- Best post so far: {top['tid']}, {top['views']:.0f} views. Goal: one over 5,000.")
    vs = versus_last(rows)
    hot = [f'{k} {v:.1f}x' for k, v in vs.items() if v >= 1.5][-5:]
    lines.append(f"- Beat the {BASE_N} posts before it by half or more: {', '.join(hot) or 'none'}.")
    no3 = [r['tid'] for r in rows[-10:] if r['hold3'] is None]
    if no3:
        lines.append('- Missing 3-second hold for: ' + ', '.join(no3) + ' (read it off the retention graph).')
    for key, title in (('look', 'Look'), ('series', 'Series'), ('ai', 'AI label (before/after split at 19 Dec, not a test)'), ('slot', 'Post time (UK)'), ('type', 'Video type'), ('length_b', 'Length'), ('hook', 'Hook style'),
                       ('sound', 'Sound'), ('cover', 'Cover'), ('theme', 'Colour theme')):
        lines += ['', f'## {title}', table(rows, key)]
    lines += ['', '## Per video', '| id | posted | age h | views | full % | shares /1k | vs last 10 | 3 s hold | avg watch s | watch % | likes % | saves % | follows | FYP % |',
              '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in allrows:
        sh = None if r['share_pct'] is None else r['share_pct'] * 10
        lines.append(f"| {r['tid']} | {r['posted']} | {r['age']:.0f} | {r['views']:.0f} | {fmt(r['full'], '%')} | {fmt(sh)} | {fmt(vs.get(r['tid']), 'x')} | {fmt(r['hold3'], '%')} | {fmt(r['avg_watch'])} | "
                     f"{fmt(r['watch_pct'], '%')} | {fmt(r['like_pct'], '%')} | "
                     f"{fmt(r['save_pct'], '%')} | {fmt(r['follows'])} | {fmt(r['fyp'], '%')} |")
    open(os.path.join(HERE, 'latest.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('\n'.join(lines[:14]))


if __name__ == '__main__':
    main()
