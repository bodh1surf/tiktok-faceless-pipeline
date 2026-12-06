# posting/

Owned by the **Post Scheduler** role (see `TEAM.md`): when to post, captions, hashtags, sounds, and how posting gets done.

| File | What |
|---|---|
| `test-schedule.md` | 5-day plan for the 5 style test videos (UK times, caption, hashtags, sound, checklist). |
| `auto-posting-options.md` | Free/cheap ways to auto-post, what each needs from the owner, recommendation. |
| `tiktok_api/` | Drafts uploader: sends finished videos to the TikTok inbox via the official API (setup steps inside). |

Videos live in `videos/ours/`. Results go to `analytics/tracker.csv` (Analytics role).

**Owner rule:** every video's posting entry must name the exact TikTok sound to add (track name + artist) and a backup.

## Rules (owner, 2026-12-06)
- **No reposts (owner, 2026-12-06).** Never post the same video twice, even slightly changed, because TikTok flags it as spam and cuts its views. The same script may only go out twice if the versions look clearly different (e.g. one 2D, one 3D). For now only 2D is made and posted. The o09-3d draft is NOT posted. 3D keeps improving in the background and reaches the owner only once it's the best we can do and the Quality Reviewer has approved it.
- **Quality gate (owner, 2026-12-06).** Every video passes the Quality Reviewer (reviews/) before it goes into drafts. If it's denied, it's fixed and resubmitted until it's approved.
- **Never post to fill a slot (owner, 2026-12-06).** Post only videos that passed every check and are genuinely ready. If none is ready, skip the day.
- **Posting plan (owner, 2026-12-06).** Post every approved video this week, 1-2 a day, at varied UK times (morning/afternoon/evening) and in mixed colour themes. Log each post in analytics/tracker.csv. Run one big analysis at the end of the week.
