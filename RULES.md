# RULES: the one rulebook (24 Dec 2026)
Every thread reads this first. If any other file disagrees, this file wins; fix the other file. A new rule **replaces** the old line here: delete the old one, never stack a second version. How-to steps live in `runbooks/`; numbers behind the rules in `analytics/RULES-FROM-DATA.md`.

## Goal
1. First post over **5,000 views**, then **2,000 followers**, then 10k. Not "beat yesterday's count": five good ideas a week beat thirty same-looking ones.
2. Nothing in the old thin-caption blue look (`pipeline/motiv`) is scheduled past **5 Jan 2027**. NO. 49-78 are on hold; they return only if re-made in the look that wins the test.

## Never
- Press Post / Post now (only Schedule). Upload without APPROVED. Post the same video twice, even changed. Delete in Studio without Bodhi's own yes.
- Turn the AI-generated toggle on: it stays **OFF** (Bodhi, 17 Dec). The numbers since are higher but it was a before/after split, not a test.
- Use a sound off `research/sounds/README.md`, or one with singing (Tuesday, After Dark). Invent a figure. Type passwords. Pay for tools. Bulk-load TikTok pages.
- Render on Bodhi's PC. Run two PC sessions at once.

## Idea and script (Writer, `scripts/WRITING-RULES.md`)
3. Write **10 hooks, keep 1**, and note in script.json (`"hooks"`) all ten. A hook = a **specific person or number + a surprising verdict**, 8 words or fewer. Advice hooks ("Stop waiting for motivation", "Be more disciplined") are banned.
4. At least half are **true, surprising numbers about people** ("What People Really Do": lost wallets, days left with your parents: our two longest watches). The rest: people you know (parents, friend who never pays, the quiet one). US-only topics (401k, tax refund) at most 1 in 6.
5. No fixed 12-line template, no fake-acceptance line, no obligatory loop ending. One line per video must be worth sending to one friend. **The surprise lands in the first 5 seconds** (the average viewer leaves there). Never the same shape or closing line as the last three. Invented people: told as "this mom" or "your friend", never "my", and nobody dies or falls ill.
6. Every video belongs to a **named series** shown on screen the whole time (`"series"` and `"part"` in script.json; the engine draws it). No spoken "next in...": only 1-2% of viewers get that far. Caption ends in a **question people can answer about themselves**.
7. Length: 20-30 s or 35-55 s. 60 s+ only for a story that needs it, until the account qualifies for payouts (10k followers).
8. One voice: **Andrew**. (bt01-bt06 keep the voice they were made with.)

## Picture (Maker, `pipeline/bold`)
9. Bold look: captions about double the old size (bold 16:9 fits 84% width), drawn shapes for ticks/crosses/hearts, art fills the frame, **one giant word or number per scene**, green for good, red for loss, **gold as the second accent**.
10. People have **limbs and do the verb** (`people.py`: walk, slump, cheer, refuse, phone...). Everyone but the viewer gets a `look=` (mom, dad, boss...), so no two people look the same. Scenes happen in **places** (kitchen, living room, diner, office, street...), not beside floating icons. Objects come from `props.py`; a new object is drawn properly there first, never a box with a label. Show the action, never a label naming it.
11. A big change every **2-3 s**; the main figure is not always bottom-left; use `shot()` to push in, pull back or follow.
12. Rotate looks; never three posts in a row that could be mistaken for each other.

## Sound and cover
13. Music goes on in Studio. No sound on back-to-back posts, and it must be at least as long as the video (`tools/postcheck.py` checks). Own effects: `"sfx"` cues in script.json, about one every 2-3 s; the render mixes them in. Listen to voice + music together before scheduling.
14. Covers: `covers/new_covers.py`, with a picture drawn for the cover (`pipeline/bold/cover_still.py`), not a cropped video frame. The video's own colours, its main object whole, a giant word, nothing under 40 px, JPG.
    Profile bio, exact: "stories about money and people. new part daily." Nothing on the profile hints at how videos are made.

## Quality gate (Reviewer, `reviews/STANDARDS.md`)
15. Faults are pass/fail, then five marks out of 2. **APPROVED = no faults, picture 2, phone 2 and 8/10 or more.** Phone-size sheet first, zoom second. Must place top 3 of 6 in the stop test, and pass the blind picture test (captions off, a stranger can tell what happens).
15b. **Stills are reviewed before the render** (`tools/precheck.py`, 8 s), the finished file after it. Nothing is rendered until its stills pass.
16. The Reviewer can reject the **idea**. **Two fix rounds at most**, then the video is dropped or re-scripted.

## Posting (Maker)
17. Posts a day = the step in `analytics/TESTS.md` T9 (4 a day on 31 Dec). Analytics raises or lowers it by 1 only on the T9 thresholds (up: median of 6 posts holds 85% of baseline views, repeat with no fixed top; down: only if the 6-post median falls under 75%, never for one weak post), and only with 7+ days scheduled at the new rate (`python3 tools/buffer.py`). Slots 2 h+ apart: 17:00, 23:00, 20:00, 14:00, then 11:00, 08:00. Skip a slot rather than fill it.
18. **No cap on videos made or scheduled** (Bodhi, 25 Dec): schedule every APPROVED video as far ahead as Studio allows (30 days), at the daily number from rule 17. When Studio is full, keep each finished video in `ready/` with caption, cover, sound and volume, and schedule the next one the moment a slot frees up. The review gate and the quality bar still come first. `python3 tools/buffer.py` shows how many days are scheduled; Analytics needs 7+ days at the new rate before raising it.
19. After a post: reply to comments in the first hour, answer good ones with a video, pin the best three videos (jobs for the next PC session).

## Learning (Analyst, `analytics/TESTS.md`)
20. One test at a time changes one thing. Never rank a group with fewer than 3 posts. Compare with our last 10 posts. Log 3-second hold, new followers and total followers every run.
21. Research weekly, and each sweep must name **one thing we change**, or it isn't finished.

## Working
22. Four roles: **Writer, Maker, Reviewer, Analyst** (`TEAM.md`). Strongest model for hooks and final review; cheaper ones for steps in a runbook.
23. Voices: GitHub `voices`. Renders: GitHub `render`. New container: `bash tools/setup.sh`; fresh copy of the repo: `bash tools/clone.sh <folder>` (about 30 s and 1.1 GB, not the full 2.6 GB). **Draft renders stay on the `renders` release; commit only the approved copy. Never rewrite or clear the git history.** The PC is only needed for Studio.
24. Talk to Bodhi only for a result, a blocker or a question: one or two plain sentences.
