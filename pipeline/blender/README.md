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
