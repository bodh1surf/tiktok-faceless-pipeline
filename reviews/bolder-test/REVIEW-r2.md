# Bolder-look test - round 2 verdicts (24 Dec 2026): all six DENIED 7.0-7.5
Round-1 fixes confirmed: lower-frame dead space gone, text cards mostly replaced by drawn objects, "~" added, FOLLOW moved, false 1% x 30 tile gone, MINUTES gap fixed, pill replaced by heart, YOU bigger.
Maths unchanged and correct. Selfcheck 16:9: only sub-second M9 warnings (bt03 36.5-37.3, bt04 7.9-8.4 and 18.7-19.5).

## ONE shared blocking flaw (new in r2): the scale/lift pushed content against the frame edges
YOU and scene objects are cropped by the left (or right) frame edge for seconds at a time. Add a hard horizontal clamp: every YOU, object and label stays >= 40 px inside the frame (1080p; 8% on vertical) for the whole beat, not just at scene start. Check at 0.3-0.5 s offsets: these are not transitions, they last 1-10 s.

## Per video (timestamps are where the crop/overlap is on screen)
- bt01 7.5: YOU cropped at the left edge 0:20, 0:28-0:30, 0:34-0:37, 0:40-0:41. Rest OK; "~$420,000" and "~$421K" fixed.
- bt02 7.5: YOU cropped left 0:20, 0:23-0:26, 0:28-0:29, 0:54. "$107,000 LOST" bar (0:38-0:42) is the floored number: use "~$108,000" or $107,728 to match. "LOOKS HEALTHY" label overlaps the bar tops (0:48-0:53). 0:13 and 0:18-0:19: YOU alone with a dot, over 0.5 s.
- bt03 7.0: YOU cropped left 0:02-0:03, 0:15-0:28 (about 10 s, every beat). YOU sits under the check mark at 0:13-0:16 and hides "STILL SEARCHING". Near-empty 36.5-37.3 s is real (about 0.8 s): add the object.
- bt04 7.5: YOU cropped left 0:02, 0:10 (envelope grid also touching), 0:24-0:26 (door grid cut at both edges); 0:27 door cropped. Near-empty 7.9-8.4 s and 18.7-19.5 s: add the object.
- bt05 7.5: YOU overlaps "122 HOURS" at 0:12-0:14 (covers the S); week cards cut by the left/right edge at 0:16-0:18 ("40H" cropped); YOU cropped at the right edge 0:17-0:19.
- bt06 7.5: frame 0 "FOUR THOUSAND" still runs edge to edge (caption margin not applied to the first caption); YOU cropped at the left edge 0:24-0:29 and 0:32-0:33 (over the bar); bed icon cut by the left edge 0:19-0:23.

## Verdict on the look
Close. After the edge clamp I expect 8.5 on bt01, bt02 and bt04 first try. Bold captions plus the lifted layout are better than the m-series on readability.
