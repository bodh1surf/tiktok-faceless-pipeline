# research/visual-study/

Frame and audio study of the 23 reference clips in `references/` (done 2026-12-05 by the Researcher).
Findings are written up in `../style-guide.md` and `../reference-breakdown.md`. This folder holds the evidence.

- `contact-sheets/` one image per clip: 12 frames spread evenly through the video (4x3 grid). Names match `references/` (first 12 characters).
- `visual_measurements.json` numbers per clip: share of near-black pixels, hard cuts per minute, how often the frame changes, which accent hues appear, and where the white content (text) sits (top / middle / bottom third).
- `tools/sheet.sh` makes a contact sheet: `tools/sheet.sh clip.mp4 out.jpg`.
- `tools/measure.py` makes the measurements: `python3 tools/measure.py references/*/*.mp4` (needs ffmpeg + numpy).

How to read `visual_measurements.json`:
- `black_frac` share of pixels that are near-black (luma < 20).
- `cuts_per_min` frames where the picture changes almost completely (hard cut or full-screen flash).
- `frac_frames_changing` share of 0.2 s steps where something visibly moves. 0.5+ = constant motion.
- `coloured_share_of_bright` share of bright pixels that are coloured. Under 0.05 = effectively black-and-white; the `hues` list is then noise.
- `white_by_third` where bright pixels sit: [top, middle, bottom].
