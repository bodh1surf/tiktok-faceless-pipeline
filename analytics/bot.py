"""Analytics bot: weekly snapshot + trend chart + style flags.

  python analytics/bot.py weekly   # pull counts, score, draw chart, write report (what the schedule runs)
  python analytics/bot.py report   # chart + report only, from data already in the repo (no network)

Reads   analytics/tracker.csv   (one row per posted video, filled by track.py / by hand)
Writes  analytics/history.csv   (one row per video per run: running counts, so growth is kept)
        analytics/trend.svg     (4 small charts: views, likes %, comments %, saves %, in post order)
        analytics/report.md     (trend verdict + which styles to spam / drop)

Only standard library, plus yt-dlp for the pull. Posts nothing to TikTok; read-only.
"""
import csv, json, statistics, subprocess, sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import track  # noqa: E402  (shared CSV helpers + scoring rules)

HISTORY = HERE / "history.csv"
SVG = HERE / "trend.svg"
REPORT = HERE / "report.md"
HFIELDS = ["date", "id", "age_h", "views", "likes", "comments", "shares", "saves"]
TREND_BAND = 0.15  # last posts must be 15%+ better/worse than the ones before to count as a trend


def age_h(row, now):
    return (now - datetime.strptime(row["post_time_local"], "%Y-%m-%d %H:%M")).total_seconds() / 3600


