# Faceless motivational TikTok pipeline (v1)

Style: black bg, glowing white stick-figure line art, gold accent, bold Inter ExtraBold captions with accent word, deep AI voice, ambient pad + whoosh/sub-drop SFX. 1080x1920, 30fps, ~61s (Creator Rewards needs >60s).

## Steps (one video ≈ 5 min compute)
1. Write `script.json`: ~16-22 lines, each = one scene. `cap` = short on-screen caption, `*word*` = gold accent.
2. `python3 tts.py`   -> voice.wav + timing.json (Kokoro TTS, free/offline, voice am_michael)
3. `python3 audio.py` -> mix.wav (synth music bed, SFX, ducking)
4. `python3 render.py video_only.mp4` -> animation (scene functions `sc_<scene>` in render.py)
5. `ffmpeg -i video_only.mp4 -i mix.wav -c:v libx264 -crf 23 -preset slow -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -movflags +faststart -shortest out.mp4`

## Setup
pip install kokoro-onnx soundfile pycairo pillow numpy scipy
Models: github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{kokoro-v1.0.onnx,voices-v1.0.bin}

## Scaling
New topics reuse scene primitives (figure poses, phone, grid, counter, curve, crowd, wheel, stairs, pills). Each new script needs a few new scene functions; Claude writes these per video.
