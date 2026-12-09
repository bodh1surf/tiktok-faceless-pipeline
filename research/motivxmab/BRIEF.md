# Build brief: motivxmab look in our 2D engine (Researcher, 2026-12-09)

One page. Study: `README.md` (same folder). Goal: one video that looks and sounds like @motivxmab's winners, with our own script. Saved as a TikTok **draft** for Bodhi (not scheduled). Keep it simple: one look, one voice, one sound.

## 1. Canvas + look
- 1920x1080, 60 fps render (upload 1080p60), 16:9.
- Background #000000 + 40-60 drifting bokeh dots (radius 6-30 px, grey #FFFFFF at 4-10% alpha, slow parallax), optional faint perspective floor grid (thin #FFFFFF 6% radial lines from a vanishing point at 45% height).
- **YOU**: pawn figure (circle head + rounded trapezoid body), filled cyan gradient #A0F4FF centre -> #58E8F8 edge, outer glow #58E8F8 (blur 40 px, 60%). Height **30-35% of frame** (~340 px). Always centre or centre-left.
- **Others**: same pawn, matte white #F2F2EC with a soft top-light shade to #BDBDBD; crowd/dim ones #8A8A8A at 70%. Rows of 3-12.
- **Objects**: thin 3 px line-art in #F2F2EC or blue #58B8F8 with glow; filled objects #2896EC.
- **Floor line**: 2 px #F2F2EC at y = 76%.
- **Caption**: top centre, y = 10% (108 px), Montserrat Bold (fallback Inter Bold), 36 px, ALL CAPS, letter-spacing 5%, #F8F8F8; one keyword #4FA8F8 + 8 px glow. 2-5 words, word-synced to words.json, never blank while voice plays. On-screen swears censored (F*CK).
- **Label pill**: under subject at y = 86%, 2 px white outline, radius = height/2, 18 px caps, letter-spacing 8%.
- **Emphasis ring**: on key words, 2 concentric #58B8F8 rings with tick marks expand from YOU over 0.6 s and fade.
- **Motion**: camera always moving (slow 2-4% push-in per scene + slight drift); new elements pop with back-ease scale 0.8->1.0 in 0.25 s; scenes change every 1-2 s by sliding the camera sideways (no hard cuts); nothing still >0.8 s.
- Frame 0: caption already visible, scene fading in; first pop at 0.2 s.
- Drop for this look (old rules that conflict): giant outline words, emerald/gold accents, 150-200 px captions, grids/ghost words. His tiny captions work because the figure is huge.

## 2. Voice + sound
- Voice: **one male voice** like his (Bodhi to confirm; if not, Ava). Use en-US-AndrewMultilingualNeural, rate **+14%** (target 205-220 wpm), pitch 0, gaps 0.15-0.3 s only, confident and conversational.
- Sound (added in Studio, voice-only export): **VYZEEE (Slowed) - Artificial Intelligence Memory Disc & HENRYSTORY** at **25%** (his level). Backup: VYZEE - SOPHIE at 20%. Both on our researched list. Instrumental.
- Swearing: his #1 swears 3 times. Script below is clean with ONE optional swap (marked) if Bodhi says yes.

## 3. Post
- Caption: "The kid who asked why in every lesson might end up the richest. #succes #mindset #selfimprovement #entrepreneur #fyp"
- Cover: a frame from 0:01 (classroom + glowing YOU + top caption), like his grid. AI label on. Draft only.

## 4. Script: "The kid who asked why" (~44 s, 158 words, new and original)
| # | Line (voice) | Caption keyword (blue) | Visual (one per line) |
|---|---|---|---|
| 1 | The kid who asked "why" in every lesson is probably going to be the richest one in your class. | WHY / RICHEST | 3 rows of grey seated kids; cyan YOU in the middle raises a hand, ring pulse, pill "WHY?" |
| 2 | Teacher hated it. "Because I said so." | SAID SO | white teacher figure with megaphone, sound arcs hit YOU |
| 3 | Everyone rolled their eyes. | EYES | the grey kids turn their heads to YOU |
| 4 | So he stopped asking out loud. But he never stopped asking. | NEVER | YOU's speech bubble shrinks into a thought bubble with "?" that keeps glowing |
| 5 | Ten years later, the class is doing exactly what they were told. | TEN YEARS | pill "+10 YEARS"; grey row of figures on a conveyor through 3 gates: JOB, WAIT FOR RAISE, PAY FULL PRICE |
| 6 | And he's asking: why does my boss make more from my work than I do? | BOSS | big white boss figure with tall blue bar vs YOU's short bar, "?" ring |
| 7 | Was he smarter? No. Was he luckier? Not even close. | NO | two pills SMARTER / LUCKIER, each crossed with a blue X |
| 8 | He just never learned what school trains into you. | SCHOOL | school building line-art, a door closes |
| 9 | In school, the right answer gets you a gold star. So you stop asking and start copying. | COPYING | star sticker on a test paper; grey kids copy one paper (arrows) |
| 10 | But money doesn't pay you for copying. It pays you for the questions nobody bothered to ask. | QUESTIONS | coin stack flies past the copiers to YOU |
| 11 | Why am I selling my time by the hour? Why does this cost so much? Who's really getting paid? | TIME / PAID | 3 "?" cards pop in sequence: hourglass, price tag, $ |
| 12 | Every question is a door. Most people walk straight past it. | DOOR | row of blue doors; grey figures walk past; YOU stops and opens one, light spills |
| 13 | So if you were the annoying kid who asked why... don't stop now. (optional swap: "don't you f*cking stop now.") | DON'T STOP | close-up YOU, emphasis ring |
| 14 | School paid you for the right answer. Life pays you for the right question. | QUESTION | split: grey "ANSWER" kid with star (left) vs glowing YOU with open door (right); hold 1 s then loop back to the classroom |

Done = Quality Reviewer APPROVED (feed-size check: YOU readable on a phone at 1/3 screen height), then Studio draft.
