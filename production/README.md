# production/ : full-automation daily loop (owner rule, Sun 13 Dec 2026)

Make as many top-quality videos a day as possible, beat yesterday's count every day by working faster, never by lowering quality. No owner permission or input needed.

## The loop
**PC OFF (most of the time) -> MAKE**
1. Scriptwriter writes scripts to `reviews/STANDARDS.md` + `scripts/WRITING-RULES.md`. Timeless only (no dates/years/holidays), so they still fit when they post months later.
2. Video Maker builds scenes, tests on dummy timings, queues the script for voicing (`production/voice-queue.md`).
3. Videos with voices: render in the cloud, upload copy (`pipeline/motiv/upload.sh`), run `tools/selfcheck.sh <mp4> <words.json>` (all PASS) + the visual checks in STANDARDS.md, then submit to the Reviewer. Aim: APPROVED on round 1.
4. On APPROVED: Cover Designer makes the template cover; Video Maker writes `ready/NNN-<id>/POST.md` + a line in `ready/QUEUE.md`.

**PC ON -> SCHEDULE + VOICE (burst, in this order)**
1. Edge TTS voices for every script in `production/voice-queue.md` (one batch, push to main).
2. Schedule every READY item in `ready/QUEUE.md` top to bottom until Studio is full 30 days ahead (Studio's limit). Fully finished each time: caption, cover, exact sound + volume, AI-generated toggle OFF (owner 17 Dec; Analytics 23 Dec: label-OFF posts median 718 views vs 234 ON), Everyone, final watch. One TikTok page at a time.
3. Studio drafts max 30: use drafts only as a fallback when scheduling fails.
4. PC off again -> back to MAKE.

**Posting cadence:** 1/day; 2-3/day only when Analytics says views hold. Extras fill future days. Bank anything past the 30-day window in `ready/`.

**Bar:** the Quality Reviewer raises the bar by editing `reviews/STANDARDS.md` first (changelog). Creators read it before each video.

## Tracking
`production/daily-log.md`: one row per UK day: made, approved first time, approved total, scheduled, target for tomorrow (= best day so far + 1).
