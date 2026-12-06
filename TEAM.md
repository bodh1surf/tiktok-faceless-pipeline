# Team roles

Mirror of project memory file `team-roles`. Keep the two identical.

**Boss** = main project chat: plans, splits work, routes tasks to role threads named "<Role>: <task>".

**Change rules:** on "add / rename / change / remove role X", update project memory + this file (on main) immediately and confirm. If a role's thread is deleted, ask whether to remove the role. Every thread reads this before starting and sticks to its role.

| Role | Job | Owns | Current thread |
|---|---|---|---|
| Scriptwriter | Writes scripts, hooks, captions | `scripts/` | Scriptwriter: next video batch |
| Video Maker | Renders videos with the pipeline | `pipeline/`, `videos/`, voices | Video Maker: re-renders and scheduling (cmsg_0153Ns7NoqJxko3h3uuC2QYgMrb7qtRbLSPVhi2LZTcMqm) |
| Post Scheduler | Posting schedule, captions, hashtags, sounds | `posting/`, sound list | Post Scheduler: posting schedule for tests |
| Analytics | Tracks views and retention, says what to double down on | `analytics/` | Analytics: set up video tracking |
| Researcher | Researches trends, styles, UI/layout, colours, animations, voices and everything else in a video. Makes no videos and posts nothing | `research/` | Researcher: trends, styles and visuals |
| Quality Reviewer | Every finished video is sent here: frame-by-frame check of UI, captions, animation, timing, colour, pacing and audio/caption sync vs `research/style-guide.md` + `research/deep-dive/`; writes `reviews/<video-id>.md` (timestamped flaws + fix prompt) and sends the prompt to Video Maker. **Gate to drafts (owner 2026-12-06):** watches every video 3-4 full passes before writing the prompt; nothing enters TikTok Studio drafts without an APPROVED verdict; a resubmitted video that is still bad is DENIED again until it's good. Makes no videos, posts nothing | `reviews/` | Quality Reviewer: review queue (cmsg_0153Ns7NoqJxko3h3uuC2QYgT2FAfUHMDSmAfHA8698qV4) |
| Cover Designer | Designs a big-title cover image for each video so the profile grid looks like a series (emerald theme). Posts nothing | `covers/` | Cover Designer: series cover images |
