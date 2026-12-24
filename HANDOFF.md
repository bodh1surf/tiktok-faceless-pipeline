# HANDOFF: read this first
**Rules: [RULES.md](RULES.md)** (the only rulebook). Roles: [TEAM.md](TEAM.md). Steps: `runbooks/`. History: [docs/worklog.md](docs/worklog.md). This file = where things stand; keep it under a page.

## Owner
Bodhi, UK time, TikTok **@xnqds** (about 1k followers). Business partner, not a client: brief, result first, plain words, no lists of questions. He types fast with typos, read for intent. Do it yourself where you can; hand over only sign-ins and app-only steps. Never swap in an easier option because the right one was hard to find.

## Where we are (24 Dec 2026)
- 23 Dec audit: 89 changes, approved by Bodhi 24 Dec. Status of every one: `audit/CHANGES.md`.
- Posts since 19 Dec get about 700 views (before: about 230) but 0-1 followers each and most viewers leave in 2 seconds. Bottlenecks: the opening, sameness, no reason to follow.
- Scheduled: old look to 5 Jan (left alone). Bolder test bt01-bt06, 20:00 daily 24-29 Dec. On hold: NO. 49-78 (scene faults fixed in code, not re-rendered).
- Next: results of the bolder test decide the look (`analytics/TESTS.md`), then new scripts under the new rules.

## Limits
- PC: GTX 1060 with driver crashes, so Studio work only. Cloud: 4 cores, no TikTok, no Edge TTS; use the GitHub `voices` and `render` workflows.
- One TikTok page at a time (a bulk load got us blocked on 6 Dec). Studio schedules 30 days ahead; scheduled posts can't be edited.

## Map
| Path | What |
|---|---|
| `scripts/`, `pipeline/v2/<id>/` | writing rules; one folder per video (script, voice, timings) |
| `pipeline/bold/` | current drawing kit (`bkit.py`, `people.py`) and engine. `pipeline/motiv/` = old look |
| `tools/` | setup, layoutcheck, selfcheck, phonesheet, stoptest, postcheck, sfx, buffer, getrender, hear |
| `reviews/`, `covers/`, `ready/` | gate, covers, ready-to-post folders + QUEUE |
| `posting/`, `analytics/`, `research/`, `references/` | logs, numbers, studies, clips for study only |
