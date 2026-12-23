"""Analyser bot: what is working on @xnqds, from our own TikTok Studio numbers.

Run:  python analytics/analyser.py
Reads analytics/studio/snapshots.csv (Studio pulls, one row per video per pull)
and analytics/tracker.csv (what each video IS: style, length, sound, cover, hook, theme).
Writes analytics/latest.md (full breakdown) and prints the headline.
The do-more / stop calls that come out of it are written by hand into
analytics/RULES-FROM-DATA.md after each run (that file is what every role reads).
"""
import csv, os, re, statistics as st
from collections import defaultdict
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
MIN_AGE_H = 24          # only judge videos at least this old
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
            cover=m.get('cover_style') or '?', theme=m.get('theme') or '?',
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
    for k, rs in sorted(g.items(), key=lambda kv: -(med([r['views'] for r in kv[1]]) or 0)):
        out.append(f"| {k} | {len(rs)} | {fmt(med([r['views'] for r in rs]))} | {fmt(med([r['avg_watch'] for r in rs]))} | "
                   f"{fmt(med([r['watch_pct'] for r in rs]), '%')} | {fmt(med([r['like_pct'] for r in rs]), '%')} | "
                   f"{fmt(med([r['save_pct'] for r in rs]), '%')} |")
    return '\n'.join(out)


def holding(rows):
    """Are per-post views holding? Compare the last 3 judged posts with the 3 before."""
    v = [r['views'] for r in rows]
    if len(v) < 6:
        return None, 'not enough posts (need 6 judged posts)'
    early, late = st.median(v[-6:-3]), v[-3:]
    ok = st.median(late) >= HOLD_RATIO * early and min(late) >= FLOOR * early
    return ok, f'last 3 median {st.median(late):.0f} vs previous 3 median {early:.0f}'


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
    per_day = max(defaultdict(int, {d: sum(1 for r in rows if r['posted'][:10] == d) for d in {r['posted'][:10] for r in rows}}).values() or [1])
    if ok:
        call = f'views hold at {per_day}/day -> step up to {min(per_day + 1, 3)}/day; judge again after 6 posts at the new rate (max 3).'
    else:
        call = f'views NOT holding at {per_day}/day -> step back to {max(per_day - 1, 1)}/day.' if ok is False else 'keep current rate.'
    lines.append('- Posts/day call: ' + call)
    for key, title in (('ai', 'AI label'), ('slot', 'Post time (UK)'), ('type', 'Video type'), ('length_b', 'Length'), ('hook', 'Hook style'),
                       ('sound', 'Sound'), ('cover', 'Cover'), ('theme', 'Colour theme')):
        lines += ['', f'## {title}', table(rows, key)]
    lines += ['', '## Per video', '| id | posted | age h | views | avg watch s | watch % | full % | likes % | saves % | follows | FYP % |',
              '|---|---|---|---|---|---|---|---|---|---|---|']
    for r in allrows:
        lines.append(f"| {r['tid']} | {r['posted']} | {r['age']:.0f} | {r['views']:.0f} | {fmt(r['avg_watch'])} | "
                     f"{fmt(r['watch_pct'], '%')} | {fmt(r['full'], '%')} | {fmt(r['like_pct'], '%')} | "
                     f"{fmt(r['save_pct'], '%')} | {fmt(r['follows'])} | {fmt(r['fyp'], '%')} |")
    open(os.path.join(HERE, 'latest.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('\n'.join(lines[:10]))


if __name__ == '__main__':
    main()
