# Tests: one change at a time
The Analyst owns this. The Writer and Maker build the next test in the list; nothing else counts as a test. Judge at 48 h against our last 10 posts, **never on fewer than 3 posts a side**. First thing to read is the 3-second hold, then average watch, then views, then new followers.

| # | Question | Only thing that changes | Posts | Decided by | Status |
|---|---|---|---|---|---|
| T1 | Does the bold look beat the old one? | look (giant captions, full scenes) | bt01-bt04 against the old-look posts 17-31 Dec | bold median 1.5x views, or 3 s hold +10 points -> old look retired for good; under 1.1x on both -> problem is the ideas, not the drawing | posting 24-29 Dec, judge **31 Dec** |
| T2 | Does vertical beat 16:9? | shape | bt05, bt06 + one more vertical, against bt01-bt04 | needs a 3rd vertical before any verdict | posting 25 and 28 Dec; 3rd to be made |
| T3 | Do people-you-know hooks beat money hooks? | hook type, same look | 3 + 3 new scripts | median views 1.25x | after T1 |
| T4 | Is 20-30 s better than 35-55 s? | length, same series | 3 + 3 | average watch % and completion | after T3 |
| T5 | Does a named series bring followers? | series name and part on screen all the way through + caption question (not a spoken last line: 1-2% hear it) | next 6 posts against the last 6 | 2+ new followers a post (now 0-1) | starts with m78 (30 Dec) |
| T6 | Do two looks beat a third? | a third look (rotation, change 19) | 3 | 3 s hold | after T1 names a winner |
| T7 | Is our 10 MB upload copy too soft? | file size only (25-40 MB, same settings) | 3 posts at the larger size | looks the same on a phone and no difference in views -> stay at 10 MB | first video after T1 where the PC picker allows it |
| T8 | 3 a day? | number of posts | six posts at 2 a day must hold 85% first | median of last 3 is 85% of the 3 before, none under 70% | **PASSED 25 Dec**: six posts at 2 a day held (median of last 3 = 692 vs 718, lowest 633 = 88%). 3 a day allowed while the buffer is 7+ days |

| T9 | How many posts a day can we hold? | posts per day, one step at a time | six posts at each new step against the 9 posts before the step | **Pass:** median of the 6 posts at the new step is at least 85% of the baseline B (median views of the 9 posts before the step). One weak post never counts. **Drop:** only when the median of the last 6 posts is under 75% of B (a dip of 10-15% is normal wobble and changes nothing). No fixed top number: keep climbing one step each time a pass holds. | **Step 3 a day PASSED 31 Dec** (18 posts 25-30 Dec, median 694, lowest 628 = 87% of 718, none under 70%). **Running: step 4 a day (extra slot 14:00) from 31 Dec, B = 688** (median of the last 9 posts at 3 a day). Next step 5 a day (11:00) only after 6 posts at 4 a day pass |
| T10 | Does the post text work better as a statement than a question? | first line of the TikTok caption: the hook as a statement, against our question | 6 + 6, alternate | likes and comments per 1,000 views, then profile visits | after T5 (from research/reference-study: none of the winners there asked a question, but that's 48 clips from other accounts, not ours) |
bt01-bt06 also differ in topic, voice and slot (20:00), so T1 is a strong hint, not proof; that's why it asks for a big gap.

## T9: the step-up ladder (cadence, owner 25 Dec: "slowly increase the videos per day while watching the views")
Steps are whole numbers of posts a day. Slots are at least 2 h apart; the order slots are added in is 17:00, 23:00, 20:00 (3 a day), then 14:00 (4), 11:00 (5), 08:00 (6), then 2 h gaps after that.
1. **Baseline B** = median views of the 9 judged posts (24 h+) before the step. Today B = 718 (the nine posts from 19 Dec). If T1 shows the bold look differs from the old look by 1.3x or more, compute B only from posts of the look being posted.
2. **Step up** by exactly 1 a day only when ALL are true: six posts at the current step are 24 h old and passed (rule in the table row), `python3 tools/buffer.py` shows 7+ days scheduled at the NEW rate (posts per day x 7 in Studio), no step-up in the last 6 posts, and followers per post and the For You share did not fall (For You share stays above 85%).
3. **Step down** by 1 a day the same day the Drop rule fires (group median only, never one post). Hold there for six posts before trying again.
4. **Judge** on the 2-day run. Count only posts 24 h old or more. Never judge on fewer than 6 posts at a step.
5. **Why slow:** on 19 Sept 2026 nine posts in one day sent views to 76 a post. More posts only help if views a post hold: total daily views = posts per day x median.
6. Every change of step: update this table, `RULES.md` line 17 and `RULES-FROM-DATA.md`; tell the coordinator and the production thread the same day.
| T11 | ~~Does a live trend sound lift reach?~~ | **DROPPED 29 Dec** (Researcher): the "Huss Huss Huss" sound is a spoken chant (vocals, banned by the sound rules) and d01's "locked in" hook is close to the stale 2027 lock-in hype. Do not build d01. Reopen only with an instrumental trend sound and a non-lock-in hook. | - | - | dropped |
