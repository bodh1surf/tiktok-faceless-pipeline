# Style guide: what a winning video is made of (Researcher, 2026-12-05)

> **2026-12-06 (owner):** green #2BD97C is no longer the fixed channel theme. We now A/B colour schemes (black/white, white/grey, black/red, white/red, ...). Pick per video with `"theme"` in script.json. No more Blender/3D for now (2D won clearly).

The one-page spec for Scriptwriter and Video Maker. Built from the 23 reference clips
(`reference-breakdown.md`, `visual-study/`), the 8-account competitor study (`competitor-report.md`)
and web research (`trends-2026-12.md`). Where a point is my judgement rather than measured, it says so.

**Tiny details (timings, sizes in px, endings, script stats): `deep-dive/README.md`.**

Example stills: `screenshots/` (numbers below like [01] point to them).

![Overview of key looks](screenshots/00-overview.jpg)

## 1. Format

> **2026-12-06 (owner):** green #2BD97C is no longer the fixed channel theme. We now A/B colour schemes (black/white, white/grey, black/red, white/red, ...). Pick per video with `"theme"` in script.json. No more Blender/3D for now (2D won clearly).
- **Owner standard 2026-12-05: render 4K (3840x2160) at 60 fps** (engine default; `"scale": 1, "fps": 30` in script.json for quick tests). 16:9. 22 of 23 references are 16:9. Vertical only for a full 3D "Richard"-type series built for 9:16.
- **Length:** explainers 70-79 s performed best (`deep-dive/` §8); 62-80 s (must be >60 s for Creator Rewards); hype 20-35 s (reach, not pay). Most references are 63-75 s.
- **Never letterbox** a 16:9 video inside a 9:16 frame.

## 2. Colour
![Palette](screenshots/00-palette.png)

- **Background:** near-black, not pure #000. Use #0A0A0A to #111111 with a soft radial vignette (centre ~#161616). Pure flat black looks cheap next to cryothum/kn.owledge.
- **Main colour:** off-white #F2F2F2 for lines, figures and text. Secondary grey #8A8A8A for "the crowd", past states and de-emphasised words.
- **Our channel theme:** black+white, black+gold and black+red are taken by competitors. **Owner chose emerald green (2026-12-05): accent #2BD97C, background #070A08 edge → #121A15 centre.** Red #E5322D only for losses. Gold and red-as-theme are retired for us (`theme-options/`).
- **One accent per series, max.** 16 of 23 references use no colour at all. Pick by series:
  - Gold #F5B82E (glow #FFCF5A): money, success, "you". (noaudiences, notchnoir, richardknows22)
  - Red #E5322D: loss, tax, guilt, insults. (liesyoutell2)
  - Use red and gold together only for win-vs-loss (richardknows22: gold = money in, red = taxes).
- **Payoff flash:** one frame-wash in the accent colour (or cream) on the key line, max 1-2 per video.

## 3. Visual system (pick one per series, keep it)
| System | Look | Best for | Who |
|---|---|---|---|
| A. Spotlight explainer | Solid glowing figure in a soft spotlight cone, dashed floor line, glowing icons, counters, pill labels | Calm money explainers (our main format) | cryothum, kn.owledge, selfwisedaily [01-04] |
| B. Line-art room | Thin white outline set (bed, window, shelf), stick figure acts out the story | Habits, discipline, mornings | liesyoutell2, 1percentdaily12 [05, 06, 15] |
| C. 3D grid world | Perspective grid floor, solid white figures, crowds, buildings, camera always moving | Hype / insult / deadline | _.anti_cheat._ [07] |
| D. Glow + big stats | Cream figure, glowing gold doors/objects, giant numbers | Deadline / time-wasted hype | noaudiences [08, 09] |
| E. Noir kinetic type | Foggy grey silhouettes, film grain, vignette, big type is the visual | Psychology / "rooms" lessons | notchnoir [10] |
Recommendation: **A for explainers, C or D for hype.** They are the highest-view systems in the competitor data and our pipeline already draws figures, glow and counters.

Shared rules for all systems:
- **One "you" figure** brighter than everything else (glow + spotlight). Others are grey.
- **Flat, simple icons with a 2-3 px glow:** clock, phone, $ coin, door, calendar, staircase, scale, battery, brain, graph.
- **UI elements as storytelling:** pill tags ("THE REALITY", "JOB: GONE"), progress bars ("SAFETY 0%"), counters ("$145,925"), notification cards, phone alarm screens. These appear in 12 of 23 clips and are cheap to draw.
- **Small letter-spaced over-lines** (8-10 px tracking, ~1.5% of frame height) above headlines add the "premium" look (cryothum, kn.owledge, selfwisedaily).
- Subtle extras: drifting dust particles, faint film grain (notchnoir), floor reflections (richardknows22).

