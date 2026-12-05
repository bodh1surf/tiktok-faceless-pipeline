# tiktok-faceless-pipeline

Makes original faceless motivational / money TikToks: black background, glowing line-art figure, bold captions synced to an AI voice. Goal: post, measure, double down on what works, grow to monetization.

**New here? Read [HANDOFF.md](HANDOFF.md) first:** goal, history, decisions and to-do list.

## Layout

| Path | What |
|---|---|
| `HANDOFF.md` | Goal, history, decisions, to-do. |
| `pipeline/v2/` | **Current** 16:9 renderer, voice-only export. |
| `pipeline/v1/` | Old 9:16 renderer with synth music. |
| `videos/` | Videos we made + posting notes. |
| `references/` | Owner's reference clips (other creators, study only), Shazam sound list. |
| `research/` | Competitor research: report, stats, transcripts, downloaded videos, frames. |
| `analytics/` | Video tracker (`tracker.csv`), stats puller/scorer (`track.py`), winner/loser rules. |
| `docs/` | Tooling and environment notes. |

## Setup

Needs Python 3.10+ and ffmpeg on PATH.

```bash
pip install -r requirements.txt
cd pipeline/v2
# TTS models (one time, ~350 MB)
curl -L -o kokoro.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -L -o kv.bin      https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

Windows: `pip install pycairo` ships wheels; get ffmpeg from https://www.gyan.dev/ffmpeg/builds/ and add it to PATH.

## Voice

`tts2.py` has two engines, picked by `"engine"` in `script.json`:

- `edge` (default for our videos): free Microsoft neural voices (`pip install edge-tts`). Natural and expressive. Needs internet, so run it on a normal PC.
- `kokoro`: offline and free, but flat. Fallback only.

Pick a voice by ear: `python voice_samples.py` writes short samples of 8 voices to `samples/`.

Mispronounced words (for example "live" in "live your life"): add a respelling to `pipeline/v2/pronunciations.json`, like `"live your": "liv your"`. It changes only the spoken text; captions stay as written.

## Make a video (v2)

All commands run from `pipeline/v2/`.

1. Create `vNN/script.json`: one line per scene (scene id, spoken text, short caption; `*word*` = gold accent).
2. `python tts2.py vNN` -> `vNN/voice.wav` + `vNN/timing.json`
3. Write `scenes_vNN.py` with a `sc_<scene>(ctx, u, d, t)` function per scene id plus `sc_end` (reuse helpers from `engine.py`).
4. Preview stills: `python engine.py vNN 0,5,10`
5. Render: `python engine.py vNN` -> `vNN/out.mp4` (1920x1080, 30fps)
6. Post on TikTok, add a trending sound at low volume (see `docs/sounds/sounds.md`).

Example: `v02` (62s "$10 a day" explainer) and `v03` (24s "your year" hype).

## Posting

Upload manually for now. Automation options: TikTok Content Posting API (needs a developer app + audit) or a scheduler like Buffer / Later / Metricool.
