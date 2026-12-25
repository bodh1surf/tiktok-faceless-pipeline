# Rules from data (live)

Owned by **Analytics**. Every role reads this before making, reviewing or scheduling a video.
Updated every analyser run (every 2 days). Newest run wins. Numbers: `analytics/latest.md`. Steps: `runbooks/analytics.md`.

_Last run: Fri 25 Dec 2026, 10:55 UK. 22 posts judged (24 h+). Chrome offline: public counts only (GitHub bot), no watch time, 3 s hold or followers this run. bt01 (first bold-look post, 24 Dec 23:00) and m05 are not in the tracker with a live id, so they are not measured yet._

**25 Dec: T8 PASSED, 3 a day is allowed.** The last six posts at 2 a day: median of last 3 = 692 vs 718 before (96%), lowest 633 = 88% of 718. All nine AI-label-OFF posts sit at 633-761 views, no decay as they age. Allowed only while `tools/buffer.py` shows 7+ days scheduled (29 posts, 12 days now). Next: T1 judged 31 Dec.

## AI label: stays OFF (Bodhi's rule)
- 13 posts with it ON (6-18 Dec): median 234 views. 5 judged posts with it OFF (from 19 Dec): median 718.
- **Corrected 24 Dec:** this is before and after 19 Dec, not a test. No video was ever public in both versions (the labelled copies were deleted while still scheduled), so the label is the likely cause, not a proven one. New look, cadence and account warm-up changed around the same time.

## What the data says now
- Views hold at 2/day with the label off (last 3 judged median 692 vs 718 before; all nine at 633-761).
- **New bottleneck: followers.** 700+ views brings 0-1 new follower per post. Profile-visit share is only 0.5-2.8%. Goal is 10k followers, so the next lever is making viewers follow.
- Studio still says most viewers stop at 0:01-0:02 on every post; avg watch 3-12 s. o08 (people story, "200 days with your parents") held best: 12.5 s, 21% watched, 45 likes, 756 views.
- Time slot (17/20/23), type (motiv blue look vs money vs people), length, sound: no difference big enough to act on (all smaller than the jump at 19 Dec).

## DO MORE
1. Openings with a specific person or number and an unexpected verdict (`scripts/WRITING-RULES.md`). Most viewers leave in the first 2 seconds, so this comes before everything else.
2. People-you-know stories, half of all scripts. "200 days with your parents" held longest (12.5 s).
3. A named series with a real next part, and a caption question: views bring 0-1 followers a post.
4. Posts a day follow the T9 ladder in `TESTS.md`: 3 a day now (25 Dec, baseline 718 views), +1 only after six posts at the step hold 85% of baseline, -1 on three in a row under 70%. Needs 7+ days scheduled at the new rate. Skip a slot rather than fill it.

## STOP
1. New videos in the old blue look. 2. Testing colour, cover, sound or time slot: no effect seen. 3. Ranking anything with fewer than 3 posts. 4. Advice hooks.

## Open items
- Every run: total followers into `studio/followers.csv`, 3-second hold into `snapshots.csv`. What we test: `TESTS.md`.
- Watch time and 3 s hold for o03-m12 not pulled (Chrome was offline 25 Dec). Tracker needs rows for bt01 (24 Dec 23:00) and m05's current Studio id; get both from Studio next run.

## How this is decided
`python3 analytics/analyser.py` reads `analytics/studio/snapshots.csv` + `analytics/tracker.csv` (notes column carries `AI label ON/OFF`) and writes `analytics/latest.md`, including an AI-label table. Views "hold" if the last 3 posts' median is at least 85% of the 3 before and none is under 70%.
