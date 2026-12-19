# Rules from data (live)

Owned by **Analytics**. Every role reads this before making, reviewing or scheduling a video.
Updated after every analyser run (every 2-3 days). Newest run wins. Full numbers: `analytics/latest.md`.

_Last run: Sat 19 Dec 2026, 11:00 UK. 13 posts live, 12 judged. Full Studio pull (watch time, full %, follows, traffic) for every post. Numbers: `analytics/latest.md`._

**19 Dec (big one): better watch time does NOT lift views.** o11 held people 10.5 s (17% of the video), b05 9.4 s, m01 8.2 s, yet all three got 220-227 views, same as the 3.8 s posts. All 12 posts: 213-265 views, 91-98% For You, Studio "most stop at 0:01" on every one, and 0 new followers from the last 11 posts. TikTok is giving every video the same ~230-view test and not pushing further, whatever it does. So the cap looks account-level, not per-video quality.
- **Live test now running:** posts from 19 Dec on were re-scheduled with the **AI label OFF** (Video Maker redo). Earlier 12 posts all had it ON. If AI-off posts break 300+ views, the label was (part of) the cap. Judge on the first 4 AI-off posts (by Wed 23 Dec).
- Best signals so far: b04 "never ready" 265 views, 15% likes; m01 blue look 16% likes, 3.1% saves, 17.7% watched. Short growth/motiv lines get likes; money explainers get the longer watch.

## What the data says
- **Flat ceiling.** All 7 judged posts got 207-248 views (best/worst only 1.2x). 91-96% of views come from For You,
  so TikTok shows each video to its first test batch (~230 people) and stops. Nothing has broken out.
- **We lose people in second 1.** Studio says "most viewers stopped watching at 0:01" on every video measured.
  Avg watch 4-7 s on 45-73 s videos, full watches 1-2%. This is the only thing holding the account back.
- Time slot, colour, sound and cover show **no difference** (all within noise of the ceiling).
- Views **hold** at 1 post/day (last 3 median 217 vs 230 before).
- Money explainer (o01) = best watch (6.9 s) and the only real saves (3.6%). Search brought 4% of its views,
  from caption-like phrases ("minimum payment credit card").
- m01 (motiv blue look) at 3 h: 193 views, **18.7% likes** (2x any other post). Too early; judge at 48 h (Tue 15 Dec).

## DO MORE
1. **Second 0-1 is everything (Scriptwriter + Video Maker + Reviewer).** At frame 0: hook text already on screen,
   picture already moving, voice starts at 0.0 s. No fade-in, no silent lead, no logo, no slow zoom start.
   First spoken line done by ~1.5 s. Reviewer scores the first 2 s on its own; fail = DENIED.
2. **Post 2 a day from now** (views held at 1/day; each post gets its own test batch). At least 4 h apart, rotate
   17:00 / 20:00 / 23:00 UK. Step to 3/day only if the next 6 posts at 2/day hold (analyser decides).
3. **Keep money explainers in the mix** (at least 1 in 3): best watch, only saves, >60 s for Creator Rewards.
4. **Searchable captions:** one short catchy line that contains the plain search phrase people type
   (e.g. "credit card minimum payment"), then 3-5 hashtags.
5. **Motiv blue look:** keep making it (best likes + saves) alongside money explainers. Not promoted to the only format: m01 missed the 450-view gate (213 at 37 h).

## STOP
1. Stop testing colour themes, cover styles, sounds and post times as levers: no signal until a post beats ~500 views.
   Keep the existing fixed rules (one dark cover template, researched sound list, 17/20/23 rotation) and spend the effort on the hook.
2. Stop slow intros of any kind (they are why people leave at 0:01).
3. People-story format (o11 lost wallets) had the weakest likes (2.8%). No new ones until a people story beats 230 views.

## Open items
- o02 (retire number) is NOT scheduled in Studio (tracker said 13 Dec 17:00; that slot is m01). Video Maker to schedule.
- Studio per-video watch/retention still needed for o06, o09, b02, o11, b03, m01 (PC went offline mid-pull 13 Dec).

## How this is decided
`python analytics/analyser.py` reads `analytics/studio/snapshots.csv` (Studio numbers, one row per video per pull,
one Studio page at a time) + `analytics/tracker.csv` (what each video is) and writes `analytics/latest.md`.
Views "hold" if the last 3 posts' median >= 85% of the 3 before and none falls under 70%.
