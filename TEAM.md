# Team roles

Mirror of project memory file `team-roles`. Keep the two identical. Last full rewrite: 2026-12-06 (Repo Updater).

**Boss** = main project chat (coordinator): plans, splits work, routes tasks to role threads named "<Role>: <task>", talks to the owner.

**Change rules:** on "add / rename / change / remove role X", update project memory + this file (on main) immediately and confirm. If a role's thread is deleted, ask whether to remove the role. Every thread reads this + the owner rules in `HANDOFF.md` §0 before starting and sticks to its role. When a thread gets long: start a new one with a summary, rename the old one "DELETE: ..." and resolve it.

**Flow:** Researcher → Scriptwriter → Video Maker → Quality Reviewer (loop until APPROVED) → Cover Designer cover → Video Maker uploads + schedules → Analytics measures → Boss decides what to double down on.

**Full automation (owner, 13 Dec 2026):** max videos/day, beat yesterday's count without lowering quality, no owner input. Loop + tracking: `production/README.md`, `production/daily-log.md`. Bar: `reviews/STANDARDS.md` (Reviewer raises it there first; creators self-check with `tools/selfcheck.sh` before submitting). Every APPROVED video gets `ready/NNN-<id>/POST.md` + a line in `ready/QUEUE.md`. PC on = voice batch (`production/voice-queue.md`) + schedule the queue 30 days ahead; PC off = make.

| Role | Job | Owns | Current thread |
|---|---|---|---|
| Scriptwriter | Scripts, hooks, short catchy captions, facts with sources (`scripts/WRITING-RULES.md`) | `scripts/` | Scriptwriter (cmsg_0153Ns7NoqJxko3h3uuC2QYg9FifSrsyugj8gVnsKfSXpy) |
| Video Maker | Voices (on owner's PC), renders (cloud), upload copies, Reviewer fixes; since 2026-12-06 13:56 also uploads + schedules APPROVED videos in Studio; handling pfp revert + bio removal | `pipeline/`, `videos/`, voices | Video Maker: re-renders and scheduling (cmsg_0153Ns7NoqJxko3h3uuC2QYgMrb7qtRbLSPVhi2LZTcMqm); 3D side thread Video Maker: improve 3D (paused) |
| Quality Reviewer | 3-4 pass frame-by-frame review of every finished video vs `research/style-guide.md` + `research/deep-dive/`; writes `reviews/<batch>/<id>.md` (score, timestamped flaws, fix prompt) and sends the prompt to Video Maker. **Gate:** nothing reaches Studio without APPROVED; still-bad resubmits are DENIED again. Makes no videos, posts nothing | `reviews/` | Quality Reviewer: review queue (cmsg_0153Ns7NoqJxko3h3uuC2QYgT2FAfUHMDSmAfHA8698qV4) |
| Cover Designer | **One dark template on every cover** (owner 2026-12-06): greyscale still + giant white mono hero + emerald rule + "NO. NN" (posting order), `covers/template.py`. Layout B + week-1 styles are history. Posts nothing | `covers/`, `brand/` | Cover Designer: series cover images (cmsg_0153Ns7NoqJxko3h3uuC2QYgKXFRt5aKdv2zbCUtXeGfjZ) |
| Post Scheduler | Schedule plan, times, captions/hashtags, researched sound list (uploading itself is done by Video Maker) | `posting/` | Post Scheduler (cmsg_0153Ns7NoqJxko3h3uuC2QYgAnE2pNykpMQVfgjxoPtJHs) |
| Analytics | Tracker, 24 h/48 h stats, weekly bot, weekly deep analysis (Sat 12 Dec 10:00 UK) | `analytics/` | Analytics (cmsg_0153Ns7NoqJxko3h3uuC2QYgPEzr7461fdB7TGPddLkcDo) |
| Researcher | Trends, accounts, styles, UI, colours, animation, covers, sounds, voices, fact-checks. Makes no videos, posts nothing | `research/` | Researcher: trends, styles and visuals (cmsg_0153Ns7NoqJxko3h3uuC2QYgPMEkZzrKr3KuE6UNXaPxS9); Researcher: keep on new trends (cmsg_0153Ns7NoqJxko3h3uuC2QYg6xPG1EBRvWJfpibZnehEh5) |
| Repo Updater | Keeps HANDOFF.md, TEAM.md, READMEs and project memory detailed and current | docs | Repo Updater: detailed project memory (cmsg_0153Ns7NoqJxko3h3uuC2QYgLRAByKzM1Tnppwm5xWici1) |
| PC Fixer (temporary) | Owner's GPU driver crashes | — | PC Fixer: fix GPU crashes (cmsg_0153Ns7NoqJxko3h3uuC2QYgCbK6hBck9XNcZVhvVtWmS5) |
