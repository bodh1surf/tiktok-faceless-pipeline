# scripts/

Owned by the **Scriptwriter** role (see `TEAM.md`). Video scripts ready for the Video Maker.

**Read `WRITING-RULES.md` before writing any script** (discplined.mind hook formula + standing rules).

Each batch folder holds one pipeline-ready `*.json` per video (same format as `pipeline/v2/vNN/script.json`:
`text` = spoken line, `cap` = on-screen caption with `*gold*` words, `gap` = pause after the line) plus a
`README.md` with the TikTok caption, hashtags, sound, fact sources and pronunciation flags.

To render: copy a script to `pipeline/v2/vNN/script.json`, run `tts2.py vNN` (on the owner's PC, Edge voice),
then write the matching `scenes_vNN.py`. Scene names in the JSON are hints; rename freely.

| Batch | Date | What |
|---|---|---|
| `batch-02/` | 2026-12-05 | 10 scripts, 2 per test style, all in Emma's voice |
| `overnight/` | 2026-12-05 | o01-o11: 5 money explainers, 3 people stories, 1 hype, + Max vote serial and wallet story (extras). Trend-checked. |
| `batch-04/` | 2026-12-06 | 6 scripts on the discplined.mind formula: 4 growth (35-55 s), 2 money (61 s+), with `word`, `diagram`, `punch`, `theme`. |
| `batch-05/` | 2026-12-06 | c01-c06 for 21-25 Dec + spare: 3 money (61 s+), 2 Christmas, discplined.mind formula. |
| `batch-06/` | 2026-12-13 | d01 (SUPERSEDED by `pipeline/v2/d01/script.json`, motiv format, 38 s, vyzee - SLOWED): 20 s "nobody else is locked in, except you" trend piece (sound-led, minimal voice). |
| `pipeline/v2/mNN/` | 2026-12-13+ | From now on motiv-look scripts are written straight into `pipeline/v2/<id>/script.json` (m11-m13, d01) and queued in `production/voice-queue.md`. |
