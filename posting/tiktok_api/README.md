# TikTok drafts uploader (official Content Posting API)

Sends finished videos straight to the owner's **TikTok inbox as drafts**. It never publishes.
Owner then opens TikTok > Inbox, adds the sound, pastes caption, posts (~1 min).

- Script: `tiktok_drafts.py` (Python 3, standard library only)
- Scopes: `user.info.basic`, `video.upload` (inbox upload; no direct-post audit needed)
- Login: Login Kit for **Desktop**, redirect URI `http://localhost:3455/callback/`, PKCE
- Limits: max 5 pending drafts per 24h; init 6 requests/min; login refresh lasts 365 days
- Secrets: `.env` (client key/secret) and `.secrets/token.json` live only on the owner's PC, git-ignored
- Log of sends (no secrets): `posting/draft-uploads-log.csv`
- `legal/`: privacy policy + terms pages for the developer app form

## One-time setup (owner)
1. developers.tiktok.com > log in with your TikTok > create a developer account (free).
2. Manage apps > Connect an app. Fill name, icon, category, description; Platform = **Desktop**; Terms + Privacy URLs (see `legal/`).
3. Add products **Login Kit** (redirect URI above) and **Content Posting API**; scopes `user.info.basic`, `video.upload`.
4. Fastest: switch to **Sandbox**, add your TikTok account as a target user, use the sandbox client key/secret. Or submit for review (few days).
5. On your PC run `python tiktok_drafts.py login`: first time it asks for the client key + secret (secret hidden) and saves them to `.env`.
6. `python tiktok_drafts.py login` (approve in browser), then `python tiktok_drafts.py upload ../../videos/ours/<video>.mp4`

If login fails with a PKCE error, retry with env var `TIKTOK_PKCE_B64=1` (standard base64url challenge).

Docs: https://developers.tiktok.com/docs/en/content-posting-api-get-started-upload-content ,
https://developers.tiktok.com/docs/en/login-kit-desktop , https://developers.tiktok.com/docs/en/add-a-sandbox ,
https://developers.tiktok.com/docs/en/oauth-user-access-token-management
