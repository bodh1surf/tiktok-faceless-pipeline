# Runbook: Video Maker (step by step, no judgement calls)

Who: the Video Maker thread. Job: script.json -> voice -> scenes -> render -> checks -> Reviewer -> cover -> POST.md -> QUEUE -> Studio schedule.
Repo: `bodh1surf/tiktok-faceless-pipeline`, branch `main` (source of truth). Cloud clone: `/home/user/repo`. PC clone: `C:\repo\tikok auto account`.
Talk to the owner (Bodhi) only for results, blockers, or questions. Keep it short and put results first. Before anything else, read `reviews/STANDARDS.md` (the "Build template" table is the bar).

---
## 0. Never do these
- Never press **Post** or **Post now** in Studio. Only **Schedule**.
- Never turn the **AI-generated content** toggle on. It stays OFF (owner rule, 17 Dec).
- Never upload a video that isn't Reviewer **APPROVED** (`reviews/motiv/<id>*.md` says APPROVED).
- Never post the same video twice, even if it's changed. Never post old pre-fix drafts.
- Only use sounds from `research/sounds/README.md` (or `sound-id/sounds.md`). Use instrumentals only, never a random sound, and never the same sound twice in a row.
- Never type passwords or keys. Never delete anything in Studio without the owner's own "yes".
- Don't use subagents. Use free tools only. Commit and push every working file straight away.

---
## 1. Get a script
1. The Scriptwriter (or you) writes `pipeline/v2/<id>/script.json` with 12 lines. Each line has: `text`, `caps` (chunks split by `|`, one `*keyword*` per line, every spoken word included), `gap`, `picture`, and `punch: true` on line 9 or 10. Top-level keys are `title`, `caption`, `sound`, and `facts` (sources and maths).
2. Lengths: growth/people stories are **35-55 s**. Money explainers are **61 s or more**.
3. Check that `sound` is in `research/sounds/README.md`. If it isn't, pick one from that file that fits the mood and isn't next to the same sound in `ready/QUEUE.md`.

## 2. Voice (GitHub Actions, no PC needed)
1. Add a row to `production/voice-queue.md`: `| <id> | pipeline/v2/<id>/script.json | as script.json | QUEUED |`. Commit and push.
2. Dispatch:
   `gh api -X POST repos/bodh1surf/tiktok-faceless-pipeline/actions/workflows/voices.yml/dispatches -f ref=main -f 'inputs[ids]=<id1> <id2>'`
3. Wait (about 2 min per voice):
   `until [ "$(gh api 'repos/bodh1surf/tiktok-faceless-pipeline/actions/runs?per_page=1' --jq '.workflow_runs[0].status')" = completed ]; do sleep 20; done`
   Then run `git pull --no-rebase origin main`.
4. If the run **failed**:
   - Check the log with `gh api repos/.../actions/runs?per_page=1`. A merge conflict on voice-queue.md happens when someone pushed during the run. A TimeoutError comes from edge-tts.
   - In both cases, dispatch again with the same ids.
   - Don't push voice-queue.md while a run is going.
5. Fix the length, from `pipeline/v2`:
   - Too short (growth under 35 s, or money under 61 s): `python3 regap.py <id> --gap 0.5 --punch 0.5`, then `rm -f <id>/*_orig*`.
   - Still short: add words to the script text and caps, then re-voice (step 2).
   - Gap must stay at or below 0.55. Anything bigger fails M7, which requires pauses under 0.6 s.
6. Mispronounced word: add it to `pipeline/v2/pronunciations.json` and re-voice.

## 3. Scenes file (pycairo, motiv look)
1. Fonts are installed already. If not: `cd pipeline/v2 && bash install_fonts.sh` (or see HANDOFF.md).
2. Create `pipeline/motiv/<id>.py` like this:
   ```python
   from mkit import *          # shared kit: pawn, pill, stamp, ring, xmark, counter, jar, calendar, wallet, phone, door2, house, briefcase, clockface, coin_stack, hourglass ...
   def s0(t): ...              # one function per spoken line, s0..s11
   SCENES = [s0, ..., s11]; register(SCENES)
   ```
   - More objects you can import: `from m26 import coin, moneybag`, `from m27 import govt, cheque, cart, tv`, `from m28 import auto, calc`, `from m29 import building, mop`, `from m30 import heart, cup, resto`, `from m32 import paycheck, chart`.
   - Use word timing helpers: `wt(line, 'word')` gives the time the word starts, `S(line)` gives the line start, and `E(line)` gives the next line's start.
   - Animation helpers:
     - `k, a = pop(t, t0)` gives scale and alpha.
     - `with at(x, y, k): draw(...)` scales a drawing.
     - `seg(t, a, b)` runs 0 to 1 between a and b.
     - `eo` and `eio` are easings.
