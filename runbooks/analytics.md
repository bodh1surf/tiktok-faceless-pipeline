# Runbook: Analytics (every 2 days)

For a smaller model. Follow the steps in order. No judgement calls: where a rule gives a number, use the number.
Never message the owner unless step 9 says so. Never post, schedule or delete anything in TikTok.

Scheduled task "Analyser run" fires every 2 days at 10:47 UK into the Analytics thread. You can also run it by hand.

## Files you touch
| File | What |
|---|---|
| `analytics/tracker.csv` | One row per video: what it IS (id, style, length_s, hook, sound, post_time_local, url, cover_style, theme). Fill missing cells; never delete rows. |
| `analytics/studio/snapshots.csv` | One row per video per pull (the numbers). Append only. |
| `analytics/analyser.py` | `python3 analytics/analyser.py` writes `analytics/latest.md`. |
| `analytics/RULES-FROM-DATA.md` | Live do-more / stop rules every role reads. You edit it each run. |
| memory `/channel_private/analytics.md` | Short run log (2-3 lines per run). |

snapshots.csv columns (keep this exact order):
`pulled_utc,tid,video_id,posted_local,age_h,views,likes,comments,shares,saves,avg_watch_s,full_watch_pct,new_followers,fyp_pct,search_pct,profile_pct,dropoff_note,source`
- `tid` = tracker id (e.g. b04). `video_id` = the long number at the end of the tracker `url`.
- `age_h` = hours between `posted_local` (UK time) and now.
- `source` = `studio-video-page` (full pull) or `public-github-bot` (views/likes/comments/shares/saves only, leave the rest blank).
- Write `<0.1` as `0.1`. Blank = unknown.

## Step 1. Get ready
1. `cd` into the repo, `git pull origin main`.
2. Read `analytics/RULES-FROM-DATA.md` (what was decided last run) and the last 15 lines of `analytics/studio/snapshots.csv`.

## Step 2. Pull the numbers (try A; if it fails use B)
### A. Studio pull (owner's Windows Chrome, "Browser 2")
1. `list_connected_browsers`, `select_browser` the Windows PC one. `tabs_context_mcp` with createIfEmpty true. Use ONE tab.
2. Open `https://www.tiktok.com/tiktokstudio/content` (Posts list). One page at a time. NEVER open many TikTok pages at once (bot block).
3. For each tracker row with a `url`: take the video id (long number at the end of `url`), then navigate to `https://www.tiktok.com/tiktokstudio/analytics/<video_id>`. After each navigate, wait, then run this in javascript_tool (one navigate per call; browser_batch cannot act after a navigate):
```
await new Promise(r=>setTimeout(r,3500)); const t=document.body.innerText.replace(/[\u00a0\u202f]/g,' ').replace(/\n+/g,'|'); const g=(re)=>(t.match(re)||[,''])[1]; [g(/Posted on [\d/]+\|([\d|,]+)\|Video/),g(/Average watch time\|([\d.]+)s/),g(/Watched full video\|([\d.]+)%/),g(/New followers\|(\d+)/),g(/For You\|([\d.<]+)%/),g(/Search\|([\d.<]+)%/),g(/Personal profile\|([\d.<]+)%/),g(/stopped watching at ([\d:]+)/)].join(' ; ')
```
Output order: `views|likes|comments|shares|saves ; avg watch s ; full % ; new followers ; FYP % ; search % ; profile % ; stop point`.
4. Only pull videos that are NEW (no Studio row yet) or whose last Studio row is over 48 h old. Skip the rest.
5. New posts: the Posts list also shows posts not yet in `tracker.csv`. Add a tracker row (id, file, style, length_s, hook, sound, post_time_local, url, cover_file) from `ready/<NNN>-<id>/POST.md` and the Studio caption/date. Id = the id used in `ready/`.
6. When done, `tabs_close_mcp` your tab.

Studio list trick (only if you need the video ids): the post list is virtualised inside `div.css-snthx`; scroll that div, do not scroll the window. Dates use a narrow no-break space before am/pm.
If you hit a login page or a CAPTCHA: stop, go to B, and write "Studio sign-in needed" in the run log. Do not message the owner unless it was needed for 3 runs in a row.

### B. If Chrome is offline: GitHub bot
1. `gh api -X POST repos/bodh1surf/tiktok-faceless-pipeline/actions/workflows/analytics-weekly.yml/dispatches -f ref=main`
2. Wait about 2.5 minutes. `git pull origin main`. New rows are at the bottom of `analytics/history.csv` (date,id,age_h,views,likes,comments,shares,saves).
3. Copy today's `history.csv` rows into `snapshots.csv` with `source=public-github-bot` and the matching `video_id` (from tracker `url`) and `posted_local`. No watch time this way, so say so in the run log.

## Step 3. Fill the tracker
- Every row needs: `style`, `length_s`, `hook`, `sound`, `post_time_local`, `url`, `cover_style`, `theme`. Fill blanks from `ready/*/POST.md` or the script. Style text must contain one of these words so the analyser groups it: `money`, `people`, `hype`, `growth`, `motivxmab` (blue look).
- Add a column note `AI label ON` or `AI label OFF` in `notes` for every row. Rule: all posts up to and including b06 (posted before 19 Dec) = ON. Posts from the Video Maker's "AI redo" (19 Dec on) = OFF. Check `ready/QUEUE.md` or `posting/` log if unsure.

