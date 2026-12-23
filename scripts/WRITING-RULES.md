# Scriptwriting rules (keep updated)

Every script in `scripts/` follows these. Memory mirror: project memory `scriptwriting`.

## 1. discplined.mind formula (owner rule, 2026-12-06)
Source: `research/accounts/discplined.mind/README.md` (1-month-old account, 32.5K followers from 3 virals: 1.5M, 881K, 485K; ~20% like rate, 5-7% saves).
1. **Open on "you" + a verdict about the viewer's life.** e.g. "You're probably going to be average." / "You were born into someone else's failures." Never open on a third person (their flop did).
2. **Fake acceptance.** Agree with the verdict for a beat ("And that's fine. Get a decent job, enjoy your weekends...").
3. **One punch flip** at ~10-25 s ("Then why are you living like you don't?"). Mild profanity at most once, as the punch; also write a clean version.
4. **One concrete mechanism** (law of averages, generational disadvantage, consistency).
5. **End on one quotable line** worth saving and sending ("Imagine being the reason your children never have to hear a video like this.").
6. **35-55 s.** Their 60 s+ videos underperform. Note: Creator Rewards only pays on >60 s, so this format is for reach/followers; keep calm money explainers at 61-79 s for payouts.
7. **A diagram for every line.** Each line has a `visual` note: a metaphor diagram (bell curve with YOU at the tail, attempts grid of X's with one tick, Mon-Sun cards, mountain "BORN HERE", hourglass, timeline + padlock, cards lighting up). Grey figures = others / old you, glowing white = YOU.
8. Short spoken lines (~2-3 s each), second person, contractions, rhythmic. Pure identity and emotion; numbers optional.
9. Punch line goes full-screen text with nothing else on screen; one giant outline keyword behind each scene.

## 2. Full-automation production (owner rule, 2026-12-13)
- **Timeless only:** no dates, years, holidays or seasons (bank videos may post months later).
- **Build to `reviews/STANDARDS.md`** so it passes first time: every line has its own picture (`picture` field), numbers in voice = numbers on screen, ending loops back to the opening picture, no reference-video pictures/list words.
- **Motiv look format** (`pipeline/v2/mNN/script.json`): Andrew +14%, `gap` 0.15, `caps` = the SAME words as `text`, `|` breaks into 2-5 word chunks, max 1 `*blue*` keyword per chunk (≤2 per line), one `punch` line. Length 35-55 s (~120-165 words).
- Write straight into `pipeline/v2/<id>/script.json` and add a row to `production/voice-queue.md`. Aim 3+ scripts a day, more each day.
- Sounds: only from the researched list (memory `sounds`), instrumental, state sound + backup.

## 2b. Analytics rules (2026-12-13, `analytics/RULES-FROM-DATA.md`): posts stall at ~230 views, viewers leave at 0:01
- **First spoken line finishes by ~1.5 s** (≤5 words at Andrew +14%) and works as on-screen text at frame 0.
- **At least 1 in 3 scripts is a money explainer** (best watch time, only saves).
- **No new people-story scripts for now** (weakest likes).
- **TikTok caption starts with the plain search phrase** people would type (e.g. "How to be more disciplined: ...").

## 2c. Reviewer gate 0: first 2 s scored alone, need 8.5 (`reviews/STANDARDS.md`, 2026-12-13)
- Hook = a direct "you" line or a bold claim with a curiosity gap, **≤8 words**. Read `analytics/RULES-FROM-DATA.md` before every script.
- First `caps` chunk (up to the first `|`) is **2-5 words**, fully spoken by 1.5 s.
- Line 1 `picture` puts a **tension object at frame 0 next to YOU** (number, crossed-out thing, rival, ✕ or ? ring). No empty stage, title card or slow zoom. Note a pop by 0.5 s and a second change by 1.5 s.

## 3. Standing rules
- Format: `scripts/hook-tests/best01` / `scripts/overnight` JSON (title, facts, voice, rate, pitch, total, lines with scene/text/cap/gap, + cover, caption, pin, sound, volume). Add `visual` per line.
- Voice: ~75% Ava, ~25% Emma; rate -4%..+8%, pitch ±2Hz. Numbers spelled out in spoken text; avoid "live" (verb), "read" (past), "lead".
- Facts: exact source figure in `facts`, lines worded to match it. Researcher fact-checks before posting (`research/fact-checks/`).
- Search keyword in the first spoken line, on screen, and in the description. 5 hashtags.
- Avoid (Dec 2026 trend sweep): "same salary, two choices" split-screens, 2027 lock-in hype, "would you take the deal", constant profanity.

## 4. Lengths measured after voicing (2026-12-19)
Andrew +4%/+14% runs ~2.9 words/s. 171-word money scripts came out 58-60 s (too short): **money explainers 192-205 words (175-180 came out at 56-58 s), growth 125-140 words** from now on.

## 23 Dec analytics update
- Views no longer capped (label-OFF ~718 vs 234); bottleneck is followers. End every script on the quotable line PLUS a reason to follow (series framing fine, no follow-for-follow).
- 1 in 4 scripts: people-story hook like o08 (second person + a number about someone close, e.g. "you might only have ~200 days left with your parents"); held viewers longest.
