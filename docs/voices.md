# Channel voices (chosen by owner, 2026-12-05)

Free Microsoft Edge neural voices via `pipeline/v2/tts2.py` (`"engine": "edge"`).

| Role | Voice | Lineup # | Why |
|---|---|---|---|
| **Main** | `en-US-EmmaMultilingualNeural` | 17 | Owner: "doesn't sound AI" |
| Backup | `en-US-AvaMultilingualNeural` | 16 | Owner's second pick |

Same voice on every video; change delivery per style with `rate` / `pitch` in `script.json`:
- Aggressive / hype: `"rate": "+12%", "pitch": "+0Hz"`
- Calm / explainer: `"rate": "-2%", "pitch": "-2Hz"`

Samples: `docs/voice-lineup/` (25 voices), `docs/voice-lineup-2/` (20 more options; **rejected by owner 2026-12-05, use only Emma/Ava**).