# ---------- 1. snapshot ----------
def snapshot():
    fields, rows = track.load()
    now = datetime.now()
    new = []
    for row in rows:
        if not row["url"] or not row["post_time_local"]:
            continue
        out = subprocess.run([sys.executable, "-m", "yt_dlp", "-j", "--skip-download", row["url"]],
                             capture_output=True, text=True)
        if out.returncode:
            print(f"{row['id']}: yt-dlp failed: {out.stderr.strip()[:200]}")
            continue
        d = json.loads(out.stdout)
        h = age_h(row, now)
        snap = {"date": now.strftime("%Y-%m-%d %H:%M"), "id": row["id"], "age_h": round(h),
                "views": d.get("view_count"), "likes": d.get("like_count"),
                "comments": d.get("comment_count"), "shares": d.get("repost_count"),
                "saves": d.get("save_count")}
        new.append(snap)
        # Fill the tracker checkpoint if this run happens to land in its window.
        cp = "24h" if 20 <= h < 44 else "48h" if 44 <= h < 96 else None
        if cp and not row[f"views_{cp}"]:
            for c in ["views", "likes", "comments", "shares", "saves"]:
                if snap[c] is not None:
                    row[f"{c}_{cp}"] = snap[c]
        print(f"{row['id']}: {h:.0f}h old, views={snap['views']}")
    track.save(fields, rows)
    if new:
        exists = HISTORY.exists()
        with HISTORY.open("a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=HFIELDS, lineterminator="\n")
            if not exists:
                w.writeheader()
            w.writerows(new)


# ---------- 2. comparable numbers per video ----------
def comparable(rows):
    """One set of numbers per video, taken at the same age so old and new posts compare fairly.

    Uses the 48h columns; if empty, the first history snapshot taken at 44h+ (weekly runs)."""
    hist = {}
    if HISTORY.exists():
        with HISTORY.open(newline="", encoding="utf-8") as f:
            for h in csv.DictReader(f):
                if (track.num(h["age_h"]) or 0) >= 44:
                    hist.setdefault(h["id"], h)  # first one at 44h+ (file is in time order)
    pts = []
    for row in rows:
        if not row["post_time_local"]:
            continue
        if track.num(row["views_48h"]):
            src, at = {c: row[f"{c}_48h"] for c in ["views", "likes", "comments", "shares", "saves"]}, "48h"
        elif row["id"] in hist:
            src, at = hist[row["id"]], f"{hist[row['id']]['age_h']}h"
        else:
            continue
        v = track.num(src["views"])
        if not v:
            continue
        rate = lambda c: (track.num(src[c]) or 0) / v * 100 if track.num(src[c]) is not None else None
        pts.append({"id": row["id"], "style": row["style"], "posted": row["post_time_local"], "at": at,
                    "views": v, "likes": rate("likes"), "comments": rate("comments"), "saves": rate("saves")})
    pts.sort(key=lambda p: p["posted"])
    return pts


def trend(values):
    """Compare the median of the latest posts (up to 3) with the ones just before (up to 3)."""
    vals = [x for x in values if x is not None]
    if len(vals) < 4:
        return "not enough posts yet", 0
    k = min(3, len(vals) // 2)
    new, old = statistics.median(vals[-k:]), statistics.median(vals[-2 * k:-k])
    if old == 0:
        return ("improving", 1) if new > 0 else ("flat", 0)
    ch = (new - old) / old
    if ch >= TREND_BAND:
        return f"improving (+{ch:.0%})", 1
    if ch <= -TREND_BAND:
        return f"getting worse ({ch:.0%})", -1
    return f"flat ({ch:+.0%})", 0


# ---------- 3. chart ----------
INK, INK2, GRID, SURF, DOT, LINE = "#191919", "#666666", "#e6e6e6", "#ffffff", "#9c9c9c", "#257de0"
PANELS = [("views", "Views", lambda x: f"{x/1000:.1f}k" if x >= 1000 else f"{x:.0f}"),
          ("likes", "Likes, % of views", lambda x: f"{x:.1f}%"),
          ("comments", "Comments, % of views", lambda x: f"{x:.2f}%"),
          ("saves", "Saves, % of views", lambda x: f"{x:.1f}%")]


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def rolling_median(vals, n=3):
    return [statistics.median([v for v in vals[max(0, i - n + 1):i + 1] if v is not None] or [0])
            if vals[i] is not None else None for i in range(len(vals))]


def panel(key, title, fmt, pts, x0, y0, w=440, h=230):
    vals = [p[key] for p in pts]
    label, _ = trend(vals)
    px, py, pw, ph = x0 + 52, y0 + 46, w - 70, h - 82
    out = [f'<text x="{x0}" y="{y0+16}" font-size="15" font-weight="600" fill="{INK}">{esc(title)}</text>',
           f'<text x="{x0}" y="{y0+34}" font-size="12" fill="{INK2}">Trend: {esc(label)}</text>']
    real = [v for v in vals if v is not None]
    if not real:
        out.append(f'<text x="{px}" y="{py+ph/2}" font-size="12" fill="{INK2}">No data yet</text>')
        return out
    top = max(real) * 1.15 or 1
    X = lambda i: px + (pw * (i / (len(pts) - 1)) if len(pts) > 1 else pw / 2)
    Y = lambda v: py + ph - ph * v / top
    for t in range(5):  # recessive grid, zero baseline
        v = top * t / 4
        out.append(f'<line x1="{px}" x2="{px+pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{INK2 if t == 0 else GRID}" stroke-width="1"/>')
        out.append(f'<text x="{px-6}" y="{Y(v)+4:.1f}" font-size="11" fill="{INK2}" text-anchor="end">{esc(fmt(v))}</text>')
    for i, p in enumerate(pts):  # x labels: video ids
        if len(pts) <= 12 or i % (len(pts) // 12 + 1) == 0:
            out.append(f'<text x="{X(i):.1f}" y="{py+ph+16}" font-size="11" fill="{INK2}" text-anchor="middle">{esc(p["id"])}</text>')
    rm = rolling_median(vals)
    seg = [f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(rm) if v is not None]
    if len(seg) > 1:
        out.append(f'<polyline points="{" ".join(seg)}" fill="none" stroke="{LINE}" stroke-width="2" stroke-linejoin="round"/>')
    for i, (p, v) in enumerate(zip(pts, vals)):
        if v is None:
            continue
        tip = f'{p["id"]} · {p["style"]} · posted {p["posted"]} · {title}: {fmt(v)} (at {p["at"]})'
        out.append(f'<g><title>{esc(tip)}</title><circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="12" fill="transparent"/>'
                   f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4.5" fill="{DOT}" stroke="{SURF}" stroke-width="2"/></g>')
    if real:  # direct label on the latest point only
        i = max(i for i, v in enumerate(vals) if v is not None)
        out.append(f'<text x="{X(i):.1f}" y="{Y(vals[i])-10:.1f}" font-size="11" fill="{INK}" text-anchor="middle">{esc(fmt(vals[i]))}</text>')
    return out


def chart(pts):
    W, H = 960, 560
    body = [f'<rect width="{W}" height="{H}" fill="{SURF}"/>',
            f'<text x="24" y="32" font-size="19" font-weight="700" fill="{INK}">Are our TikToks getting better?</text>',
            f'<text x="24" y="52" font-size="12" fill="{INK2}">Each dot = one video in post order, measured at 48h. '
            f'Blue line = median of the last 3 posts. Updated {datetime.now():%Y-%m-%d}.</text>']
    for n, (k, t, f) in enumerate(PANELS):
        body += panel(k, t, f, pts, 24 + (n % 2) * 476, 70 + (n // 2) * 240)
    SVG.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
                   f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">\n' + "\n".join(body) + "\n</svg>\n",
                   encoding="utf-8")


# ---------- 4. style flags ----------
def style_flags(rows):
    views = sorted(track.num(r["views_48h"]) for r in rows if track.num(r["views_48h"]))
    median = views[len(views) // 2] if len(views) >= 5 else None
    styles = {}
    for r in rows:
        passed, cp = track.signals(r, median)
        if passed is None:
            continue
        v = track.num(r[f"views_{cp}"]) or 0
        styles.setdefault(r["style"], []).append((len(passed), v, r["verdict"] or "-"))
    out = []
    for s, posts in styles.items():
        n, avg = len(posts), sum(p[0] for p in posts) / len(posts)
        wins = sum(p[2] in ("WINNER", "BREAKOUT") for p in posts)
        if any(p[2] == "BREAKOUT" for p in posts) or (n >= 2 and (avg >= 3 or wins >= 2)):
            flag = "SPAM IT: make more, then improve one thing at a time"
        elif n >= 2 and avg <= 1 and wins == 0:
            flag = "DROP or change it (new hook / format)"
        else:
            flag = "keep testing" + ("" if n >= 2 else " (needs 2+ posts to judge)")
        out.append((avg, s, n, statistics.median(p[1] for p in posts), wins, flag))
    return sorted(out, reverse=True)


def report():
    track.score()  # refresh verdicts first
    _, rows = track.load()
    pts = comparable(rows)
    chart(pts)
    L = [f"# Weekly analytics report", "", f"_Updated {datetime.now():%Y-%m-%d %H:%M} by `analytics/bot.py`._", "",
         "![trend](trend.svg)", "", "## Trend (latest 3 posts vs the 3 before, at 48h)", ""]
    score = 0
    for k, t, _ in PANELS:
        lab, d = trend([p[k] for p in pts])
        score += d
        L.append(f"- **{t}:** {lab}")
    overall = ("not enough posts yet (need 4+ with 48h numbers)" if len(pts) < 4 else
               "IMPROVING" if score >= 2 else "GETTING WORSE" if score <= -2 else "mixed / flat")
    L += ["", f"**Overall: {overall}**", "", "## Styles", ""]
    flags = style_flags(rows)
    if flags:
        L += ["| Style | Posts | Avg signals (of 5) | Median views | Winners | Call |", "|---|---|---|---|---|---|"]
        L += [f"| {s} | {n} | {a:.1f} | {v:,.0f} | {w} | {f} |" for a, s, n, v, w, f in flags]
    else:
        L.append("No posted videos with stats yet.")
    L += ["", "Rules: `analytics/README.md` (signals) and the bot section there (spam / drop calls)."]
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"\nWrote {SVG.name} and {REPORT.name}: overall {overall}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "weekly":
        snapshot()
        report()
    elif cmd == "report":
        report()
    else:
        print(__doc__)
