# Review standards: build to pass first time

The Quality Reviewer approves only what meets every line below. Run the self-checks before you submit.
**The bar only goes up.** Every raise is added here first (see the changelog), so creators know before the next video.

## Hard gates (any miss = DENIED)
1. **Hook:** frame 0 has the caption on screen and YOU at ≥25% of the frame height, at full glow, with a ring or pop by 0.3 s. Nothing still for more than 0.8 s, ever.
2. **Motion:** `python3 reviews/tools/holds.py V` gives still_share ≤0.10 and no holds ≥1.2 s.
3. **Captions:** word-synced, readable at phone size (64 px caps), one blue keyword. `python3 reviews/tools/capscan.py V words.json` shows nothing longer than a 1-2 frame crossfade. The next caption starts on its first word.
4. **No duplicates:** a hero or punch line is never also shown as the caption (`nocap`).
5. **Layout:** nothing important in the top caption band or the bottom third. **No box, icon or pill over or touching any head** (≥30 px clear; ≥20 px for YOU's own icons). Labels ≥18 px (key ones ≥34 px), near-white or accent. No grey-on-grey.
6. **Audio:** -15 ±0.5 LUFS integrated, true peak ≤ -1.5 dB, tail ≤1.0 s after the last word, mid-voice gaps ≤0.6 s (punch gaps excepted).
7. **Truth:** every number matches the voice within 0.8 s, and maths and facts are checked (sources in script.json).
8. **Originality:** no picture, list words or tag words taken from a reference video (e.g. his LOL/WEIRD/NO WAY/CRINGE tags, slope + laughers, YOUR FUTURE puzzle pieces, THE BUSINESS/TRIP/IDEA list, empty chairs, deathbed). Same beat → our own picture.
9. **Specs:** 1920x1080 60 fps, upload copy under 10 MB, voice only (sound added in Studio from the researched list).

## Quality marks (8.5 needs all of them)
- Every spoken line has its own picture, and the story reads with the sound off.
- Main subjects are ≥18% of the frame height (push in on table and boardroom shots).
- Icons read instantly (no abstract forks). If in doubt, use arrows, ticks or ✕.
- Scenes change every 1-2 s by camera slide, with no hard cuts.
- The ending loops back to the opening picture.

## Self-check before submitting (paste the results in your hand-off note)
```
python3 reviews/tools/holds.py V
python3 reviews/tools/capscan.py V pipeline/v2/<id>/words.json
ffmpeg -i V -af ebur128=peak=true -f null - 2>&1 | grep -A6 Summary
ffmpeg -i V -af silencedetect=n=-40dB:d=0.4 -f null - 2>&1 | grep silence_
```

## Changelog (raises)
- 2026-12-13: first version, collected from all review rounds to date (o01-m09).
