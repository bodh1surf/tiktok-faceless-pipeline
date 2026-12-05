# v2 pipeline: 16:9 faceless videos (voice only)

Based on competitor research (16:9 on black, hook on screen from frame 0, voice from 0.0s, no hard cuts, concrete numbers).
Music is NOT baked in: add a trending sound in TikTok when posting (see ../../sound-id/sounds.md).

## Make a video
1. Create `vNN/script.json` (lines: scene id, spoken text, short caption; `*word*` = gold accent).
2. `python3 tts2.py vNN`  -> vNN/voice.wav + vNN/timing.json (Kokoro TTS, needs kokoro.onnx + kv.bin in cwd)
2b. Exact captions: `tts2.py` also writes `vNN/words.json` (when each word is spoken). For voices made earlier run `python3 words.py vNN`.
   Source: Edge voice word boundaries if available, else offline pocketsphinx alignment (works in the cloud). engine.py then pops each caption word in on the frame it is spoken (`cap_lead`, `cap_pop`, `even_captions` in script.json tune/disable it).
3. Write `scenes_vNN.py` with a `sc_<scene>(ctx, u, d, t)` function per scene id plus `sc_end` (reuse helpers from engine.py).
4. Preview stills: `python3 engine.py vNN 0,5,10`
5. Render: `python3 engine.py vNN` -> vNN/out.mp4 (1920x1080, 30fps)

Setup: `pip install kokoro-onnx soundfile pycairo pillow numpy scipy`
Models: https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ (kokoro-v1.0.onnx -> kokoro.onnx, voices-v1.0.bin -> kv.bin)
