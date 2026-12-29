> History only. Rules in here are superseded by `RULES.md`. Researcher and others: add dated entries at the end.

# Work log (dated, older entries may be superseded by §0-8)

## Earlier history (Dec 1-5)
- Dec 1: 23 reference clips; pipeline v1 (9:16, synth music) → owner called the music "AI slop".
- Dec 4: Shazam of references (slowed phonk); competitor research on 8 accounts (390 videos) → switch to 16:9.
- Dec 5: pipeline v2 (16:9, voice-only); Edge voices replace Kokoro; repo created; 5 style tests; batch 02; overnight batch o01-o11; posting via Studio drafts in Chrome.

## 2026-12-05 · Batch 02 rendered
- Owner: only Emma (main) and Ava (backup) voices; lineup round 2 rejected.
- 10 videos in videos/ours/batch-02/ (README has exact sound + backup per video). Explainer/Max/who-wins all 68-82s (>60s for Creator Rewards); hype/insult 24-27s.
- New pipeline/v2/kit.py: reusable scene builders, so a new video = script.json + a ~20-line scenes file.
- Owner rule: every delivered video states exactly which TikTok sound to add (+ backup).
- To do: owner listen-check 07 ("a loan"), post per test schedule, log 48h stats.

## 2026-12-05 · Researcher: style guide
- New `research/style-guide.md`: colours, layout, animation, captions, voice pacing, sounds, top 10 pipeline upgrades. Scriptwriter and Video Maker should follow it.
- Key facts from the 23 references: 22/23 are 16:9; 16/23 pure black-and-white (one accent max: gold or red); 15/23 have no hard cuts (continuous morphing); something moves ~65% of the time.
- `research/reference-breakdown.md` (per-clip table), `research/trends-2026-12.md` (Dec trends, Creator Rewards/AI-label rules, sources), `research/visual-study/` (evidence + tools).
- **Channel colour theme (owner pick 2026-12-05): emerald green #2BD97C accent on green-tinted near-black (#070A08 → #121A15). Red #E5322D only for losses. No more gold accents.** See `research/theme-options/`.

## 2026-12-05 · Researcher: deep dive
- `research/deep-dive/README.md`: measured micro-details from 71 videos + 390 stats. Key rules: frame 0 never empty; captions type on word-by-word (~0.25 s/word), change every ~1.8 s; nothing still >1 s; ~180 wpm, ~9-word sentences, 3+ numbers per 100 words; end on a 1-3 word command that loops back to the opening visual; explainers 70-79 s; always add a named sound.

## 2026-12-05 · Researcher: standout accounts
- `research/standouts/README.md`: @rovo.animation (19K followers, hits 0.7-6.5M), @consumer_vs_creator (15K, hits 0.8-2.2M), @moneyinmono (167K, hits 4.9-9.2M). All vertical, mostly no voice, split-screen 'same start, two paths' simulations with month counters and live $ counters, recurring mascots, a 1-line verdict at the end and a question in the description.
- Recommendation: add a 'Same salary. Two choices.' simulation series (green = smart path, red = costly path), tested without voice at 15-30 s and 70 s.

## 2026-12-05 · Researcher: trend sweep (rolling)
- New `research/trends/` with dated sweeps; first: `research/trends/2026-12-05.md`.
- **STALE flags:** plain "same salary, two choices" splits cooling (moneyinmono recent 6-100K, hits are old pins); "2027 lock in / get up" hype and "would you take the deal" what-ifs are crowded/low.
- **Still working:** calm money explainer (cryothum fresh 2.3M). **Rising:** people/emotion stories (bad boss vs good boss 739K-6.5M) and vote-in-comments serial parts.
- Researcher now re-sweeps every few days.

## 2026-12-05 · Cover Designer: series covers
- New role **Cover Designer** (owns `covers/`). Makes a big-title 1080x1920 cover per video so the profile grid looks like a series; emerald theme; posts nothing.
- v1 sample rejected by owner as "AI slop" (moved to `covers/rejected/`). v2 style from `research/covers/`: film-still frame + one mono hero number, sharp tags, no pills. 3 best01 variants (A film still / B editorial number / C price tags) in `covers/out/` for owner to rate. Covers for the overnight batch (o01-o09) follow as Video Maker commits them.
- Brand: new TikTok pfp + bio "the math nobody showed you." set live on @xnqds (owner allowed pfp + bio only). Files in `brand/`.