3. Layout rules (from the build template):
   - Canvas is 1920x1080. The floor is at `FLOOR = 640`.
   - YOU is `pawn(x, FLOOR, 300-340, 'you', 1)`. Others are `'grey'`.
   - Keep every head, prop, ring and pill **below y 210**. The captions sit at y 0-180.
   - Keep rings small: `ring(x, y, 80, t, t0)`. A ring grows to about 2.2× its radius.
   - Keep labels at least 20 px off YOU's head and at least 30 px off other heads. Keep props at least 20 px apart.
   - Each line's main object pops on the **first word** of that line, at `S(i) - 0.2`. Never show YOU alone, or YOU with only a pill, for more than 0.5 s.
   - When the voice says a verb (walk, take, laugh, turn, grab), the figure does it on that word.
   - Use real objects from the kit, never plain labelled boxes. The main object should be at least 200 px wide. Lines are 4-6 px.
   - Frame 0 shows YOU big and glowing, plus a tension object. The first pop lands by 0.5 s, and a ring by 1.2 s.
   - The last line goes back to the opening picture.
   - Numbers must be sourced or computed, and rounded with `~`. Put the maths in `facts`.
4. Preview stills before the full render:
   - `cd pipeline/motiv && python3 engine.py ../v2/<id> <id> 0.05,1.3,4,8,...` writes `../v2/<id>/prev_*.png`. Pick one time per line.
   - Tile them into one grid image with PIL and look at it.
   - Fix any overlap, any empty frame, or anything sitting in the caption band.
   - Delete the previews: `rm ../v2/<id>/prev_*`.

## 4. Render + upload copy
1. `cd pipeline/motiv && VM_SCALE=1 VM_PRESET=medium python3 engine.py ../v2/<id> <id>` (about 3 min).
2. `cd pipeline && bash motiv/upload.sh v2/<id> ../videos/motiv/<id>-<slug>.mp4`. This makes a 1080p60 copy under 10 MB at -15 LUFS.
3. Checks, from the repo root:
   - `bash tools/selfcheck.sh videos/motiv/<file>.mp4 pipeline/v2/<id>/words.json` (add `money` for money videos).
   - `python3 reviews/tools/first2s.py videos/motiv/<file>.mp4 pipeline/v2/<id>/words.json`
4. How to fix a failure:

   | Fail | Fix |
   |---|---|
   | M2 true peak too high | Run `LIM=0.62 VOL=2.2 bash motiv/upload.sh ...` again. If it's still high, try LIM=0.58 VOL=2.4. |
   | M2 too quiet | Raise VOL by 0.5. |
   | M4 tail over 1.0 s | Put `TAIL = 0.9` on the line after `from mkit import *`, then re-render. |
   | M7 pauses over 0.6 s | `regap.py <id> --gap 0.5 --punch 0.5`, then re-render. |
   | M8 length | See step 2.5. |
   | M9 near-empty span | Look at that time and pop the next object earlier. |
   | FIRST-2S | Frame 0 needs YOU plus an object, a pop by 0.5 s and a ring by 1.2 s. |
5. Pull a few frames with ffmpeg (`-ss T -frames:v 1`) and look at them.
6. Commit and push:
   `git add pipeline/motiv/<id>.py pipeline/v2/<id> videos/motiv/<file>.mp4 && git commit -m "<id> rendered; selfcheck PASS" && git pull --no-rebase origin main && git push origin HEAD:main`

## 5. Quality Reviewer
1. Send a message to the thread "Quality Reviewer: review queue" (cmsg_0153Ns7NoqJxko3h3uuC2QYgT2FAfUHMDSmAfHA8698qV4). Include:
   - the id and title, and the type (growth or money) with its length
   - the video path, words path, scenes path and commit
   - "selfcheck + first2s PASS"
   - the sound
   - for money videos, the maths
2. **DENIED**: do exactly the numbered fixes in `reviews/motiv/<id>*.md`. Nothing else.
   - Re-render, re-run the checks, commit.
   - Reply with "<id> rN ready (commit), same file" and one line per fix.
3. **APPROVED**: go to step 6.

## 6. Cover (one dark template)
1. Get the still:
   - `cd pipeline/motiv && NOCAP=1 python3 engine.py ../v2/<id> <id> 0.8` (pick a frame where YOU and the main object are both in shot).
   - Pad 400 px of black on top with PIL and save as `covers/stills/<id>.png` (1920x1480).
   - `rm ../v2/<id>/prev_*`
2. In `covers/template.py`, add one tuple after the last entry in `VIDEOS` (1-space indent):
   ` ("<id>-<slug>", "<id>.png", {"fx": .33, "fy": .714, "px": .5, "py": .97, "h": .78}, "KICKER LINE", ["HERO LINE 1", "HERO 2."], "SUB LINE."),`
   - fx is roughly YOU_x/1920 + 0.03. Raise it to move the crop right, so YOU and the object fit.
   - Keep each hero line at 10 characters or fewer. Long single words get huge and cover the picture.
