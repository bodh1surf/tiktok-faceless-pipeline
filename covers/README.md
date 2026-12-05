# Covers (Cover Designer)

Big-title cover images so the TikTok profile grid reads as a series. Emerald theme from `research/style-guide.md`.

- `make_cover.py` — renders 1080x1920 PNG covers (Anton title, Montserrat over-line, green glow, spotlight "you" figure, grain).
- `covers.json` — one entry per video: id, video path, series name, episode number, title lines (`[text, "white"|"green", size]`), tagline.
- `out/` — rendered covers, named after the video id.

Run: `python covers/make_cover.py covers/covers.json [id]` (needs pycairo, pillow, numpy; fonts in `pipeline/v2/fonts/` installed to the system, e.g. `~/.fonts`).

Layout rule: the profile grid shows about the centre 3:4 (y 240-1680), so every element stays inside it.
Status: sample #01 (best01) made 2026-12-05, awaiting owner feedback. Not uploaded to TikTok.
