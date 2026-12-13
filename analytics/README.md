# analytics/

Owned by the **Analytics** role. Tracks every posted video and says what to double down on.

| File | What |
|---|---|
| `RULES-FROM-DATA.md` | **Every role reads this.** Live do-more / stop rules from our own numbers, updated every 2-3 days. |
| `analyser.py` | **Analyser bot.** Breaks our Studio numbers down by post time, type, length, hook, sound, cover, theme; checks if views hold and how many posts/day. Writes `latest.md`. |
| `studio/snapshots.csv` | Every Studio pull (views, watch time, full %, follows, traffic source) per video. |
| `latest.md` | Latest analyser output. |
| `tracker.csv` | One row per posted video: what it is (style, voice, length, aspect, hook, sound, post time, URL) and its stats at 24 h and 48 h. |
| `track.py` | `pull` fills public counts automatically with yt-dlp; `score` labels each video and ranks styles. |
| `bot.py` | **Analytics bot.** `weekly` = pull + score + chart + report. `report` = same without the pull. |
| `trend.svg` | Trend chart: views, likes %, comments %, saves % per video in post order (hover a dot for details). |
| `report.md` | **Read this first.** Weekly verdict: improving / getting worse, and which styles to spam or drop. |
| `history.csv` | Created by the bot: every video's counts at every weekly run, so growth over time is kept. |

## Analytics bot (weekly, automatic)

`.github/workflows/analytics-weekly.yml` runs `python analytics/bot.py weekly` every **Monday 09:00 UTC** on GitHub
(free, uses no Claude time) and commits `history.csv`, `trend.svg`, `report.md` and verdicts. Run it any time from
GitHub → Actions → *Analytics weekly* → Run workflow, or locally with `python analytics/bot.py weekly`.
It only reads public TikTok pages; it never posts.

- **Fair comparison:** each video is measured at 48 h (tracker columns), else at its first weekly snapshot 44 h+ old.
- **Trend:** median of the latest 3 posts vs the 3 before. ±15% or more = improving / getting worse. Overall = IMPROVING
  if 2+ of the 4 charts improve (and none cancel it out), GETTING WORSE if 2+ drop.
- **Style calls** (uses the signals below):
  - **SPAM IT** (make more, improve one thing at a time): any BREAKOUT, or 2+ posts with avg 3+ signals or 2+ winners.
  - **DROP or change it:** 2+ posts, avg 1 signal or less, no winners.
  - **keep testing:** everything else (one post is never enough to judge).
- If GitHub's servers get blocked by TikTok, the pull logs "yt-dlp failed" and the report still uses what's in the
  tracker; run `python analytics/bot.py weekly` on the PC instead.

## Daily routine (2 minutes per video)

1. **When a video goes live:** fill `post_time_local` (`YYYY-MM-DD HH:MM`), `url` and `sound` in its row.
2. **At 24 h and 48 h:**
   - Run `python analytics/track.py pull` on your PC (`pip install yt-dlp` once). It fills views, likes, comments, shares and saves for whichever checkpoint is due.
   - Open TikTok Studio and type in the 4 numbers only you can see (below).
3. **After 48 h:** run `python analytics/track.py score`, commit the CSV, and tell the Analytics thread.

## Getting the private numbers from TikTok

Watch time and retention are never public, so these come from the app:

- **Phone:** profile → open the video → `•••` (or the bar-chart icon "Analytics") under the video.
- **Desktop:** tiktok.com/tiktokstudio → **Posts** → the video's **Analytics** (bar-chart) button.

Copy into the CSV:

| CSV column | TikTok label |
|---|---|
| `avg_watch_s_24h` / `_48h` | Average watch time (seconds) |
| `full_watch_pct_24h` / `_48h` | Watched full video (%) |
| `fyp_pct_48h` | Traffic source → For You (%) |
| `new_followers_48h` | New followers |

If yt-dlp fails, the views/likes/comments/shares/saves are on the same screen; type them in.

**Fully automatic option (later):** TikTok's free Display API (`video.list`) returns views, likes, comments and shares for your own videos, but needs a TikTok developer app with Login Kit approved. Watch time still isn't in it. Not worth it until we post daily.

## Winner vs loser (scored at 48 h)

Benchmarks come from 390 competitor videos in `research/competitors.csv`. Rates are per view.

| Signal | Pass if | Competitor reference |
|---|---|---|
| Views | ≥ 2× our median (first 5 posts: ≥ 5,000) | Competitor median 11.2k; hits ≥ 100k |
| Watch time | Avg watch ≥ 50% of length (under 40 s) or ≥ 40% (40 s+) | Rule of thumb, competitor retention isn't public |
| Likes | ≥ 12% of views | All 12.5%, hits 17.4%, flops 9.5% |
| Shares | ≥ 1.0% of views | All 0.7%, hits 1.3%, flops 0.3% |
| Saves | ≥ 2.5% of views | All 2.6%, hits 4.2%, flops 1.7% |

- **BREAKOUT:** 10k+ views at 48 h. Make 3 more in that style straight away.
- **WINNER:** 3+ signals, including views or watch time.
- **maybe:** 2 signals. Re-test once with a new hook.
- **loser:** 0-1 signals. Drop the style unless a re-test with a different hook wins.

Shares, saves and watch time matter more than likes: they're what pushed competitor videos from ~2k to 100k+.

## Double-down rules

- One post per style is noisy. Judge a style on 2-3 posts before killing it, unless it scores 0 twice.
- After the 5 tests: next batch of 5 = 3 in the top style, 1 in the runner-up, 1 new experiment.
- Change one thing at a time (hook, length, voice, aspect, sound) so we know what moved the numbers.
- Post at the same time each day so post time doesn't skew results.
- Creator Rewards pays only on videos over 60 s, so if a short style wins, test a 60-70 s version of it.