## Step 4. Run the analyser
`python3 analytics/analyser.py`. Read the top of `analytics/latest.md` (Headline) and the tables.

## Step 5. Apply the fixed thresholds (no opinions)
- **Judged post** = age 24 h or more. Younger = ignore.
- **Flat ceiling** = best views / worst views among judged posts is under 1.3.
- **Views hold** = analyser says YES (median of last 3 posts is at least 85% of the 3 before, none under 70%).
- **Posts/day:** if views hold, keep or move to 2/day; 3/day only if the last 6 posts at 2/day hold. If NOT holding, drop one slot per day.
- **Winner** (per video): views at least 2x the median of judged posts, OR avg watch at least 50% of video length (under 40 s) / 40% (40 s+), OR likes at least 12% AND saves at least 2.5%. 3 of those = WINNER. 10,000+ views = BREAKOUT. Tell the owner (step 9) on any BREAKOUT.
- **Loser:** none of the above and views under the median. A format needs 3 posts before you call it a loser; under 3 = "keep testing".
- **Compare groups** (type, length, hook, sound, cover, theme, post-time slot) only when each group has 3+ judged posts and the median views differ by 25% or more. Otherwise write "no difference".

## Step 6. AI-label test (due Wed 23 Dec 2026)
- Background: the first 12 posts (6 Dec to 17 Dec) all had the AI label ON and all landed at 213-265 views. Posts from 19 Dec on have it OFF.
- Take the first 4 AI-OFF posts (by post date) that are 24 h or more old.
- Verdict when 4 are judged (or by Wed 23 Dec, whichever is first, using what exists):
  - Median views of the AI-OFF posts at least 300 -> label WAS part of the cap. Rule: AI label stays OFF on every post. Write "AI-OFF confirmed" in RULES-FROM-DATA.md.
  - Median 230-299 -> inconclusive. Keep AI label OFF anyway and keep testing; write "inconclusive".
  - Median under 230 -> no effect. Write "AI label not the cap"; the cap is account-level or the first second.
- Message the owner (step 9) with the verdict in one line.

## Step 7. Update the rules (this is how everyone learns)
Edit `analytics/RULES-FROM-DATA.md`:
1. Change the `_Last run:_` line (date, UK time, posts live, posts judged, source of numbers).
2. Add or update a short bold paragraph for this run: what changed vs last run, numbers only.
3. Update DO MORE / STOP / Open items. Only change a line when a threshold in step 5 says so. Delete lines that are no longer true. Keep the file under 4 KB (trim old run paragraphs).
4. Update the "Live test" line (AI-label test status).
Then update memory `/channel_private/analytics.md`: add 2-3 lines (date, key numbers, decision). Use `memory_read` first, then `memory_str_replace`.

## Step 8. Commit and push
```
git add -A analytics
git commit -m "Analytics run <date>: <one-line finding>

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017BygBQfxMmSNWyxB3CXSJo"
git pull --rebase origin main && git push origin HEAD:main
```
If rebase conflicts on `tracker.csv`, keep both sides' new rows.

## Step 9. Tell people (only when a rule changed)
Message only with `message_thread`. Say what changed in 2-4 lines, point to `analytics/RULES-FROM-DATA.md`.
| Thread | id | Tell them |
|---|---|---|
| Automate max daily video production | cmsg_0153Ns7NoqJxko3h3uuC2QYgR5dYtp87bGxoLWKZZShBjJ | any posts/day change, AI-label verdict, format winners/losers |
| Scriptwriter | cmsg_0153Ns7NoqJxko3h3uuC2QYg9FifSrsyugj8gVnsKfSXpy | hook/format/length/caption changes |
| Video Maker | cmsg_0153Ns7NoqJxko3h3uuC2QYgMrb7qtRbLSPVhi2LZTcMqm | slot/schedule/AI-label changes, anything not scheduled |
| Quality Reviewer | cmsg_0153Ns7NoqJxko3h3uuC2QYgT2FAfUHMDSmAfHA8698qV4 | changes to first-2-seconds or standards |
No rule change = send nothing.
Message the owner (`post_message` in this thread, 2-4 lines, results first, plain words) ONLY for: a BREAKOUT (10,000+ views), views dropping (analyser says NOT holding), the AI-label verdict, new followers jumping (5+ from one post), or Studio sign-in needed 3 runs in a row. Otherwise end with `no_reply_needed`.

## Step 10. Finish
Update the progress checklist (all lines final), then end the turn. Next run is automatic.

## Current state (19 Dec 2026), for context
- 12 judged posts: 213-265 views, 91-98% For You, 0 followers from the last 11. Watch time is NOT linked to views here (o11 10.5 s, b05 9.4 s, m01 8.2 s all got 220-227).
- Best likes: b04 15%, m01 16%. Best saves: m01 3.1%, o01 3.6%.
- Live test: AI label OFF (from 19 Dec) vs ON (earlier). Verdict due Wed 23 Dec (step 6).
- Fixed rules still apply: one dark cover template, researched sound list only, 17/20/23 UK rotation, 2D only, no reposts.
