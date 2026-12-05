"""Video tracker helper for analytics/tracker.csv.

  python analytics/track.py pull     # fill public counts (views, likes, comments, shares, saves) via yt-dlp
  python analytics/track.py score    # label each video winner / maybe / loser and rank styles

`pull` needs `pip install yt-dlp` and a `url` in the row. It writes into the 24h or 48h columns
depending on how long ago the video was posted (post_time_local, format "YYYY-MM-DD HH:MM").
Run it on your PC: TikTok is often blocked from cloud servers.
Watch time, full-watch %, For You % and new followers are only in TikTok Studio: type them in by hand.
"""
import csv, json, subprocess, sys
from datetime import datetime
from pathlib import Path

CSV = Path(__file__).with_name("tracker.csv")

# Benchmarks from research/competitors.csv (390 videos, 8 accounts, Dec 2026).
# Rates are per view; "hit" = median of competitor videos with 100k+ views.
LIKE_RATE = 0.12    # all-video median 12.5%, hits 17.4%, flops (<10k) 9.5%
SHARE_RATE = 0.010  # all 0.68%, hits 1.32%, flops 0.33%
SAVE_RATE = 0.025   # all 2.6%, hits 4.2%, flops 1.7%
# Watch-time targets are a rule of thumb (competitor retention isn't public).
WATCH_PCT_SHORT = 0.50  # videos under 40 s
WATCH_PCT_LONG = 0.40   # videos 40 s and longer
VIEWS_FLOOR = 5000      # used until we have 5+ of our own posts
BREAKOUT = 10000        # competitor median views; at 48h this means "make more now"


def num(x):
    try:
        return float(str(x).replace(",", ""))
    except ValueError:
        return None


def load():
    with CSV.open(newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def save(fields, rows):
    with CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def pull():
    fields, rows = load()
    now = datetime.now()
    for row in rows:
        if not row["url"] or not row["post_time_local"]:
            continue
        hours = (now - datetime.strptime(row["post_time_local"], "%Y-%m-%d %H:%M")).total_seconds() / 3600
        if hours < 20:
            print(f"{row['id']}: only {hours:.0f}h old, skipping")
            continue
        cp = "24h" if hours < 44 else "48h"
        if row[f"views_{cp}"]:
            continue  # already filled for this checkpoint
        out = subprocess.run([sys.executable, "-m", "yt_dlp", "-j", "--skip-download", row["url"]],
                             capture_output=True, text=True)
        if out.returncode:
            print(f"{row['id']}: yt-dlp failed: {out.stderr.strip()[:200]}")
            continue
        d = json.loads(out.stdout)
        for col, key in [("views", "view_count"), ("likes", "like_count"), ("comments", "comment_count"),
                         ("shares", "repost_count"), ("saves", "save_count")]:
            if d.get(key) is not None:
                row[f"{col}_{cp}"] = d[key]
        print(f"{row['id']}: {cp} views={row[f'views_{cp}']}")
    save(fields, rows)


def signals(row, median_views):
    """Return list of passed signals using 48h numbers (falls back to 24h)."""
    cp = "48h" if num(row["views_48h"]) else "24h"
    v = num(row[f"views_{cp}"])
    if not v:
        return None, cp
    length = num(row["length_s"]) or 60
    passed = []
    if v >= (2 * median_views if median_views else VIEWS_FLOOR):
        passed.append("views")
    w = num(row[f"avg_watch_s_{cp}"])
    if w and w / length >= (WATCH_PCT_SHORT if length < 40 else WATCH_PCT_LONG):
        passed.append("watch")
    for col, bar in [("likes", LIKE_RATE), ("shares", SHARE_RATE), ("saves", SAVE_RATE)]:
        x = num(row[f"{col}_{cp}"])
        if x is not None and x / v >= bar:
            passed.append(col)
    return passed, cp


def score():
    fields, rows = load()
    views = sorted(num(r["views_48h"]) for r in rows if num(r["views_48h"]))
    median = views[len(views) // 2] if len(views) >= 5 else None
    by_style = {}
    for row in rows:
        passed, cp = signals(row, median)
        if passed is None:
            continue
        if ("views" in passed or "watch" in passed) and len(passed) >= 3:
            verdict = "WINNER"
        elif len(passed) <= 1:
            verdict = "loser"
        else:
            verdict = "maybe"
        if (num(row[f"views_{cp}"]) or 0) >= BREAKOUT:
            verdict = "BREAKOUT"
        row["verdict"] = verdict
        by_style.setdefault(row["style"], []).append(len(passed))
        print(f"{row['id']:4} {verdict:8} {cp} views={row[f'views_{cp}']:>7}  passed: {', '.join(passed) or '-'}")
    save(fields, rows)
    if by_style:
        print("\nStyles by average signals passed (of 5):")
        for s, v in sorted(by_style.items(), key=lambda kv: -sum(kv[1]) / len(kv[1])):
            print(f"  {sum(v)/len(v):.1f}  {s}  ({len(v)} posts)")


if __name__ == "__main__":
    {"pull": pull, "score": score}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: print(__doc__))()
