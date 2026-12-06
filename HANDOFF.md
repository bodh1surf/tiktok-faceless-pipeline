# HANDOFF: read this first

Everything a new person or AI agent needs to pick up this project with zero context.

## 1. The goal

Grow an existing TikTok account (~1k followers, faceless motivation / money / self-improvement niche) to **monetization** (TikTok Creator Rewards: 10k followers + 100k views in 30 days, videos must be original and over 60 s to earn).

The loop:
1. **Make** original faceless videos in the style of the top accounts in the niche.
2. **Post** them (ideally automatically).
3. **Measure** views, retention, likes, shares per video.
4. **Double down** on formats/topics that win, drop what doesn't.
5. Repeat daily until monetized.

The owner wants output "exactly like the references or better".

## 2. The style (what we're copying)

Faceless videos on a **black background** with **glowing white line-art / stick-figure animation**, one accent colour (gold), **bold captions synced to a deep AI voiceover**, and a **slowed phonk** or emotive trending sound underneath.
See `references/` for examples and `research/competitor-report.md` for the full breakdown.

## 3. What has been done (timeline)

| Date (2026) | What happened |
|---|---|
| Dec 1 | Owner uploaded 23 reference clips (`references/`). Analysed them: all same style, 34-88 s. Built **pipeline v1** (`pipeline/v1/`): Kokoro TTS voice + synthesized music/SFX + pycairo stick-figure renderer + ffmpeg, 9:16, 61 s. Made `videos/ours/sample-01-war-for-attention.mp4`. |
| Dec 3 | Owner's feedback: the synthesized music sounds like "AI slop"; references use real TikTok sounds. |
| Dec 4 | Ran Shazam (from owner's PC, cloud is blocked) on 15 references: all identified, mostly slowed phonk. See `references/sounds.md`. |
| Dec 4 | Competitor research on 8 accounts: 390 videos' stats, 48 top/worst videos downloaded, frame-by-frame analysis, transcripts, sound ID. See `research/`. |
| Dec 5 | Built **pipeline v2** (`pipeline/v2/`): 16:9, voice-only export. Made two test videos: `test-02-ten-dollars-a-day.mp4` (62 s calm explainer, cryothum style) and `test-03-your-year.mp4` (24 s hype, noaudiences style). Posting notes in `videos/posting-notes.md`. |
| Dec 5 | Created this repo with everything in it. |
| Dec 5 | Owner: Kokoro voice is flat/boring and mispronounced "live". Switched to **free Microsoft Edge neural voices** (`tts2.py --engine edge`, generated on the owner's PC since the cloud can't reach Edge) + `pronunciations.json`. Re-rendered all 5 test videos. |
| Dec 5 | Poster: made `posting/` (5-day test schedule at 19:30 UK, auto-posting research). |
| Dec 5 | Owner decided: **no ElevenLabs** (stay on free Kokoro voice); Claude picks the account type (personal/creator); **test 5 styles**. Made styles 3-5 (`videos/ours/style3..5`), added 9:16 support to the engine for the vertical style. |
| Dec 5 | Scriptwriter wrote **batch 02**: 10 scripts (2 per style, Emma voice, explainers 64-78 s) in `scripts/batch-02/`, ready for the Video Maker. |
| Dec 5 | Scriptwriter wrote the **overnight batch** (`scripts/overnight/` o01-o11) from the Dec 5 trend sweep: explainers + people/emotion stories, no split-screen or 2027 hype. batch-02 hype/insult scripts now count as stale. |

## 4. Decisions made (and why)

- **No reposts (owner, 2026-12-06).** Never post the same video twice, even slightly changed, because TikTok flags it as spam and cuts its views. The same script may only go out twice if the versions look clearly different (e.g. one 2D, one 3D). For now only 2D is made and posted. The o09-3d draft is NOT posted. 3D keeps improving in the background and reaches the owner only once it's the best we can do and the Quality Reviewer has approved it.
- **Quality gate (owner, 2026-12-06).** Every video passes the Quality Reviewer (reviews/) before it goes into drafts. If it's denied, it's fixed and resubmitted until it's approved.
- **Never post to fill a slot (owner, 2026-12-06).** Post only videos that passed every check and are genuinely ready. If none is ready, skip the day.
- **Posting plan (owner, 2026-12-06).** Post every approved video this week, 1-2 a day, at varied UK times (morning/afternoon/evening) and in mixed colour themes. Log each post in analytics/tracker.csv. Run one big analysis at the end of the week.
- **Original videos only.** Never repost the reference clips: copyright strikes, and Creator Rewards disqualifies unoriginal content.
- **16:9 landscape on black, not 9:16.** 39 of 48 top competitor videos are 16:9; the vertical ones mostly flopped (except richardknows22). `_.anti_cheat._` went from 1-4k to 150k-690k views by switching to 16:9.
- **No synthesized music.** Owner rejected it. Export **voice-only**, then add a trending sound in TikTok's sound picker when posting (copyrighted tracks can't be baked in).
- **Voice starts at 0.0 s and the hook is on screen, moving, in frame 0.**
- **Concrete numbers and names beat vague quotes** (lucerum: named facts 100k-350k views vs quotes ~300).
- **No hard cuts:** continuous animation, morphs, camera moves.
- **Two formats to test:** calm explainer 60-80 s (cryothum: median 322k views) and short shouty/profane hype 17-31 s (noaudiences, anti_cheat).
- **Free tools only:** owner declined ElevenLabs. Voice = Microsoft Edge neural voices via edge-tts (free, expressive); Kokoro is the offline fallback only (owner found it flat).
- **Channel voice (owner pick):** main `en-US-EmmaMultilingualNeural` (#17), backup `en-US-AvaMultilingualNeural` (#16). See `docs/voices.md`.
- **Pronunciation fixes** go in `pipeline/v2/pronunciations.json` (spoken text only).
- **Personal (creator) account, not Business:** Business accounts can't use trending sounds.
- **Test 5 styles** (table in `videos/posting-notes.md`), then double down on the winner.

## 5. Current status

- Pipeline v2 works end to end (~3 min render per video).
- Five test videos (one per style) are ready but **not yet posted**.
- Auto-posting: **drafts uploader built** (`posting/tiktok_api/`, official API, inbox drafts only). Waiting on owner to create the TikTok developer app (sandbox) and run `login` on their PC.
- Owner hasn't given the TikTok handle yet.

## 6. To-do (in order)

1. **Post the 5 style videos**, one a day at 19:30 UK (Sat 5 to Wed 9 Dec), per `posting/test-schedule.md`.
2. Log each post in `analytics/tracker.csv` and fill stats at 24 h and 48 h (guide + winner/loser rules in `analytics/README.md`).
3. Pick the winning format and make a batch (5-10) in that style. Topic ideas: cryothum formula "surprising money claim -> Most people believe... -> Imagine someone who... -> one-line lesson".
4. **Set up auto-posting.** See `posting/auto-posting-options.md`. Fully automatic posting can't add trending sounds, so the plan is: test TikTok Studio desktop scheduling, then the Content Posting API inbox upload (`video.upload`, video lands in TikTok, owner adds sound + posts). Direct post needs an audit TikTok is likely to refuse. **Status 5 Dec:** uploader script done (`posting/tiktok_api/tiktok_drafts.py`); owner is setting up the developer app.
5. **Analytics loop:** `analytics/track.py pull` (yt-dlp) + TikTok Studio watch time, then `score`; double down per `analytics/README.md`.
6. Post daily (top accounts post 1-3/day).
7. Optional upgrades: ElevenLabs voice; a recurring character (richardknows22 style); more scene primitives in `pipeline/v2/engine.py`.

## 7. Repo map

| Path | What |
|---|---|
| `HANDOFF.md` | This file. |
| `TEAM.md` | Team roles (who owns what). |
| `README.md` | Setup and how to render a video. |
| `scripts/` | Video scripts (Scriptwriter). Latest: `scripts/batch-02/`. |
| `pipeline/v2/` | **Current renderer** (16:9, voice-only). |
| `pipeline/v1/` | Old 9:16 renderer with synth music (kept for scene primitives). |
| `videos/ours/` | Videos we made. `videos/posting-notes.md` = captions, hashtags, sounds. |
| `posting/` | Post Scheduler role: test schedule (UK times, captions, hashtags, sounds), auto-posting options, `tiktok_api/` drafts uploader. |
| `references/` | The owner's reference clips (other creators' videos, for study only, never repost), Shazam results, sound-ID clips. |
| `research/` | Researcher role. **`research/style-guide.md` = visual/audio spec for every video.** Also competitor research: report, stats CSV, transcripts, downloaded top/worst videos with frames, contact sheets. |
| `brand/` | Profile picture + bio. |
| `covers/` | Cover Designer role: series cover images (`make_cover.py`, `covers.json`, `out/`). |
| `analytics/` | Posted-video tracker, stats puller/scorer, weekly analytics bot (`bot.py`, trend chart `trend.svg`, `report.md`), winner/loser and spam/drop rules. |
| `docs/pipeline-notes.md` | Tooling constraints and environment notes. |

## 8. Gotchas

- Claude's cloud sandbox can't reach HuggingFace, edge-tts, ElevenLabs, Shazam or TikTok; it used the owner's Windows PC (`C:\repo\tikok auto account`) for Shazam and yt-dlp. On a normal PC everything works.
- Kokoro model files (~350 MB) aren't in the repo; the README has download links.
- Nobody (human or bot) should log into TikTok on the owner's behalf without asking.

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
