# Channel voices (chosen by owner, 2026-12-05)

Free Microsoft Edge neural voices via `pipeline/v2/tts2.py` (`"engine": "edge"`).

| Role | Voice | Lineup # | Why |
|---|---|---|---|
| **Main (~75% of videos)** | `en-US-AvaMultilingualNeural` | 16 | Owner rule 2026-12-05 |
| Secondary (~25%) | `en-US-EmmaMultilingualNeural` | 17 | Owner: "doesn't sound AI" |

Split ~75% Ava / ~25% Emma across videos; change delivery per style with `rate` / `pitch` in `script.json`:
- Aggressive / hype: `"rate": "+12%", "pitch": "+0Hz"`
- Calm / explainer: `"rate": "-2%", "pitch": "-2Hz"`

Samples: `docs/voice-lineup/` (25 voices), `docs/voice-lineup-2/` (20 more options; **rejected by owner 2026-12-05, use only Emma/Ava**).

## Sound human (owner rule 2026-12-05)
- Keep rate within -4% to +8% and pitch within ±2Hz; bigger shifts sound robotic.
- Write like people talk: contractions, short sentences, the odd "look," / "here's the thing".
- Vary pauses: per-line `gap` 0.25-0.8s, longer before the punchline, not one fixed gap.
- One TTS call per sentence group (not per word) so intonation flows.
- Run check_voice.py (Whisper) and listen before rendering; fix mispronunciations in pronunciations.json.