## 2026-12-05 · Video Maker: hook test planned
`scripts/hook-tests/best01/`: 3 first lines for the flagship (A big number = control, B loss "could cost you", C curiosity "?"). Post A first, then B 3-4 days later, C only if B doesn't win. Winner = +5 pts on 2-3 s retention at 48 h. No renders until owner says go.

## 2026-12-05 · Analytics: weekly trend bot
- `analytics/bot.py` + GitHub Action `analytics-weekly.yml` (Mondays 09:00 UTC, free): pulls public counts, keeps `history.csv`, draws `trend.svg` (views, likes %, comments %, saves % per video), writes `report.md` with improving/worse verdict and SPAM IT / DROP calls per style.
- To-do: once posts go live, fill `post_time_local` + `url` in `tracker.csv`; check the first Monday run worked (Actions tab). If TikTok blocks GitHub, run the bot on the PC.


## 2026-12-05 · Researcher: cover research
- `research/covers/README.md` + `screens/` (cryothum, moneyinmono, rovo, consumer_vs_creator, richardknows22 grids; Pinterest editorial numbers). Winners use a **film-still frame + one number, tiny or no text, sharp corners, mono fonts**; nobody uses big centred headlines or pill badges. Rules sent to Cover Designer; 3 variants (A film still, B editorial number, C price-tag labels) for owner to rate.
## 2026-12-05 · Video Maker: exact caption timing
- Captions used to appear on an even estimate across each line: on average **0.9 s off** the spoken word (up to 5.6 s) over 15 videos / 395 words.
- Now each caption word pops in on the frame its word is spoken (`pipeline/v2/words.py` -> `<video>/words.json`, read by engine.py). Timings come from the Edge voice's own word boundaries (saved by tts2.py on the PC) or, offline, pocketsphinx forced alignment (works in the cloud, no downloads).
- Caption words that aren't said (e.g. "$472,000" when the voice says "half a million") are spread between the nearest matched words.
- words.json made for all existing videos (one line in v05, "Buy. Borrow. Die.", couldn't align and falls back to even spread).
- Before/after clip: `videos/tests/caption-timing-before-after.mp4` (best01, first 24 s).

## 2026-12-05 · Video Maker: 3D figure test (Blender)
- 5 s test of real 3D mannequins (replacing 2D stick figures), green theme: `videos/tests/3d-figure-test-01.mp4`. Code: `pipeline/blender/`.
- Free Blender 5.3 (`pip install bpy`) runs in the cloud, no PC needed; CPU-only so ~12 s/frame at 720p (test is 720p 30 fps). Full 4K 60 fps would need the owner's PC GPU.
- Waiting on owner review. No full videos, drafts or posts from this test.

## 2026-12-05/06 · Video Maker: overnight batch of 10 (owner asleep, overnight mandate)
- 10 new videos, scripts by Scriptwriter (`scripts/overnight/`), fact-checked by Researcher: o01 credit-card trap, o02 retire ×25, o03 quiet millionaires, o04 time vs ownership, o05 coffee myth (Emma), o06 two bosses, o07 who claps for you, o08 200 days with parents (Emma), o09 go quiet (hype), o11 lost wallets (Emma). o10 (Max part 1, comment vote) skipped: needs a part 2.
- Files + sounds + captions + facts: `videos/ours/overnight/README.md`. Covers: `covers/out/oNN-*.png` (layout B, series marks MONEY MATH / HUMAN NATURE).
- New shared look: `pipeline/v2/stage.py` (grid floor, spotlight, counters, rays, bars, speech bubbles) so each video is one `scenes_oNN.py`.
- Render split: cloud renders 1080p60 + <10 MB Studio upload copy; the owner's PC renders 4K60 masters (kept on PC, `videos/ours/overnight/masters/`, gitignored). `engine.py` takes `VM_SCALE` / `VM_PRESET` env overrides.
- Voices made on the PC (Edge, 7 Ava / 3 Emma). Fixed o08 maths ("one more day a year = +10%").
- Drafts: the PC Remote Control session saves each video as a TikTok Studio draft (caption, hashtags, cover, AI label, sound). Log: `posting/draft-uploads-log.csv`. Nothing posted or scheduled.
- Blender thread is making a 3D version of o09 as an A/B extra (`o09-3d`).
- Status 03:40 UTC: 9 of 10 saved as Studio drafts (o01-o08, o11) with cover, caption, AI label, music at -20 dB. o09 file is on main, draft pending (PC session hit its usage limit). 4K master done for o01 only (on PC); rest continue at idle priority.
- Sound reality: most README sounds aren't in Studio's library (Goldeneye/MBK, particles/velours, "I'm With You" slowed) and Tuesday is a 1:00 clip there, so 8 drafts use Inspiring Violins (D'MICHEL LEB) and o07 uses Moment Of Reflection. Owner can swap sounds in the app before posting. Pinned comments must be added after posting.

## 2026-12-06 · Video Maker: o09 in 3D (Blender)
- Full 61.4 s 3D version of o09 "Stop telling people your plans": `videos/ours/overnight/o09-3d-go-quiet.mp4` (1080p60, 9.2 MB). Handed to the overnight batch as the o09-3d A/B against the 2D o09.
- Rendered with Eevee on the owner's PC GTX 1060 (~2 s/frame, ~80 min for 3684 frames). Master stays on the PC: `renders\o09-3d\o09-3d-go-quiet-master.mp4`. Code: `pipeline/blender/` (kit3d.py, o09_go_quiet.py, finish_video.py).
- Known nit: the second ("kept quiet") bar shows as a flat slab before it grows (around 20 s). Fix next time by hiding bars until they start growing.

## 2026-12-06 · Owner feedback on the overnight batch
- **2D beats 3D by a lot.** Blender figures look blocky/basic with little animation; only the rising 28-vs-39 chart worked. **No more Blender videos for now.** Researcher checks whether any good 3D accounts exist; if not, drop 3D.
- **Green is no longer the fixed theme.** Next videos test colour schemes to see what performs: black/white, white/grey, black/red, white/red and others. `engine.py` now takes `"theme"` in script.json (`green`, `mono`, `red`, `grey`, all dark backgrounds); light/white-background themes still need building (inverted ink, no glow).
- Don't make new videos until the owner says.

## 2026-12-06 · Researcher: 3D study
- `research/3d/README.md` + screens. Only 2 accounts do good 3D: @richardknows22 (neon outline geometry + reflective black floor + 3D data bars, 27-298K) and @consumer_vs_creator (toon-shaded costumed characters + game timer, 0.8-2.2M). The rest is low-view AI 3D. If we test 3D again, copy Richard's neon-outline approach and make the rising chart the hero; otherwise stay 2D.
- Owner 2026-12-06: green is no longer the fixed theme; test many colour themes (white/black/grey, black+red, white+red...).

## 2026-12-06 · Researcher: @discplined.mind deep study
- `research/accounts/discplined.mind/` (README, videos.csv of all 37 posts, 23 frame screenshots). 1-month-old, 32.5K followers from 3 virals (1.5M / 881K / 485K; 20% like rate, 5-7% saves), median 2.9K otherwise. Same 16:9 pictogram format as ours, in greyscale. Copy: "you + verdict" hook, fake-accept then a profane flip, a metaphor diagram per line, grey others vs glowing-white YOU, giant outline keyword behind scenes, 35-55 s. Their designed covers did not lift views.

## 2026-12-06 · Hook test B on hold
B (best01b) rendered (`videos/ours/hook-tests/`) but **on hold**: owner rule, never post the same video twice even slightly changed. Future hook tests = different videos with different hook styles. Every video passes the Quality Reviewer before drafts.

## 2026-12-06 · Researcher: sound list
- `research/sounds/README.md`: 21 sounds checked in TikTok Studio's picker (13 calm voice beds, 8 phonk hype) with exact name/artist, length, mood, video type, volume, evidence. Caveat: Studio gives most as 1:00 clips. For videos over 60 s use Inspiring Violins (3:51) or add the sound in the app.

## RESUME PLAN after the usage reset (Video Maker, 2026-12-06 ~10:25 UK)
**State when paused**
- Approved by Quality Reviewer + saved as Studio drafts: **o01** (money explainer, 8.5/10, sound Interstellar) and **b01** (growth/discplined style, 8.5/10, sound VYZEE). Owner approved scheduling 3 days (1/day): o01 Mon 7 Dec, b01 Tue 8 Dec (time from Studio follower analytics, fallback 19:00 UK; see posting/test-schedule.md). Wed 9 Dec reserved for **o06** (people story) if its round 4 passes.
- Rendered, waiting for review: o06 r4 (chunk fixes), b02 r2 (twenties, red theme), o07 needs r3 (only chunking, scenes approved).
- Not yet re-rendered with the fixed engine: b03, b04, b05, b06, o02, o03, o04, o05, o08, o09, o11. Scene files are done (pipeline/v2/scenes_*.py); voices exist for all.
- Old pre-fix overnight drafts (o02-o11 with sound swaps) are still in Studio. Replace each one only when its fixed version is approved. Never post the old ones (no-repost rule).

**How to resume (cloud)**
1. `cp pipeline/v2/fonts/*.ttf ~/.fonts && fc-cache -f` (otherwise Anton falls back).
2. Render: `pipeline/v2/engine.py <id>` with `VM_SCALE=1 VM_PRESET=medium` (~9 min for a 60 s video). Then make the <10 MB copy: hqdn3d + single-pass x264 at 9.4*8*1024/dur-128 kbps (see the render2.sh logic in this file's history / posting notes). Run `python3 reviews/tools/holds.py <mp4>`.
3. Commit the mp4 straight away, then message the Quality Reviewer. Only approved videos go to drafts (PC Remote Control, Chrome, one page at a time; TikTok rate-limited us once).
4. Order: o07 r3 (should pass) → b02 r2 → b03 → b04 → b05/b06 (money, 61 s+) → o11 → o02 → o03 → o04 → o05 → o08 → o09.
5. The container restarts when idle and kills background renders. Run renders while a turn is active, or check them and relaunch.

**Engine (pipeline/v2/engine.py) features now** — spoken-word captions (digits for data/money, $/% inherited from the script caption, chunks never end on glue words/adjectives, one accent per caption, boxed key words on mono/grey, hook as one long line), caption scrim, labels ≥28 px, exit/enter, slide, zoom and wipe transitions (`"transition"`), floors grid/horizon/dots/rings/none (`"floor"`), themes green/mono/red/grey (`"theme"`), giant outline word per line (`"word"`), full-screen punch line (`"punch": true`, with an optional small visual), `"nocap": true`, end command via stage.end_cmd at ≤75 % height, tail ≈1 s.

**After the reset (owner asked)**: deep account analysis of all posted videos (time, colours, style, covers, sounds) once the 3 scheduled posts have 48 h of data.
- 13:32 UK update (old Video Maker thread, handing over): o06 r4 is on main (b1c0c49) and was sent to the OLD Quality Reviewer thread. Resend it to "Quality Reviewer: review queue" if that thread hasn't picked it up. Posting time is set to 21:00 UK (posting/test-schedule.md). The PC Remote Control is scheduling o01 (Mon 7) and b01 (Tue 8) and reports when it's done. b02 r2 is on main, not reviewed yet.

- 14:05 UK (Video Maker, new thread): **AUTO-SCHEDULE RULE (owner)**: every Reviewer-APPROVED video gets uploaded fully finished (caption, unique cover, AI label, best-fit researched sound) and scheduled by the Video Maker, 1/day from Wed 9 Dec, times rotating 20:00/17:00/23:00 UK. Details: posting/AUTO-SCHEDULE.md. Engine now: per-line "split" chunk overrides in script.json, chunks <0.7 s merge, stronger idle drift, punch push-in. Render: pipeline/v2/render_upload.sh <id> <dest> (~7 min per 50 s video when nothing else runs).

## 2026-12-06 18:45 UK · Repo Updater: memory + handoff rewrite
- Owner (16:12) asked for far more detailed memory. Rewrote HANDOFF §0-8 and TEAM.md; project memory split into 13 topic files.
- New owner rules captured: researched instrumental sounds only; one dark cover template; short catchy captions; bio removed + original pfp back; dark banner if possible; a video every day to Christmas, ~10k followers.

## 2026-12-08 · Researcher: trend sweep
- `research/trends/2026-12-08.md` (web only; Chrome offline). New trend that fits us: "In this town, nobody else is locked in… except me" (grey crowd vs glowing YOU). The 5 Dec stale flags stand.

## Video Maker handover (8 Dec 21:30 UK, thread "Video Maker: re-renders and scheduling" is long, rotate)
- Engine (pipeline/v2/engine.py) now: per-line "split" chunk overrides in script.json (check chunks with the exec-snippet in this thread's history: import engine top part and print SCENES chunks), chunks <0.7 s merge, punch lines always alone, caption-band check logs "CAPTION-BAND HIT t" (top 19%; end-card dim layer = known false hit), tag text auto-contrast (light fill -> solid #111 drawn after bloom; dark fill -> white), labels >=34 px, stronger idle drift. Render: pipeline/v2/render_upload.sh <id> <dest.mp4> (~9 min/70 s), then reviews/tools/holds.py. GOTCHA: when adding a trailing "# comment" with sed/replace, never put it mid-line before more statements (it swallowed calls twice).
- Approved + scheduled (sounds fixed to researched no-vocal list, template covers, one-line captions): o01 (6 Dec, FOCUS 3). The PC was re-creating b01, o06, o07, b02, o11, b03, o02, b05 in date order when it hit the plan usage limit (6 Dec 19:54); it resumed 8 Dec 21:00. Dates 7-8 Dec have passed: re-slot anything missed. Then schedule o04 (Tue 15 20:00, Inspiring Violins), b04 (Wed 16 17:00, HOPUR - Slowed), b06 (Thu 17 23:00, Cornfield Chase), o03 (Fri 18 20:00, Can You Hear The Music), o05 (approved 8 Dec, next free day). See posting/test-schedule.md + AUTO-SCHEDULE.md.
- In review: o08 r4. Rendering: o09, b02_01, b02_05 (old batch-02 scripts on the new engine; kit.py scenes look sparse, Reviewer may deny). Skipped batch-02: 03/04 (2027 hype), 07/08 (vertical Max), 09/10 (split who-wins).
- Next: batch-05 scripts c01-c06 (scripts/batch-05/, slots 21-25 Dec + spare) need voices on the PC (Edge TTS, one batch) and new scenes_cXX.py files, then render -> Reviewer -> schedule.
- 21:40 update: o08 r4 APPROVED (8.5), o05 r4 APPROVED; both need scheduling. o09 rendered (949b2ab) and sent to the Reviewer. b02_01 and b02_05 were NOT rendered (stopped at handover): render them in the new thread with pipeline/v2/render_upload.sh.

## Video Maker status (9 Dec 17:10 UK, thread "Video Maker: batch-05 and scheduling")
- PAUSED by owner: switching video type to copy the motivxmab style (Researcher studying). All re-render + batch-05 work stopped.
- Done: c01-c06 scenes (old look) + voices (PC, c676766), regapped in cloud (pipeline/v2/regap.py, 0.2 s gaps, originals *_orig). o09 r3 APPROVED. Engine "look":"v3" (quality-gap fixes) gated per video, only c06 set to v3 (pilot render failed KeyError 'outro', unfinished).
- Studio: only b02 10, o11 11, b03 12, b05 14 Dec were scheduled (o07 9 Dec and o02 13 Dec never were). Unscheduling those 4 waits on the owner's "yes unschedule" in the thread (PC session needs his own words).

## 2026-12-10 · Researcher: trend sweep
- `research/trends/2026-12-10.md`: discplined.mind 32.5K→43.5K ("Pick your price" 213K), now selling a course in bio. moneyinmono split format confirmed stale (flat followers, 11-57K). Rovo's "degree vs skills" 101K: values debates beat money-maths splits.

## 2026-12-13 · Researcher: trend sweep
- `research/trends/2026-12-13.md` (web only). Two live trends share one idea, "you locked in while others coast" ("Huss Huss Huss" animated chant + "except me"). Recommend one short trend-sound video: grey crowd coasting, glowing YOU working.

## 2026-12-19 · Researcher: what's working brief
- `research/briefs/2026-12-19-whats-working.md`: cryothum still gets 6-40K with 6-12-word proverb hooks; discplined.mind collapsed to 311-821 views on repetitive posts (same cap as us). For today's batch: short hooks shown at frame 0, payoff image at frame 0, ≥4 vertical 9:16 tests, ≥3 visual styles, mix 20-30 s + 60-70 s, the d01 trend piece, and post 2-3/day, not all at once.

## 2026-12-23 · Researcher: trend sweep
- `research/trends/2026-12-23.md`: cryothum 131.2K (18-43K per post, one-line hooks); discplined.mind 54.4K but recent posts only 0.6-2.2K; moneyinmono splits cooling. No new niche trend this week (Christmas).

## 2026-12-29 · Researcher: trend sweep
- `research/trends/2026-12-29.md` (web only, Chrome offline). No new fitting trend; the locked-in "Huss Huss Huss" sound is still live.
- Change: added test T11 to `analytics/TESTS.md` (make d01 with that sound, pass at 2x median views).
- T11 dropped the same day: Huss Huss Huss is a chant (vocals) and d01's hook is near stale lock-in hype. Do not build d01.
