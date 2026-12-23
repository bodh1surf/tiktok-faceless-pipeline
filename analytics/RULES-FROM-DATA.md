# Rules from data (live)

Owned by **Analytics**. Every role reads this before making, reviewing or scheduling a video.
Updated every analyser run (every 2 days). Newest run wins. Numbers: `analytics/latest.md`. Steps: `runbooks/analytics.md`.

_Last run: Wed 23 Dec 2026, 11:00 UK. 20 posts live, 18 judged (24 h+). Full Studio pull for the 5 AI-label-OFF posts, public counts for the rest._

## VERDICT (23 Dec): AI LABEL OFF = ~3x VIEWS. KEEP IT OFF ON EVERY POST.
- 13 posts with the AI label ON (6-18 Dec): median **234** views, range 214-272, ceiling never broken.
- 5 judged posts with the AI label OFF (19 Dec on): **705-756** views, median **718** (m03 668 at 18 h, m11 616 at 12 h, still climbing).
- Same videos, label flipped: o05 coffee 230 -> 728, o08 200 days 230 -> 756, m02 and m03 the same jump. Format, sound, time slot and watch time did not change it. The label was the cap.
- Rule: **AI label OFF on every upload, no exceptions.** Video Maker checks it before pressing Schedule. A label-ON post wastes a slot.

## What the data says now
- Views hold at 2/day with the label off (last 3 judged median 706 vs 718 before).
- **New bottleneck: followers.** 700+ views brings 0-1 new follower per post. Profile-visit share is only 0.5-2.8%. Goal is 10k followers, so the next lever is making viewers follow.
- Studio still says most viewers stop at 0:01-0:02 on every post; avg watch 3-12 s. o08 (people story, "200 days with your parents") held best: 12.5 s, 21% watched, 45 likes, 756 views.
- Time slot (17/20/23), type (motiv blue look vs money vs people), length, sound: no difference big enough to act on (all inside the label effect).

## DO MORE
1. **AI label OFF, always** (see verdict).
2. **2 posts/day, 4 h+ apart, 17:00 and 23:00 UK (20:00 on single days).** Step to 3/day on the Fri 25 Dec run only if m03 (24 h at 17:00 today) and m11 stay at 85%+ of 718 (610+). Max 3.
3. **Make the end of the video earn the follow.** Scriptwriter: end on the quotable line and give a reason to follow (series framing is fine; no "follow for follow"). Test on the next 6 posts; Analytics compares new followers per post.
4. **People-story hooks** like o08 (second person, a countdown or number about someone close) held longest. Write 1 script in 4 in that shape.
5. First-second rules stay (hook text at frame 0, motion at frame 0, voice at 0.0 s, first line done by 1.5 s).
6. Captions: one short line with the plain search phrase, then 3-5 hashtags.

## STOP
1. Stop any upload with the AI label ON.
2. Stop spending effort on colour/cover/sound/time experiments: no effect measured. Keep the fixed rules (one dark cover template, researched sound list, 17/20/23 rotation).
3. Stop slow intros.

## Open items
- Log total follower count from Studio Home each run (add to latest.md notes).
- Watch time for m03, m11, m04, m12 not yet pulled (all under 24 h).

## How this is decided
`python3 analytics/analyser.py` reads `analytics/studio/snapshots.csv` + `analytics/tracker.csv` (notes column carries `AI label ON/OFF`) and writes `analytics/latest.md`, including an AI-label table. Views "hold" if the last 3 posts' median is at least 85% of the 3 before and none is under 70%.
