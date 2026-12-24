# Scheduling an approved video
Rules: `RULES.md` 13-19. No need to ask Bodhi. The steps are in `runbooks/video-maker.md` section 8.
1. `python3 tools/postcheck.py ready/NNN-<id>` must say PASS (sound, length, hashtags, cover, file size, AI label OFF, Everyone).
2. Schedule in Studio, one page at a time. Watch it once in the editor: right sound, right level, covers the whole video, cover right.
3. Log it: `ready/QUEUE.md`, `posting/test-schedule.md`, `analytics/tracker.csv` (length, voice and sound filled in, not blank).
