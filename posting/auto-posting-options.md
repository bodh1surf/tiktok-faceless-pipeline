# Auto-posting options (checked 5 Dec 2026)

**Key constraint:** our videos are exported voice-only and the trending phonk sound is added in TikTok's sound picker. Anything that publishes *fully* automatically from outside TikTok posts the file as-is, so **no trending sound**. (Third-party tools only get TikTok's Commercial Music Library, and only for Business accounts; we're on a personal/creator account.) So the realistic "auto" is: **video lands in TikTok ready, owner adds sound + taps Post (~1 min).**

| Option | Cost | Sound? | What the owner must do | Verdict |
|---|---|---|---|---|
| **Manual in TikTok app** | Free | Yes | Upload from phone, add sound, paste caption | Use for the 5 tests now |
| **TikTok Studio (desktop web) scheduler** | Free | Limited (desktop sound library is smaller; trending phonk may be missing) | Upload at tiktok.com/tiktokstudio, schedule 15 min to 10 days ahead | Good if the sound is available there; test it once |
| **Buffer free** | Free | Only if you use its reminder/notification mode and finish in app (check when connecting) | Make Buffer account, connect TikTok; 3 channels, 10 queued posts per channel | Good free reminder/queue |
| **Metricool free** | Free | Trending music only for Business accounts | Account + connect TikTok; 20 posts/month, 1 brand, 30 days analytics | Useful mainly for its free analytics |
| **Later** | Paid for TikTok publishing | Notification mode | Paid plan | Skip |
| **TikTok Content Posting API: inbox upload (`video.upload`)** | Free | **Yes** (owner finishes the post in app) | Make a TikTok developer account + app, get `video.upload` approved, authorise once. Then our pipeline pushes each finished video to the owner's TikTok inbox daily | **Best long-term "auto" route** |
| **TikTok Content Posting API: direct post** | Free | No | Dev app + TikTok audit. Unaudited apps can only post **private** (SELF_ONLY), max 5 users/day. TikTok's guidelines say an uploader "for accounts you or your team manage" is not an acceptable use, so audit is likely refused | Not viable |

## Recommendation
1. **Now:** post the 5 tests manually (schedule in `test-schedule.md`). ~2 min each.
2. **This week:** try one video via TikTok Studio desktop scheduling. If the phonk sounds are in its library, schedule the whole next batch from there (free, native, 10 days ahead).
3. **Next:** set up the API inbox upload so videos arrive in TikTok automatically after rendering; owner adds sound + posts. Setup needed from the owner:
   - Sign up at developers.tiktok.com with the TikTok account, create an app (name, icon, privacy policy URL + terms URL: a simple GitHub Pages page works).
   - Add the Content Posting API product, request `video.upload` (needs a short demo video of the flow; Claude can build the script and record that).
   - Run a one-time login on their PC to authorise; Claude stores the token locally (never in the repo).
4. Skip paid tools until the account earns.

Sources: https://developers.tiktok.com/docs/en/content-posting-api-get-started-upload-content , https://developers.tiktok.com/doc/content-sharing-guidelines , https://www.socialync.io/blog/tiktok-content-posting-api-guide-2026 , https://buffer.com/pricing , https://metricool.com/premium-vs-free-metricool-plans , https://www.socialync.io/blog/how-to-schedule-tiktok-posts-2026
