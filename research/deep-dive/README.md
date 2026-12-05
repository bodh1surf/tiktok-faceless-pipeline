# Deep dive: the tiny details (Researcher, 2026-12-05)

Frame-by-frame, audio and stats study of **71 videos** (23 owner references + 48 downloaded competitor videos: 32 "top", 16 "bottom")
plus the **390-video** competitor stats sheet. Numbers come from scripts in `tools/` (raw output in `data/`). Where something is
my reading of images rather than a measurement, it says "(observed)". Rules distilled from this are at the bottom: **"Do this"**.

Images: `images/hooks-frame-by-frame.jpg` (first 3 s of 6 references, one frame every 0.25 s, 2 rows each) and
`images/ends-frame-by-frame.jpg` (last ~9 s, one frame every 0.5 s). Row order in both: notchnoir, selfwisedaily, liesyoutell2, noaudiences, cryothum, anti_cheat.

---

## 1. The first second (hooks)
| Measure | Refs (23) | Competitor TOP (32) | Competitor BOTTOM (16) |
|---|---|---|---|
| Voice starts at | 0.00-0.19 s (median 0.04 s) | n/a | n/a |
| First caption on screen | median 0.0 s (p75 0.2 s) | median **0.0 s** (p75 0.4 s) | median 0.15 s (p75 **0.8 s**) |
| Frame 0 has bright content (text/shape) | 15/23 | **25/32 (78%)** | 9/16 (56%) |
| Frame 0 brightness (0-255) | 19 | **24** | 16 |

So: top videos are visibly "on" in frame 0; flops more often open on a dark/empty frame. (measured, `data/timing_out.json`)

Hook mechanics (observed, `images/hooks-frame-by-frame.jpg`):
- **The scene is already built in frame 0**; only the caption is empty. The caption then **types on word-by-word in sync with the voice, ~0.25 s per word** (notchnoir "BE / THE / DUMBEST / PERSON / IN ONE ROOM.", liesyoutell2 "YOU / LAZY / PIECE OF SH*T").
- **A number moves from frame 0**: cryothum's counter runs $3,240 → $129,591 in 3 s (accelerating, coins float up); selfwisedaily's "DAYS WITHOUT INCOME" ticks 3 → 36.
- **Small word, big word**: function words tiny and stacked ("BE the", "in"), the key word huge and coloured ("DUMBEST"). Keeps one line readable at a glance.
- **Letters with physics on insults**: liesyoutell2's red "PIECE" letters drop in and bounce.
- **anti_cheat opens on a flash**: frame 0 is a bright grey wash that snaps to black (a "camera flash" attention grab), then one word per beat.
- **Header question persists**: selfwisedaily keeps the hook question pinned as a small top line while the graphic below keeps changing.

## 2. Pace inside the video
| Measure | Refs | TOP | BOTTOM |
|---|---|---|---|
| Caption changes per minute | 26 | **23** | 20 |
| Typical time between caption changes | 1.85 s | 1.75 s | 1.9 s |
| Longest still moment | 1.3 s | **0.85 s** | 1.2 s |
| Share of time fully still | 11% | **8%** | 11% |
| Typical animation move length | 0.9 s | 0.7 s | 0.95 s |

Takeaways: a new caption about every **1.8 s**; **never hold a still frame longer than ~1 s**; most animations last **0.5-1 s**.

## 3. Typography (measured on `../screenshots/`, % of frame height)
- Two size tiers:
  - **Subtitle tier** (explainers: selfwisedaily, kn.owledge, liesyoutell2): line height **3.5-5%** (≈ 40-55 px at 1080p), top edge at **5-10%** of height.
  - **Hero tier** (hype: anti_cheat, noaudiences, 1percentdaily12, notchnoir key word): line height **10-16%** (≈ 110-170 px at 1080p), top edge at **8-11%**.
- Tiny labels/over-lines: **~1.2-2%** (≈ 13-22 px), letter-spaced. Counters: **~7%**.
- Caption block width: median **~55-60%** of frame width; max ~85%. 1-2 lines typical, 3 max.
- Caption sits in the **top third in most clips**; bottom placement is used by 1percentdaily12 and richardknows22.
- Line-art stroke: **3-6 px at 1080p** (thin room sets) up to ~9 px for icons. Glow halo strong (noaudiences, veriternal, notchnoir fog) vs none (1percentdaily12, anti_cheat flat white).

## 4. Endings (observed, `images/ends-frame-by-frame.jpg`)
- **Last line is a 1-3 word command or verdict**: "SET IT TONIGHT.", "GET THE F*CK UP. NOW.", "FINISH IT.", "UP", "STOPS BEING A CEILING".
- **3 of 6 loop back to their opening visual**: liesyoutell2 ends on the same "WAKE UP!" alarm it opened with; selfwisedaily ends on the same "JOB: GONE" income graph; cryothum's counter returns (now $1,000,000). The end flows straight back into the start, which helps rewatches.
- The final word gets the biggest visual hit: **full-frame accent wash** (noaudiences gold), **radial speed-line burst** (anti_cheat "UP"), **light-ray halo** behind the figure (notchnoir).
- Then **fade to black over ~0.5-1 s** (figure dims first). No outro card, no logo. Only liesyoutell2 uses an explicit "FOLLOW." notification card.

