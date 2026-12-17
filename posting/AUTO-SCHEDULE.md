# Auto-schedule rule (owner, 6 Dec 2026 13:56 UK)

As soon as the Quality Reviewer APPROVES a video, the Video Maker uploads it to TikTok Studio **fully finished** and schedules it, no need to ask.

**Fully finished = all of these, or it is NOT scheduled:**
- Reviewer APPROVED (reviews/...md says APPROVED)
- caption + hashtags (from the video's script.json / batch README)
- its own unique cover (week-1 explore: every cover different)
- AI-generated content toggle OFF (owner 17 Dec 22:19: "never click ai generated content"; replaces the old label-on rule), visibility Everyone, 1080p60 upload copy (<10 MB)
- the best-fitting sound from the researched sound list (research/sounds, reference sound-id list) added in Studio, voice 0 dB, sound about -20 dB

**Cadence:** 1 per day. Next free day after the last scheduled slot (Sun 6 / Mon 7 / Tue 8 Dec are taken), so the next is Wed 9 Dec, then Thu 10, and so on.
**Times:** vary across slots, rotating 20:00 / 17:00 / 23:00 UK (time test, see test-schedule.md).
**Log:** add the row to `posting/test-schedule.md` and `analytics/tracker.csv` (post_time_local, sound, cover_file, theme).
**How:** PC Remote Control, Chrome, TikTok Studio, one page at a time (TikTok rate-limits bulk fetches).
Never schedule old pre-fix drafts (no-repost rule). Never post anything that is not complete.
