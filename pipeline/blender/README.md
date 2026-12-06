# Blender 3D figures (test)

Test of real 3D mannequin figures to replace the 2D stick figures. Green theme from `research/style-guide.md`
(accent #2BD97C, green-tinted near-black, grid floor = system C "3D grid world", spotlight = system A).

- `figure_test.py` - builds the scene in Blender (procedural mannequins, walk cycle, grey crowd, spotlight snap,
  grid floor, dust, camera push-in) and renders PNG frames.
- `finish.py` - adds Anton word-by-word captions (key word green), glow, vignette, grain; encodes MP4.

Output: `videos/tests/3d-figure-test-01.mp4` (5 s).

## Run
```
pip install bpy==5.3.0            # free Blender as a Python module (Python 3.13)
ENGINE=CYCLES SAMPLES=10 python figure_test.py frames/ 1280 720 30 1
python3 finish.py frames/ 30 out.mp4
```
Env: `ENGINE=CYCLES` (default Eevee), `SAMPLES`, `FS`/`FE` frame range, `ONLY=<frame>` single still.
Args: `OUT_DIR width height fps step`.

## Speed note
The cloud container has no GPU: Cycles CPU ~12 s/frame at 720p, so the test is 720p 30 fps.
Owner standard is 4K 60 fps; that needs a GPU (the owner's PC) or hours in the cloud.

## Full video: o09 "Stop telling people your plans" (3D)
- `kit3d.py` shared kit: grid floor, lights, mannequin figures + `pose()` (walk, run, cheer, sit, slump), props, 3D text.
- `o09_go_quiet.py` scene: 3 sets on one grid (A crowd/you, B 28 vs 39 min bars, C the doer), camera glides between them,
  all beats timed from `pipeline/v2/o09/words.json`. Posed per frame by a handler (no keyframes).
- `finish_video.py` word-timed captions (Anton, *accent* green + glow), glow, vignette, voice; master + <10 MB upload copy.

On the owner's PC (GTX 1060, Blender 5.2):
```
"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b -P pipeline\blender\o09_go_quiet.py -- OUT_DIR 1920 1080 60
python pipeline\blender\finish_video.py OUT_DIR pipeline\v2\o09 master.mp4 videos\ours\overnight\o09-3d-go-quiet.mp4
```
Stills only: set env `ONLY=1.0,9.0,20.5` (seconds).

## 3D v2: neon look (2026-12-06) — PAUSED, resume here
- Kit `neon3d.py` (Richard-style glowing outlines, mirror floor, stars, bloom). Scene `b02_01_car_3d.py` (car payment script, gold theme). Look test `lookdev_neon.py`. Stills in `previews/b02_01_3d/` (cloud Cycles + PC Eevee).
- **Never render on the owner's PC** until they say the GPU is fixed (driver 0x116 crashes, 2026-12-06).
- Cloud render (bpy 5.3 venv + `apt install libegl1 libegl-mesa0 libgl1-mesa-dri`, `EGL_PLATFORM=surfaceless`), 720p30, ~6 s/frame:
  ```
  EGL_PLATFORM=surfaceless ENGINE=CYCLES SAMPLES=6 python b02_01_car_3d.py FRAMES 1280 720 30
  ```
  Frames already on disk are skipped. Frames 1-347 of 2,086 are saved in project files
  `renders/b02_01_3d_720p30/frames_0001-0347.tar` (untar into FRAMES first).
- Then: `python finish_video.py FRAMES ../v2/b02_01 master.mp4 upload.mp4 --fps 30 --accent FFC94A --cap-y 0.80`
  -> Quality Reviewer (internal 3D test, NOT for posting; owner sees 3D only after Reviewer APPROVED).
