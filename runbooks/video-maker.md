# Runbook: Maker

Who: the Video Maker thread. Job: script.json -> voice -> scenes -> render -> checks -> Reviewer -> cover -> POST.md -> QUEUE -> Studio schedule.
Repo: `bodh1surf/tiktok-faceless-pipeline`, branch `main` (source of truth). Cloud clone: `/home/user/repo`. PC clone: `C:\repo\tikok auto account`.
Talk to the owner (Bodhi) only for results, blockers, or questions. Keep it short and put results first. Before anything else: `RULES.md`, then `reviews/STANDARDS.md`. New container: `bash tools/setup.sh`.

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
Only build a script whose idea the Reviewer has passed. Lengths and sound: `RULES.md` 7 and 13.

## 2. Voice (GitHub Actions, no PC needed)
1. Add a row to `production/voice-queue.md`: `| <id> | pipeline/v2/<id>/script.json | as script.json | QUEUED |`. Commit and push.
2. Dispatch:
   `gh api -X POST repos/bodh1surf/tiktok-faceless-pipeline/actions/workflows/voices.yml/dispatches -f ref=main -f 'inputs[ids]=<id1> <id2>'`
   Five voices are made at once and runs don't queue behind each other: dispatch each script the moment it is ready, and keep drawing meanwhile.
3. Wait (about 2 min for the whole batch):
   `until [ "$(gh api 'repos/bodh1surf/tiktok-faceless-pipeline/actions/runs?per_page=1' --jq '.workflow_runs[0].status')" = completed ]; do sleep 20; done`
   Then run `git pull --no-rebase origin main`.
4. Each voice is saved to main as soon as it is made. If the run is red, the error line names only the ids that failed: dispatch those again.
5. Fix the length, from `pipeline/v2`:
   - Too short for its plan (`RULES.md` 7): `python3 regap.py <id> --gap 0.5 --punch 0.5`, then `rm -f <id>/*_orig*`.
   - Still short: add words to the script text and caps, then re-voice (step 2).
   - Gap must stay at or below 0.55. Anything bigger fails M7, which requires pauses under 0.6 s.
6. Mispronounced word: add it to `pipeline/v2/pronunciations.json` and re-voice.

## 3. Scenes file (`pipeline/bold/scenes_<id>.py`)
1. Copy `scenes_m78.py`: `from bkit import *`, `from people import *`, `from props import *`, `Q = Cue(); init = Q.init; S = Q.S`. One function per spoken line, `SCENES = [s0, s1, ...]`.
2. See everything you can draw: `cd pipeline/bold && python3 people_demo.py /tmp/demo.png` (people, places, 25 objects). `person(x, FLOOR, 560, 'stand', look='mom', to='cheer', u=...)`: looks are mom, dad, gran, grandad, friend, woman, man, boss, kid; `'you'` = the cyan viewer. Places: `kitchen() livingroom() diner() bedroom() office() street() shop(name) classroom(board)`. An object that isn't in `props.py` gets drawn there properly first; never a box with a label.
3. Time things on words, never on guessed seconds: `Q.pop(t, line, 'word')`, `Q.u(t, line, 'word', length)`, `Q(line, 'word')`. It stops with an error if the word isn't spoken.
4. Per scene: one lit place, one hero object or person, one giant word or number, the action on its word with something in the hands, a big change every 2-3 s. Counters run from the first frame. Green good, red loss, gold second accent. The engine adds the camera push, clean cuts, lighting, series tag and splits long captions.
5. script.json: `"series"`, `"part"`, `"sfx"` cues (see m78). Leave `"cut"` out (`"slide"` is the old crossfade, only bt01-bt06).
6. Symbols (tick, cross, heart) are drawn: `tick()`, `cross()`, never typed. Text in a box: `boxed()`/`fit()`.
7. `python3 tools/precheck.py <id>` (8 seconds) until PASS: layout, small labels, nothing still, and three pictures (phone, stills, blind). Fix everything you see here.
8. **Send the Reviewer the stills before rendering**: push the scenes file and name the id; the pictures are remade from it in 8 s. Draw the next video while you wait. Render only what passed.
(The old blue look is `pipeline/motiv`; only held videos use it.)

## 4. Render + checks
1. Only ids whose stills passed. Push, then render on GitHub, all together in one run (they render side by side): `gh api -X POST repos/bodh1surf/tiktok-faceless-pipeline/actions/workflows/render.yml/dispatches -f ref=main -f 'inputs[ids]=bt07 bt08'`. It makes the upload copy, runs every check and puts `<id>.mp4`, `<id>-checks.txt` and `<id>-phone.jpg` on the `renders` release. Fetch: `bash tools/getrender.sh bt07 <folder>`. About 5 min for a 50 s video.
   Or here: `python3 engine.py ../v2/<id> scenes_<id>` (about 4 min per 50 s), `bash pipeline/bold/upload.sh pipeline/v2/<id> <dest>.mp4`, `bash tools/selfcheck.sh <dest>.mp4 pipeline/v2/<id>/words.json`.
