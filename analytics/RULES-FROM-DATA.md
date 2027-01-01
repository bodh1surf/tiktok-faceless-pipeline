# Rules from data (live)

Owned by **Analytics**. Every role reads this before making, reviewing or scheduling a video.
Updated every analyser run (every 2 days). Newest run wins. Numbers: `analytics/latest.md`. Steps: `runbooks/analytics.md`.

_Last run: Fri 1 Jan 2027, 11:00 UK (Studio list + Home; per-video pages not pulled). **42 posts tracked.** 25-31 Dec, 21 posts at 3 a day: all 628-740 views, steady (last 3 median 690). Followers **874** (no change in 7 days), 45 profile views / 15.8K video views a week. **T9:** no post has gone out in the new 14:00 slot yet, so the 4 a day step is not judged; next step (5 a day) needs 6 posts at 4 a day. **T1 (bold look, judged 31 Dec):** views show NO gap, bold 704 vs old blue 696 (n=6 v 19), so bold look is not a reach win; watched-to-end / 3 s hold not pulled, so full verdict waits for those. New-pictures posts (30-31 Dec) 639-697 views, same range. Views are flat at ~700 whatever we change in look, time or topic: the ceiling is account-level, so only hooks/conversion (T5 series, shares) can move things.



**25 Dec night: reach is solved, conversion is not.** 12 posts since 19 Dec all got 633-761 views (nothing past 761) but followers are **876**, the same as 5 Dec, and Studio shows only **21 profile views in 7 days on 8,500 video views (0.25%)**. 4 new followers from 12 posts. Viewers watch and leave; almost nobody opens the profile.
- **3 s hold** (share still watching at 0:03): median 33%, range 23-51%. It does NOT move views: o08 at 51% and m10 at 23% both got ~720. So hold is for quality, views are stuck at ~700 for another reason we have not found.
- **Best by engagement (sample 12, treat as hints):** o08 "200 days with your parents" hold 51%, avg watch 12.5 s, 45 likes. m04 "Get rich with your day ones" hold 37%, 6 shares (0.9%, 3x any other), 3 saves, 3.2% watched to the end, 1 follow. m12 "sweets kid" hold 40%, 4.0% watched to the end. Worst: m10 "Stay where you are, or go up" hold 23%, 3.3 s.
- Pattern: hooks about a person you know (parents, day ones, a kid at school) hold 37-51%; abstract advice ("stay where you are", "how to stay motivated") holds 23-30%. Money explainer o05 holds 33%.
- **Read these first from now on:** watched to the end and shares per 1,000 views (m04 8.6 shares/1k, 3.2% to the end; m12 4.0% to the end; median of all posts 1.4% and 0.0). Posts from 30 Dec carry the new pictures (tracker `look` = new pictures).
- Bold look (T1): only bt01 is old enough (692 views, hold 37%, 1.0% likes, 80 s long). One post, no verdict.
- Time slot, look, length, sound: still no effect on views.

## AI label: stays OFF (Bodhi's rule)
- 13 posts with it ON (6-18 Dec): median 234 views. 5 judged posts with it OFF (from 19 Dec): median 718.
- **Corrected 24 Dec:** this is before and after 19 Dec, not a test. No video was ever public in both versions (the labelled copies were deleted while still scheduled), so the label is the likely cause, not a proven one. New look, cadence and account warm-up changed around the same time.

## What the data says now
- Views hold at 2/day with the label off (last 3 judged median 692 vs 718 before; all nine at 633-761).
- **New bottleneck: followers.** 700+ views brings 0-1 new follower per post. Profile-visit share is only 0.5-2.8%. Goal is 10k followers, so the next lever is making viewers follow.
- Studio still says most viewers stop at 0:01-0:02 on every post; avg watch 3-12 s. o08 (people story, "200 days with your parents") held best: 12.5 s, 21% watched, 45 likes, 756 views.
- Time slot (17/20/23), type (motiv blue look vs money vs people), length, sound: no difference big enough to act on (all smaller than the jump at 19 Dec).

## DO MORE
1. Openings about a person you know (parents, a friend, a classmate) with a number or a verdict. Target 3 s hold 40%+ (median now 33%).
2. **Make viewers open the profile** (nobody does today): a named series with "Part N", the last line says what comes next, caption ends with a question, Writer and Maker build the first six that way (test T5). Bio now reads "stories about money and people. new part daily." so every video must be a part of something.
3. **Share-bait on 1 in 3:** a line people send to one person ("send this to your day one"). m04 got 6 shares, the only post that did; shares may be what lifts a video past ~700 (unproven, one post). Test: next six such posts against the last six.
4. Posts a day follow T9 in `TESTS.md` (4 a day now, baseline 688).
5. First-second rules stay (hook text at frame 0, voice at 0.0 s, first line done by 1.5 s).

## STOP
1. New videos in the old blue look. 2. Testing colour, cover, sound or time slot: no effect seen. 3. Ranking anything with fewer than 3 posts. 4. Advice hooks, especially abstract ones ("stay where you are", "how to stay motivated": hold 23-30%).

## Open items
- Every run: total followers into `studio/followers.csv`, 3-second hold into `snapshots.csv`. What we test: `TESTS.md`.
- 3 s hold still missing for the 12 AI-on posts and o03 (not worth chasing). Pull bt05 (25 Dec 20:00) and m13 (25 Dec 23:00) next run; add their ids to the tracker.

## How this is decided
`python3 analytics/analyser.py` reads `analytics/studio/snapshots.csv` + `analytics/tracker.csv` (notes column carries `AI label ON/OFF`) and writes `analytics/latest.md`, including an AI-label table. Views "hold" if the last 3 posts' median is at least 85% of the 3 before and none is under 70%.
