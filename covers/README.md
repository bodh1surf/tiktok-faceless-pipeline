# Covers (Cover Designer)

> **CURRENT (24 Dec 2026):** new covers = `new_covers.py` (uses `entry2()` in `template.py`): the video's own colours, its main object big in the still, giant white word, no text under 40 px, saved as JPG. The older sections below are history; covers already made are left alone.

Cover images (1080x1920) so the TikTok profile grid reads as a series. Rules come from `research/covers/README.md`.

## Current style (v2, 2026-12-05)
Film still from the video (clean 4K frame, captions off), cropped 9:16 like an editorial poster. One hero number in emerald, tiny JetBrains Mono labels, sharp hairline tags, a fixed series mark top-left ("MONEY MATH — 01"), grain + vignette. **No** pills, rounded boxes, centred Anton headlines, glow on text, or second accent. Everything inside the grid-safe box y 240-1680.

**Chosen standard (2026-12-06, owner let Claude pick): layout B.** Earlier options (best01 samples in `out/`, side by side in `out/best01-variants-sheet.jpg`):
- **A film still:** figure off-centre, small label + "$472,000".
- **B editorial number:** giant cropped "472K", tiny labels, small figure.
- **C price tags:** two sharp mono tags with leader lines, no headline.

## Files
- `make_cover_v2.py` + `covers_v2.json` — current generator; one JSON entry per cover (frame, crop, text items, tags, lines).
- `grab_frame.py` — renders a clean 4K still from a `pipeline/v2/<video>` dir with captions off: `python covers/grab_frame.py best01 20 covers/stills/best01-20s.png`.
- `stills/` — source frames. `fonts/` — JetBrains Mono (OFL). Install to `~/.fonts` before rendering.
- `out/` — rendered covers, named `<video id>-<variant>.png`.
- `rejected/` — v1 (big Anton headline, pill badge, rounded figures): owner called it AI slop. `make_cover.py` is that v1 generator, kept for reference only.

Run: `python covers/make_cover_v2.py covers/covers_v2.json [id-prefix]` (needs pycairo, pillow, numpy).

## Overnight batch (2026-12-05)
Layout B covers for o01-o09 + o11 in `out/oNN-<slug>.png` (contact sheet `out/overnight-sheet.jpg`). Built by `layout_b.py` (edit SPECS, run it, then `make_cover_v2.py`).
Series marks: money videos = "MONEY MATH — NN" (best01 = 01, o01-o05 = 02-06); people/psychology videos = "HUMAN NATURE — NN" (o06-o09, o11 = 01-05).
Rule: hero numbers never bleed off the edge (a cut digit changes the number). Frames picked to avoid in-scene numbers clashing with the hero; top/bottom fades hide in-scene over-lines and labels.

## Colour themes (2026-12-06)
Videos now use mixed themes (`"theme"` in `pipeline/v2/<id>/script.json`: green | mono | red | grey). `layout_b.py` reads it and sets the cover's accent to match (same colours as `engine.py` `_TH`). Re-grab stills after a theme change: `grab_frame.py` renders with captions off.

## Test week: a different cover per video (owner, 2026-12-06)
Owner wants every video's cover to be different in week 1 so we learn what works. **Current generator: `week1.py`** (16 styles, S01-S16, none repeat; the accent follows each video's theme). It overwrites `out/oNN-*.png` / `out/bNN-*.png`. Don't re-run `layout_b.py` + `make_cover_v2.py` for these ids, or you'll overwrite them with layout B.
Style per video: `cover-log.csv`, also in `analytics/tracker.csv` (`cover_style`, `cover_file`, `theme` columns). Contact sheet: `out/week1-sheet.jpg`.
S01 film still + label · S02 editorial number · S03 price tags · S04 pure still · S05 question · S06 split · S07 close-up · S08 serif quote · S09 subtitle still · S10 inverted poster · S11 one word · S12 newspaper headline · S13 vertical text · S14 receipt · S15 dot grid · S16 lowercase minimal.

## THE TEMPLATE (owner, 2026-12-06 evening) — current standard, overrides the test-week styles
One look on every cover so the grid is one series: greyscale still from the video, giant white JetBrains Mono hero (a number or 1-2 words), short emerald rule, mono label above + sub below, "NO. NN" (posting order) top-left in emerald. Only the text, number and still change.
Make covers: add a line to `VIDEOS` in `template.py`, then `python covers/template.py`. Grid preview: `out/template-grid-preview.jpg`.
