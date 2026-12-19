# Review standards: build to pass first time

The Quality Reviewer approves only what meets every line below. Run the self-checks before you submit.
**The bar only goes up.** Every raise is added here first (see the changelog), so creators know before the next video.

## Hard gates (any miss = DENIED)
0. **First 2 seconds, scored on their own (needs 8.5/10 by itself, or DENIED).** Why: viewers leave at 0:01 on every post (analytics/RULES-FROM-DATA.md, read it before every build).
   - Measured (`python3 reviews/tools/first2s.py V words.json`, must PASS): hook caption fully on screen at frame 0 with no fade-in; picture moving at frame 0; voice starts by 0.10 s with no silent lead; hook phrase (first caption chunk) fully spoken by 1.5 s.
   - Judged: frame 0 is a *picture you'd stop for*, not an empty stage. YOU is big and glowing **plus a tension object already in shot** (a number, a crossed-out thing, a rival, a ✕/? ring). The first pop or change lands by 0.5 s and a second by 1.5 s. The hook is a direct "you"/bold claim with a curiosity gap, ≤8 words. No logo, title card or slow zoom-in start.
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
- Icons read instantly (no abstract forks). **No empty boxes or plain rectangles standing in for objects:** a wallet needs a fold + $, a window needs a view, a board needs content. Every line's picture must be readable within 0.5 s of the line starting. If in doubt, use arrows, ticks or ✕.
- Scenes change every 1-2 s by camera slide, with no hard cuts.
- The ending loops back to the opening picture.
- **No near-empty beats:** never more than 0.5 s of YOU alone, or YOU + only a small pill/tag. The next picture pops on the first word of its line, and the previous picture holds until then (m16/m18/m19/m20/m21).
- **Show the verb:** if the voice says chase, walk, notice, laugh, turn away, the figures do it on that word (not static pawns).

## Self-check before submitting (paste the results in your hand-off note)
```
python3 reviews/tools/holds.py V
python3 reviews/tools/capscan.py V pipeline/v2/<id>/words.json
ffmpeg -i V -af ebur128=peak=true -f null - 2>&1 | grep -A6 Summary
ffmpeg -i V -af silencedetect=n=-40dB:d=0.4 -f null - 2>&1 | grep silence_
```

## Changelog (raises)
- 2026-12-19 14:55: truth gate: no invented exact figures on screen (year-by-year values, percentages) unless the source states them; use rounded sourced numbers or shapes (m29).
- 2026-12-19 12:10: no near-empty beats (>0.5 s YOU alone / YOU + pill), show the verb on its word. Most common deny reason m16-m21.
- 2026-12-14 00:45: no empty boxes as props; each line's picture readable within 0.5 s (from m12/m13).
- 2026-12-13 20:20: gate 0 (first 2 seconds) scored separately; measured part + judged part; tool first2s.py. Linked analytics/RULES-FROM-DATA.md.
- 2026-12-13: first version, collected from all review rounds to date (o01-m09).
