# Overnight batch: engine-wide fixes (Quality Reviewer, 2026-12-06)

Reviewed: o01-o09, o11 (2D, `videos/ours/overnight/`, 1080p60 upload copies). o09-3d skipped (3D shelved).
These flaws repeat in most or all 10 videos, so they come from `pipeline/v2/engine.py` / `stage.py`, not the scene files. Fix once, re-render all.

## Measured vs top competitor videos (`research/deep-dive/`)
| Measure | Ours (10 videos) | Top refs | Verdict |
|---|---|---|---|
| Caption changes / min | 12-20 (median ~15) | 23 | too few |
| Typical gap between caption changes | 2.1-5.0 s | 1.75 s | too slow |
| Share of time fully still | 0.23-0.54 (median ~0.42) | 0.08 | far too static |
| Longest still hold | 1.8-3.7 s | 0.85 s | too long |
| Frame 0 lit + caption at 0.0 s | 10/10 | 78% | good |
| Voice starts | 0.0 s | 0.0-0.2 s | good |
| Silent tail after last word | 2.6-3.1 s (all 10) | fade ~0.7 s | too long, kills the loop |
| Integrated loudness | -14.2 to -15.2 LUFS | calm explainers -17 to -21 | fine |
| Lands back on opening visual | 10/10 | 3/6 | good |

## E1. Caption word-reveal stalls (worst bug)
When the caption text isn't word-for-word what's spoken, the reveal waits on unmatched words, so a stub sits on screen for 2-4 s.
Examples: o01 8-11 s `"I'M` · o02 7 s `"ONLY FOR THE` · o04 4-6 s `IT'S`, 18 s `THERE'S`, 51-55 s `A WORKER THAT NEVER` · o05 16-19 s `$1,825 A`, 44-46 s `USED CAR:` · o08 10-11 s `"NEXT`, 21-23 s `NOW:`, 46-48 s `CALL` · o11 9-12 s `"PEOPLE`.
**Fix:** map caption tokens onto the spoken line (fuzzy match; unmatched tokens get the time of the nearest matched neighbour or are spread evenly across the line). Rule: a partial caption may never sit > 0.6 s; the whole caption must be fully shown by 70% of the line's audio. A leading `"` must not count as its own token.

## E2. Caption blanks / too few captions
Most lines leave the caption area empty for 1-6 s (e.g. o06 11-15 s and 20-24 s, o07 34-39 s, o08 37-41 s, o04 22-27 s). Payoff bursts often have no caption at all (o04 65-66, o06 60-61, o07 62, o08 60-61, o09 58).
**Fix:** a caption is always on screen while voice plays; split any line > ~6 words into 2 captions so one changes every ~1.8 s; old caption dims to 30% then swaps (don't fade to nothing first). The burst must land on the lesson caption.

## E3. Labels too small to read on a phone
Letter-spaced over-lines, pill tags, chart axes and bar labels render at ~12-18 px on 1080p. A 16:9 video in the phone feed shows at ~0.2x, so these become 3 px specks (e.g. "WHAT YOU REALLY PAY", "MOST PEOPLE", "SEEN", "EACH DOT = 10 PEOPLE", "QUIT TO ESCAPE A MANAGER · GALLUP", "WILLPOWER", all chart axes).
**Fix:** any label that carries meaning ≥ 30 px tall at 1080p (≥ 2.8% of height); purely decorative ones delete. Max ~4 words per label. Pills: owner called pill badges "AI slop" on covers, so use sharp-corner tags or plain text with an underline instead.

## E4. Text collisions / clipping
- o01 0-4 s and 73 s: "THE BILL" label sits on the card's bottom edge and touches "$5,000".
- o01 58-60 s: "YOU" and "INTEREST" labels merge into "YOUNTEREST" while the figures walk together.
- o05 72-74 s: "FIX THE BIG THREE." overlaps the "HOUSING" label.
- o08 43-45 s: "90%" sits on top of "ALL YOUR TIME WITH THEM"; "BY 18" collides with "WHAT'S LEFT".
- o09 18 s / 22 s: "4 MIN" / "5 MIN" clipped inside short bars.
**Fix:** a layout check in `stage.py`: compute text bounding boxes per frame and push apart / hide the lower-priority label when they intersect; value labels go outside a bar when the bar is narrower than the text.

## E5. Cross-fade ghosting between scenes
Most scene changes double-expose two busy scenes with text for 0.5-1 s (o01 22, 43, 68 s; o02 8, 60 s; o03 60 s; o04 8, 22 s; o05 37, 48, 63 s; o06 18-19 s; o07 13 s; o09 4, 36 s; o11 37, 49 s). Looks muddy.
**Fix:** outgoing elements exit first (slide/scale down + dim, 0.25 s), incoming enter after; overlap ≤ 0.15 s and never two text layers at once. Better: keep one persistent element (the "you" figure or the counter) and morph the rest.

## E6. Same words twice on screen
Caption and in-scene big text say the same thing at once: o01 24 s, 49 s · o02 30-33 s · o03 29 s · o06 57-59 s · o08 5-7 s · o09 36-37 s, 55-56 s.
**Fix:** when a scene shows a hero text, the caption shows the next clause or hides; never both.

## E7. Too static
Still holds ≥ 1.2 s: o05 has 11, o08 has 11, o07 has 9. Worst: o06 and o07 hooks are still from 0.4-4.1 s; o05 29.9-32.5 s and 34.4-36.9 s; o08 34.6-37.2 s; o11 9.5-12.4 s.
**Fix:** global slow camera push-in (1.00 → 1.04 per scene) + gentle parallax on the grid floor + idle motion on figures (breathing/sway) + particles; nothing completely still > 0.8 s.

## E8. Small subjects, empty frame
Many scenes use under 40% of the frame; stick figures are ~60 px tall and often sit near the bottom (o04 50-61 s workers at the bottom edge, o07 20-25 s, o09 25-29 s). On a phone they disappear.
**Fix:** scale hero objects ~1.5x, keep the main action in the middle 60% of the frame, figures ≥ 120 px tall.

## E9. End: unsafe position + long silent tail
Final command ("STAY QUIET.", "CALL THEM.", "GET TO WORK.", "WOULD YOU?") sits at ~87-90% height, under TikTok's caption/handle overlay. The voice ends 2.6-3.1 s before the video does.
**Fix:** final command ≤ 75% height, at hero size (110-170 px Anton), with the accent hit on it; trim the tail so the video ends ≤ 1.0 s after the last word (fade 0.7 s) so it loops straight into the hook.

## E10. Numbers must match
o01 caption "$13,700" vs counter "$13,680", "$7,700" vs "$7,660" · o02 hook caption "YOUR NUMBER × 25" (wrong: spending × 25 = your number) · o11 burst fires at "70%" while caption says 72%.
**Fix:** caption and counter take the same value from script.json; payoff fires only after the counter lands.

## Not flagged on purpose
Green theme (owner is moving to colour tests; see style guide). 3D (shelved). Voices (owner-approved).
