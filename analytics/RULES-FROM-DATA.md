# Rules from data (live)

Owned by **Analytics**. Every role reads this before making, reviewing or scheduling a video.
Updated every analyser run (every 2 days). Newest run wins. Numbers: `analytics/latest.md`. Steps: `runbooks/analytics.md`.

_Last run: Wed 23 Dec 2026, 11:00 UK. 20 posts live, 18 judged (24 h+). Full Studio pull for the 5 AI-label-OFF posts, public counts for the rest._

## AI label: stays OFF (Bodhi's rule)
- 13 posts with it ON (6-18 Dec): median 234 views. 5 judged posts with it OFF (from 19 Dec): median 718.
- **Corrected 24 Dec:** this is before and after 19 Dec, not a test. No video was ever public in both versions (the labelled copies were deleted while still scheduled), so the label is the likely cause, not a proven one. New look, cadence and account warm-up changed around the same time.

## What the data says now
- Views hold at 2/day with the label off (last 3 judged median 706 vs 718 before).
- **New bottleneck: followers.** 700+ views brings 0-1 new follower per post. Profile-visit share is only 0.5-2.8%. Goal is 10k followers, so the next lever is making viewers follow.
- Studio still says most viewers stop at 0:01-0:02 on every post; avg watch 3-12 s. o08 (people story, "200 days with your parents") held best: 12.5 s, 21% watched, 45 likes, 756 views.
- Time slot (17/20/23), type (motiv blue look vs money vs people), length, sound: no difference big enough to act on (all smaller than the jump at 19 Dec).

## DO MORE
1. Openings with a specific person or number and an unexpected verdict (`scripts/WRITING-RULES.md`). Most viewers leave in the first 2 seconds, so this comes before everything else.
2. People-you-know stories, half of all scripts. "200 days with your parents" held longest (12.5 s).
3. A named series with a real next part, and a caption question: views bring 0-1 followers a post.
4. 2 posts a day, 17:00 and 23:00, plus the bold test at 20:00. 3 a day only by test T8.

## STOP
1. New videos in the old blue look. 2. Testing colour, cover, sound or time slot: no effect seen. 3. Ranking anything with fewer than 3 posts. 4. Advice hooks.

## Open items
- Every run: total followers into `studio/followers.csv`, 3-second hold into `snapshots.csv`. What we test: `TESTS.md`.
- Watch time for m03, m11, m04, m12 not yet pulled (all under 24 h).

## How this is decided
`python3 analytics/analyser.py` reads `analytics/studio/snapshots.csv` + `analytics/tracker.csv` (notes column carries `AI label ON/OFF`) and writes `analytics/latest.md`, including an AI-label table. Views "hold" if the last 3 posts' median is at least 85% of the 3 before and none is under 70%.
