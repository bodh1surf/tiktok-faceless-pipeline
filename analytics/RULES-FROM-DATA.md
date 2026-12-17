# Rules from data (live)

Owned by **Analytics**. Every role reads this before making, reviewing or scheduling a video.
Updated after every analyser run (every 2-3 days). Newest run wins. Full numbers: `analytics/latest.md`.

_Last run: Thu 17 Dec 2026, 10:55 UK. 11 posts live (10 judged at 24 h+). Owner's Chrome offline again: public counts only (GitHub bot run 10:50 UTC); watch time not refreshed since 13 Dec._

**17 Dec:** ceiling unchanged (10 judged posts 207-251 views, best/worst 1.2x). Views still hold (last 3 median 223 vs 219), so the 2/day call stands, but it has NOT happened yet: the 2nd slots on 14 and 16 Dec were missed (videos READY in ready/, PC offline). Early likes are up on the newest posts: b04 15.4% at 18 h, o04 13.5%, m01 16.1% (older posts 3-10%). Likes do not lift views yet; the first second is still the lever.
m01 final at 90 h: 223 views (missed the 450 gate, confirmed).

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