## 5. Transitions (observed)
- Old caption **dims to ~30% grey** before the next appears (noaudiences), or is pushed off by the next word.
- **Horizontal blur/smear streak** to change scene (notchnoir); **shutter flash** (anti_cheat grey frame).
- **Elements carry across scenes** (spotlight figure stays put while the graphic beside it changes: cryothum, selfwisedaily). This is how they avoid hard cuts.

## 6. Audio (measured on the 23 references, `data/audio_out.json`)
- Voice in by **0.0-0.2 s** in all 23.
- Pauses: **~4-12 noticeable pauses a minute**, typical length **~0.3 s**, longest **~1.0-1.5 s** (the dramatic beat before the lesson).
- High-frequency hits (whooshes, ticks, risers, or hi-hats in the music): **50-93 per minute**, about one every 0.7-1.2 s, which roughly matches the caption and animation changes. Can't fully separate SFX from music here, so treat this as "something audible marks every visual beat". (measured, interpreted)
- Loudness as downloaded: phonk-bed videos -8 to -11 LUFS, calm explainers -17 to -21 LUFS.

## 7. Script micro-patterns (48 transcripts, top vs bottom)
| Measure | TOP (32) | BOTTOM (16) |
|---|---|---|
| Speaking pace (words / video seconds) | **3.0 words/s (~180 wpm)** | 3.0 |
| Words per sentence | **8.7** | 9.6 |
| Numbers per 100 words | **3.5** | 2.2 |
| "you/your" per 100 words | 3.3 | **4.8** |
| Uses "Most people…" | **41%** | 25% |
| Uses "Imagine…" | **22%** | 12% |
| Questions in script (median) | 1 | 0 |
| First sentence length | 8.5 words | 8.5 words |
Readings: winners use **more numbers, shorter sentences, a "most people" contrast and an "imagine" story**, and are **slightly less "you-you-you" preachy**. Pace is fast: about 180 words a minute. cryothum is the exception with long 16-word sentences delivered calmly.

## 8. Account-level stats (390 videos, views relative to each account's median, posts ≥2 days old)
- **Length**: 30-44 s (1.25x) and **70-79 s (1.29x, 40% of them 2x+)** beat 45-69 s (0.6-0.8x). For payouts we need >60 s, so aim **70-79 s** not 61-65 s.
- **Sound**: videos on a **named track** did 1.58x vs 0.90x for "original sound" overall, but per account it's mixed: better in 3 of 5 accounts that used both (notchnoir 1.53 vs 0.74, richardknows22 3.0 vs 0.17, noaudiences 1.07 vs 0.93), worse in 2 (nodecash 0.77 vs 1.0, anti_cheat 0.15 vs 1.26 on only 3 posts). Leans towards adding a real trending sound, but it isn't proven.
- **Description**: no consistent winner. Empty captions won on notchnoir/richardknows22 but those overlap with their named-sound era. A question in the description: 1.50x (n=24, weak).
- **Hashtags**: almost everyone uses exactly **5** (307/390). Top tags: #motivation #mindset #success #money #discipline #takeaction #selfimprovement.
- **Post hour / weekday**: no consistent pattern across accounts (some accounts better late UTC, others the opposite). Don't over-think timing; stay consistent.
- **Engagement norms** (median per view): likes 12.6%, saves 2.6%, shares 0.7%, comments 0.08%. Saves ≈ 4x shares: this niche is "save for later" content, so **make videos worth saving** (a rule, a number, a list).

---

## Do this (rules for Scriptwriter + Video Maker)
1. Frame 0: scene already drawn + a moving number or shape. Never a dark/empty first frame.
2. Caption types on word-by-word with the voice (~0.25 s/word); key word big + accent (emerald green), filler words small.
3. New caption every ~1.8 s; nothing on screen still for more than ~1 s; animations 0.5-1 s with ease-in-out.
4. Sizes at 1080p: explainer captions 40-55 px line height, top edge ~60-100 px from top; hype captions 110-170 px; labels 13-22 px letter-spaced; counters ~75 px.
5. Keep a persistent element (figure, header question, counter) across scenes instead of cutting.
6. Script: ~180 wpm, ~9-word sentences, ≥3 numbers per 100 words, "Most people…" + "Imagine…", one question, fewer "you"s.
7. One ~1 s silent beat right before the lesson; otherwise pauses ~0.3 s.
8. A quiet SFX on every visual beat (whoosh/tick/pop), roughly 1 per second.
9. End: 1-3 word command, biggest visual hit (accent wash or ray burst), then return to the opening visual so it loops, fade out over ~0.7 s. No outro card.
10. Length 70-79 s for paid explainers; 30-40 s for reach/hype. Always add a named TikTok sound; 5 hashtags.
