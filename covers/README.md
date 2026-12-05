# Covers (Cover Designer)

Cover images (1080x1920) so the TikTok profile grid reads as a series. Rules come from `research/covers/README.md`.

## Current style (v2, 2026-12-05)
Film still from the video (clean 4K frame, captions off), cropped 9:16 like an editorial poster. One hero number in emerald, tiny JetBrains Mono labels, sharp hairline tags, a fixed series mark top-left ("MONEY MATH — 01"), grain + vignette. **No** pills, rounded boxes, centred Anton headlines, glow on text, or second accent. Everything inside the grid-safe box y 240-1680.

Three layouts to rate (best01 samples in `out/`, side by side in `out/best01-variants-sheet.jpg`):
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