3. Run `python3 covers/template.py`. Open `covers/out/<id>-<slug>.png` and check:
   - the hero text doesn't cover YOU's head
   - the NO. number is right (it comes from the list order)

## 7. POST.md + QUEUE
1. Copy the last `ready/NNN-*/POST.md` to `ready/<NO>-<id>-<slug>/POST.md`. Change these fields:
   - title and NO.
   - slot
   - video file
   - approval file
   - cover
   - caption: one short catchy line plus 5 hashtags
   - sound: exact name, artist, volume
2. Volumes:
   - -20 dB for soft beds (Time, Solas, snowfall, Can You Hear The Music).
   - -12 dB for normal tracks (FOCUS 3, two faced, Memory Reboot, METAMORPHOSIS).
   - -15 dB for hype tracks (Destroy it All).
3. Slot: the next free one after the last row in `ready/QUEUE.md`. That's 2 a day, **17:00 then 23:00 UK**. Never put the same sound in two slots in a row.
4. Add the QUEUE row:
   `| NO | <id> | Title | Day D Mon YYYY HH:00 | Sound - Artist (-N dB) | READY | \`ready/.../POST.md\` |`
5. Commit and push.

## 8. Schedule in Studio (owner's PC via Remote Control)
1. Only one PC session at a time. This thread owns it. Check with `remote_control_status`.
2. Send the job with `start_remote_control`, folder `C:\repo\tikok auto account`, using this exact text:
   > git pull. For each READY row in ready/QUEUE.md (top to bottom), one Studio page at a time: check Drafts + Scheduled so nothing is uploaded twice; upload the video file from POST.md; paste the caption exactly; set the cover from covers/out; in the editor add the exact sound at the listed volume (voice 0 dB, sound covers the whole video; if the exact track is missing use the backup and note it); AI-generated content OFF (never click it); Everyone can view; Schedule (never Post now) at the POST.md UK date/time. Open the scheduled post and check sound/cover/caption. Mark the row SCHEDULED (AI off) in QUEUE.md and POST.md, screenshot to posting/screenshots/, commit + push after each. If blocked, note it and move to the next.
3. If the PC is asleep, the job starts when it wakes. Don't send it twice.
4. Studio limits:
   - You can schedule 15 min to 30 days ahead. Rows further out stay READY until they're in range.
   - Scheduled posts can't be edited.
5. After it's done, log it in `posting/test-schedule.md` and `analytics/tracker.csv`.

## 9. End of day
1. Add a row to `production/daily-log.md`: scripts written, rendered, approved (and how many first-pass), scheduled, bank count, and the next target (best day + 1).
2. Post to the owner in one line: how many were approved and queued, the date range, and whether Studio scheduling is done or waiting for the PC.

## 10. Common Reviewer denials (avoid them up front)
- Near-empty beats: YOU plus a pill for more than 0.5 s. Pop the object on the first word of the line.
- Rings, stairs or name stacks reaching the caption band. Keep everything below y 210.
- Plain boxes standing in for a bank, gym or "big thing". Use govt(), moneybag(), dumbbell, house, and so on.
- Tiny objects: 25 px cars or 2 px lines. Make it one big object.
- Invented exact numbers. Round them with ~, and only use numbers that are sourced or computed.
- Pills sitting on coins or heads. Keep at least 20 px clear.

## 11. Lessons from the 20 Dec batch (m33-m62)
- **Import rule:** importing another motiv module registers THAT module's scenes. Only import at the TOP of a scenes file (before its own `register(SCENES)`), never inside a function (m45 once rendered m42's pictures).
- **Money videos (61 s+) use Inspiring Violins (3:51) at -20 dB**: every other listed track is a 1:00 Studio clip and stops early. Set `sound` in script.json and POST.md. Never put two Violins videos in adjacent slots.
- **Hook check before rendering:** the first-2-seconds tool wants the hook phrase spoken by 1.5 s. If a 5-word hook ends later, shorten the script line (3-4 words), push, THEN dispatch the voice run (a run dispatched before the push uses the old script).
- **Voice batches of 5-6 ids** (a 20-id run failed after 47 min). Do not edit scripts of videos already built; re-voice if you must.
- **Reviewer rules that cost most rounds:** text cards or number tags as the only picture (use coin stacks, jars, calendars, bank, hourglass objects and keep the number as a small label); labels over heads; objects within 40 px of the frame edge; anything above y 210 (caption band); YOU alone for more than 0.5 s (pop the second object at S(line)+0.05); beakers/stacks too tall (cap scale at 1.4 for jars, 1.7 for stacks).
- **Approximations** shown on screen need a tilde (~$28,000), computed figures must match the script facts exactly.
- **Slots:** 2 a day (17:00, 23:00 UK). Growth videos sit between Violins money videos; when growth runs out, leave the 23:00 slot empty rather than put Violins back to back.
