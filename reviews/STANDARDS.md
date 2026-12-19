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

## Build template (locked 19 Dec 2026 from m16-m32, all approved at 8.5)
Build every new video to this and it passes first time. First-pass references to copy: **m23** (next time), **m31** (forgotten apps, money), **m17** (went quiet). 9 of the last 13 denials were the first three rows below; nothing else is new.

| Check before submit | Pass looks like | Denied for (examples) |
|---|---|---|
| **Every line's picture pops on its first word** and the old picture holds until then. Never YOU alone, never YOU + only a text pill/card, for >=0.5 s. | m27 r2: $3,000 card splits into 12 month slips on "three thousand"; m30 r2: empty wallet / 0-contacts phone instead of NO MONEY pills | m20 9-11 s, m21 12/15 s, m22 26-29 s (DO IT pills), m28 45-50 s (text cards), m29 3 s name pill, m32 32 s |
| **Nothing over a head or in the caption band.** Caption band = y 0-180 (1080p). Heads, towers, stairs, rings, tags all stay below y 210. Labels/pills >=20 px off YOU's head, >=30 px off others. Props >=20 px apart. | m25 r2: flat stairs, head ~90 px under captions; m24 r2: YOU shrinks to fit inside the door | m16 BUSY on head, m19 HIRING? on head, m24 DOOR 2 label, m25 YOU in captions, m30 name tower over BIG |
| **Show the verb on its word.** Chase, walk, notice, laugh, take, turn away, wake up: the figures do it. | m18 r2 stride; m21 r2 crowd walks off on "choose"; m24 r2 alarm rings + sits up | m16 frozen crowd, m18 no walk, m21 static |
| **Real objects, never plain boxes.** Use the kit below; a label alone is not an object. | columned GOVERNMENT (m27), $ money bag (m26), gym door + dumbbell (m22) | m22 gym box, m26 SMALL/BIG boxes, m28 BANK box |
| **Main subject big.** One object per beat, >=200 px wide (or >=18% of height). Curves/lines 4-6 px and frame-wide. | m28 r2 one big car + value bar; m32 r2 $ snowball 60->180 px | m28 timeline of 25 px cars, m32 2 px chart |
| **Numbers: only sourced or computed, rounded with ~.** Put the maths in script.json facts. Never invent year-by-year values or exact-looking figures. Prefer "less than half" over vague "small fraction". | m29 r2 "$8 MILLION" + DECADES coin stacks; m27/m28/m31 maths in facts | m29 r1 fake $1,711,369 / $7,027,533 |

**Object kit that has passed (reuse it):** wallet with fold + EMPTY, coin stacks, $ jar filling, $ money bag, cheque/card with amount, calendar (12 MONTHS / AGE 40 / DECADES / 48 MO), clock + alarm, hourglass, phone with app icons or contacts, laptop, house outline (draws in fast), columned building (GOVERNMENT/BANK), shop front with sign, door with label, bed, stage + spotlight + seats + EXIT, trophy, car (big), briefcase, grad cap, dumbbell, book, brick wall, START button, signpost, crowd of grey pawns with HA HA / ? / NEXT TIME bubbles, struck X on the word "no".

**Run before you hand off (all must PASS; M9 spans must each be checked by eye):**
`bash tools/selfcheck.sh V words.json [money]` (M1-M8 + M9 near-empty warning) and `python3 reviews/tools/first2s.py V words.json script.json`.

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
- 2026-12-19 16:25: build template locked from m16-m32 (table above) + M9 near-empty warning in tools/selfcheck.sh (reviews/tools/emptyscan.py). Bar unchanged, now written as a recipe.
- 2026-12-19 14:55: truth gate: no invented exact figures on screen (year-by-year values, percentages) unless the source states them; use rounded sourced numbers or shapes (m29).
- 2026-12-19 12:10: no near-empty beats (>0.5 s YOU alone / YOU + pill), show the verb on its word. Most common deny reason m16-m21.
- 2026-12-14 00:45: no empty boxes as props; each line's picture readable within 0.5 s (from m12/m13).
- 2026-12-13 20:20: gate 0 (first 2 seconds) scored separately; measured part + judged part; tool first2s.py. Linked analytics/RULES-FROM-DATA.md.
- 2026-12-13: first version, collected from all review rounds to date (o01-m09).