## 4. Animation and pacing
- **Something moves at all times.** References change in ~65% of 0.2 s steps (median). No static frame longer than ~1.5 s.
- **Morph, don't cut.** 15 of 23 have zero hard cuts: camera push-in / pan, objects slide in, scenes transform. Easing: ease-in-out (cubic), 0.3-0.6 s per move.
- **New visual idea every 2-4 s** in explainers; **every word/beat (~0.4 s)** in hype (anti_cheat and liesyoutell2 flash ~25 new frames a minute).
- **Counters roll** (0 → $756,052) over 1-2 s; graphs draw themselves; stick figures walk, fall, climb stairs.
- **Payoff moment [13, 11]:** light-ray burst or spotlight snap + slight zoom (1.0 → 1.08) on the lesson line.
- **Frame 0 is never empty:** hook text and a moving element on screen from the first frame.
- **End:** a clear last line + CTA (animated follow card like liesyoutell2's notification [12], or "comment X"). Loop-friendly endings help rewatches.

## 5. Captions / typography
All fonts below are free (Google Fonts).
- **Explainer (system A):** sentence-case or caps phrase, top-centre, 3-7 words, **Montserrat ExtraBold** or **Poppins SemiBold**, ~5% of frame height, key word in **bold or accent**; the rest lighter weight or grey. Tiny over-line above. Phrase changes on clause breaks.
- **Hype (systems C/D):** **Anton** or **Bebas Neue** condensed caps, 1-3 words at a time (anti_cheat = one word), 9-12% of frame height, top-centre, key word gold/red, soft glow.
- **Noir kinetic (E):** mixed small + big condensed caps stacked, brush underline swoosh, plus a small lowercase Poppins subtitle low-centre.
- **Safe zones (16:9 shown inside the vertical feed):** keep text inside the middle 90% width; nothing important in the bottom 15% or under the right-edge watermark (TikTok logo + handle sits bottom-right on every reference).
- **Sync:** words appear as spoken (word-level timings from TTS), stay 1-3 s, reading speed ≤ 3-4 words/s.
- **Contrast:** white on near-black needs no outline; add a 2 px dark stroke only when text sits over a lit spotlight or flash.
- Keep **one caption style per series** (stickman guides and competitor data agree: one character, one caption style, one accent).

## 6. Voice (owner's choices are final: ~75% Ava, ~25% Emma, see `docs/voices.md`)
- **Speed:** measured ~180 wpm (3.0 words/s) across 48 competitor videos, top and bottom alike. Calm explainers sound slower because of longer sentences and pauses, not slower words. See `deep-dive/`.
- **Voice starts at 0.0 s** with the hook. No intro, no "hey guys".
- **Pauses carry drama:** 0.6-0.9 s silence before the reveal/lesson; shorter gaps elsewhere.
- Write in second person ("you"), contractions, short sentences. My reading of the transcripts: the voice should sound like someone telling a friend a secret, not reading a script.

## 7. Sound (added by hand in TikTok, never baked in)
- **Hype:** slowed phonk. From the Shazam'd references and winners: Vyzee (SOPHIE / slowed), S0N6F0RMYD34TH (Fatal Slowed), two faced (purc), HOPUR. Volume ~15-25%.
- **Explainers:** quiet emotional bed under a clear voice: Tuesday (Burak Yeter), Golden Eyes (MBK Killa Tre), Inspiring Violins (D'MICHEL LEB), particles (super slowed) (velours). Volume ~8-12%.
- **Seasonal (Dec 2026):** "Go, Go, Go" urgency audio and "A Random Day In..." year-recap trend fit "X weeks till 2027" deadline hype. Check the TikTok sound picker the day of posting; trending sounds change weekly.
- Our own render can still carry **SFX** (whoosh on moves, tick on counters, soft impact on payoff) at low level. These are ours, not copyrighted, and every reference uses them. (Judgement: keep them quiet so the added TikTok sound isn't muddied.)

## 8. Script shape (from competitor data)
Hook with a number/name/deadline (0-3 s) → "Most people think…" → "Imagine someone who…" story with on-screen numbers → reversal → one-line lesson → command/CTA. Retention line about one third in ("the last one is the one that fixes it").

## 9. Rules that protect monetisation (web research, see `trends-2026-12.md`)
- Creator Rewards: 10k followers, 100k views/30 days, **videos over 1 minute**, original content.
- AI tools are allowed; **unoriginal** is not: no reposting, no one-template mass production, no plain slideshows. Vary scenes per video, keep real editing and a crafted voice.
- AI label: required for **realistic** AI content; clearly stylised animation like ours generally doesn't need it. Two references carry the label and still performed, so if in doubt, label.

## 10. Top 10 upgrades for our pipeline (priority order)
1. Near-black vignette background + film grain instead of flat black.
2. Spotlight cone + glow on the "you" figure, grey crowd figures (system A).
3. Pill tags, over-lines, progress bars, rolling counters as standard kit pieces.
4. Continuous camera drift (slow push-in) on every scene; morph between scenes, no cuts.
5. Free fonts: Montserrat ExtraBold (explainers), Anton (hype); one accent colour per series.
6. Word-synced captions with one highlighted key word.
7. Payoff moment: light-ray burst + accent flash + zoom.
8. Quiet SFX layer (whoosh / tick / impact).
9. Animated follow/CTA end card.
10. A recurring character for one series (our own "Max"), as richardknows22 does with "Richard" [14].
