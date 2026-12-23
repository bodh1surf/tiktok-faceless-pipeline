# bold: bolder-look engine (23 Dec 2026 test, bt01-bt06)
Huge Anton captions (max 3 words, one green keyword, black outline), full-width scenes, charts, 16:9 or 9:16 (`"aspect"` in script.json). Ticks/crosses are drawn shapes.
- `bkit.py` primitives + objects (pawn, jar, coin, bag, chart, calendar, door, envelope, book ...). `engine.py` captions, camera, render.
- `scenes_btNN.py` one picture per script line. `mkscript.py` builds `pipeline/v2/<id>/script.json` from `production/bolder-test/<id>.json` (+ `caps_<id>.json` overrides; token `$420,000=5` = shown text covering 5 spoken words).
- Voices: GitHub Actions `voices` (rows in production/voice-queue.md). Do not push to main while a voices run is in progress (its commit can fail to rebase).
- Render (cloud, ~4 min / 50 s on 4 cores): `cd pipeline/bold && pip install pycairo && cp ../v2/fonts/Anton-Regular.ttf ~/.fonts && fc-cache -f && python3 engine.py ../v2/bt03 scenes_bt03`
- Stills: `python3 engine.py ../v2/bt03 scenes_bt03 1.0,5.5` writes prev_*.png.