2. Fixes: M2 peak too high, re-run upload.sh with `LIM=0.62 VOL=2.2`; too quiet, raise VOL by 0.5. M7, `regap.py <id> --gap 0.5 --punch 0.5` and re-render. M9, pop the next object earlier. M10, draw the object from t=0. M11, it names the line and the text.
3. Look at `tools/phonesheet.py`, `tools/stoptest.py`, `tools/blindtest.py <mp4> <words.json>` and `tools/versus.py <mp4>` yourself before the Reviewer does. A picture mark of 1 is a no since 25 Dec.
4. Commit the scenes and script. The draft video stays on the `renders` release: it is replaced by the next render of the same id, so commit the video file only once it is APPROVED (`bash tools/getrender.sh <id> <folder>`, then check the file is the one the Reviewer passed). A video rendered here instead of on GitHub has no release copy, so commit it.

## 5. Quality Reviewer
1. Send a message to the thread "Quality Reviewer: review queue" (cmsg_0153Ns7NoqJxko3h3uuC2QYgT2FAfUHMDSmAfHA8698qV4). Include:
   - the id and title, and the type (growth or money) with its length
   - where the video is (`renders` release, or its repo path), words path, scenes path and commit
   - "selfcheck PASS", the stop-test rank you gave it
   - the sound
   - for money videos, the maths
2. Two rounds at most: a second DENIED = dropped or back to the Writer.
   **DENIED**: do exactly the numbered fixes in `reviews/motiv/<id>*.md`. Nothing else.
   - Re-render, re-run the checks, commit.
   - Reply with "<id> rN ready (commit), same file" and one line per fix.
3. **APPROVED**: commit the approved video file, then go to step 6.

## 6. Cover
Add `def cover(F, T):` to the scenes file (one hero object, one person at most, nothing cropped), `cd pipeline/bold && python3 cover_still.py <id>`, add a line to `covers/new_covers.py`, run it. Look at it at 130 px wide.

## 7. POST.md + QUEUE
1. Copy the last `ready/NNN-*/POST.md` to `ready/<NO>-<id>-<slug>/POST.md`. Change these fields:
   - title and NO.
   - slot
   - video file
   - approval file
   - cover
   - caption: search phrase + a question + 3-5 hashtags
   - sound: exact name, artist, volume
2. Volumes:
   - -20 dB for soft beds (Time, Solas, snowfall, Can You Hear The Music).
   - -12 dB for normal tracks (FOCUS 3, two faced, Memory Reboot, METAMORPHOSIS).
   - -15 dB for hype tracks (Destroy it All).
3. Slot: the next free one after the last row in `ready/QUEUE.md`. That's 2 a day, **17:00 then 23:00 UK**, plus one bold test at 20:00. Never put the same sound in two slots in a row.
3b. `python3 tools/postcheck.py ready/<folder>` must say PASS. Before scheduling, hear voice + music together (`tools/hear`, or play the draft in Studio).
4. Add the QUEUE row:
   `| NO | <id> | Title | Day D Mon YYYY HH:00 | Sound - Artist (-N dB) | READY | \`ready/.../POST.md\` |`
5. Commit and push.

## 8. Schedule in Studio (owner's PC via Remote Control)
1. Only one PC session at a time. This thread owns it. Check with `remote_control_status`.
1b. `python3 tools/buffer.py`: schedule as far ahead as Studio allows (30 days) at the daily number from RULES.md 17; no cap (Bodhi, 25 Dec). Rows beyond the limit stay READY in ready/QUEUE.md and are scheduled when a slot frees.
2. Send the job with `start_remote_control`, folder `C:\repo\tikok auto account`, using this exact text:
   > git pull. For each READY row in ready/QUEUE.md (top to bottom), one Studio page at a time: check Drafts + Scheduled so nothing is uploaded twice; upload the video file from POST.md; paste the caption exactly; set the cover from covers/out; in the editor add the exact sound at the listed volume (voice 0 dB, sound covers the whole video; if the exact track is missing use the backup and note it); AI-generated content OFF (never click it); Everyone can view; Schedule (never Post now) at the POST.md UK date/time. Open the scheduled post and check sound/cover/caption. Mark the row SCHEDULED (AI off) in QUEUE.md and POST.md, screenshot to posting/screenshots/, commit + push after each. If blocked, note it and move to the next.
3. If the PC is asleep, the job starts when it wakes. Don't send it twice.
4. Studio limits:
   - You can schedule 15 min to 30 days ahead. Rows further out stay READY until they're in range.
   - Scheduled posts can't be edited.
5. After it's done, log it in `posting/test-schedule.md` and `analytics/tracker.csv`.

## 8b. After posting (add to the next PC session)
- Reply to comments on posts under a day old; turn a good question into a video reply idea for the Writer. Pin the three best videos to the profile. Never write anything that hints how the videos are made.
- PC off when a slot needs filling: `buffer.py` under 7 days = message the coordinator **that day**, not when it hits zero (the old 7-10 day ceiling is gone).

## 9. End of day
1. Add a row to `production/daily-log.md`: scripts written, rendered, approved (and how many first-pass), scheduled, and days of buffer. No daily target to beat.
2. Post to the owner in one line: how many were approved and queued, the date range, and whether Studio scheduling is done or waiting for the PC.

## 10. Lessons that still hold
- Importing another motiv module registers its scenes: import only at the top of a file.
- Push the script first, then dispatch the voice run. Voice batches of 5-6 ids.
- Keep YOU and objects at least 60 px (16:9) or 115 px (9:16) inside the frame; no sideways camera sway.
- Text cards as the only picture, labels over heads and near-empty beats cost most of the old review rounds.
