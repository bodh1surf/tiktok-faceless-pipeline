# Competitor report: faceless motivation / money TikTok accounts

Pulled 4 Dec 2026. Sources:
- `competitors.csv`: 390 videos from the 8 profiles (every video yt-dlp could list), with views, likes, comments, shares, saves, length, sound and description.
- `videos/<handle>/`: the 4 most-viewed and 2 least-viewed recent videos per account (48 videos, each with its `.info.json` and a `frames_*` folder).
- `sheets/`: one contact sheet per video (frames at 0, 0.5, 1, 2 and 3 s, then every 4 s).
- `transcripts.md`: the voiceover of all 48, transcribed automatically (expect small errors).

"Recent" means 2–35 days old. I left out videos under 2 days old because their view counts haven't settled; veriternal is the exception (it only has 6 videos). Follower counts were read from each public profile on 4 Dec. Anything marked **(guess)** is my inference; everything else comes from the data, the frames or the transcripts.

---

## Summary table

| Account | Followers | Likes | Videos listed | Posts/day | Median views | Mean views | Share ≥100k | Typical length | Format |
|---|---|---|---|---|---|---|---|---|---|
| cryothum | 116.7K | 4.3M | 43 | 1.0 | 322,000 | 539,000 | 66% | 61–82 s | 16:9 |
| richardknows22 | 108.4K | 1.2M | 25 | 0.5 | 50,100 | 200,000 | 44% | 61–96 s | 9:16 |
| _.anti_cheat._ | 71.9K | 1.8M | 76 | 2.4 | 49,500 | 142,000 | 37% | 24–81 s | 16:9 (was 9:16) |
| noaudiences | 16.8K | 743K | 30 | 1.4 | 8,100 | 118,000 | 21% | 17–69 s | 16:9 |
| nodecash | 16.5K | 387K | 37 | 1.1 | 5,300 | 54,000 | 17% | 39–93 s | 16:9 (mixed) |
| veriternal | 7.6K | 221K | 6 | ~1 | 212,000 | 188,000 | 75% (of 4) | 63–84 s | 16:9 |
| notchnoir | 6.5K | 296K | 80 | 1.3 | 6,700 | 20,700 | 5% | 60–78 s | 16:9 |
| lucerum | 1.4K | 189K | 93 | 2.9 | 670 | 20,500 | 8% | 20–72 s | 16:9 |

**Note on the handle:** the account is `_.anti_cheat._` (dots, not a comma). Its display name is "ANTI-CHEAT".

**Measured on all 48 downloaded videos:**
- **Format:** 39 of 48 are 16:9 landscape (1920×1080). Every richardknows22 video is 9:16. The other vertical videos are flops: anti_cheat's two worst, noaudiences' worst, and nodecash's worst.
- **Voiceover:** in 46 of 48 the voice starts within 0.0–0.3 s. All 48 have a voiceover.
- **Pacing:** speech runs at about 2.4–3.2 words per second. That's roughly 90 words for a 30 s video and 190–250 words for 65–80 s.
- **Cuts:** almost none. Most videos have 0 hard cuts. The scene changes through continuous animation (objects morph, the camera pans or zooms, elements fade). Only anti_cheat's top video cuts often (4.9 per 10 s, a new scene on nearly every word).

---

## 1. _.anti_cheat._ (top priority)

**Profile:** 71.9K followers, 1.8M likes. The bio says "⬇️Want to make videos like me" and links to beacons.ai/anticheat. **(guess)** It sells a template or course.

**Posting:** 76 videos from 1 Nov to 2 Dec, about 2.4 a day and up to 5 on some days. Hashtags are always `#motivation #successful #larp #larping #takeaction`, sometimes with `#obsession #discipline #ego`.

**What changed, and the clearest result in this whole dataset:**
- **1–4 Nov:** 9:16 vertical videos with soft white glowing line art and a calm finance/mindset voice. Examples: "Stop saving money", "Debt is a leash", "1,400 weeks", "48 Laws of Power". All 12 got **1.2k–3.9k views**.
- **8 Nov onwards:** switched to 16:9 landscape, short (24–38 s), with an aggressive, profane "drill sergeant" voice. Views jumped straight to **150k–690k**.
- **13 Nov onwards:** videos went back to 60–80 s and results became mixed (5k–980k).
- **Median by length:** <35 s → **182,500** (17 videos); 35–59 s → 2,300; 60–75 s → 31,200. This is partly a timing effect: the short videos were the ones posted right after the format switch.

**Top 4:**
| Views | Length | Hook (first line, on screen and spoken at 0.0 s) | Notes |
|---|---|---|---|
| 980,500 | 61 s | "EVERYBODY'S ON GTA 6. PERFECT TIME TO STEAL THAT PIRATE TOKEN." | Tied to a trending game (GTA 6 launch) plus Fortnite. Ends on a gold coin and "GO GET THAT TOKEN". 45.8k shares, far above any other video. **(guess)** a Fortnite "Pirate Token" promo or trend. |
| 695,100 | 62 s | "IMAGINE BEING A FAT B*TCH." | Repeats "Imagine…" (insults), then flips: "Now imagine this… waking up at 5am". |
| 685,500 | 30 s | "YOU'RE A WORTHLESS PIECE OF SH*T." | 30 s of screamed insults, then "You can change every bit of that. Starting right f***ing now." |
| 611,900 | 31 s | "GET OFF YOUR F*CKING ASS." | "Nobody is coming to save you… Pain is coming either way… Pick one." |

**Bottom 2** (both 9:16, from the account's first week): "Stop saving money." (1,329) and "Your comfort is hurting you." (1,206). Calm voice, finance or self-help lesson, no profanity.

**Look:**
- **Background:** pure black, often with a faint perspective grid floor and starfield.
- **Figures:** two styles. (a) Flat grey crowd silhouettes with one **yellow/gold "you" figure**, cartoon city skylines and props (gym door, fridge, clock). (b) A white glowing pill figure labelled "YOU" under a spotlight, with tag boxes around it ("QUITTER", "BROKE", "LAZY", "COWARD", "NO PLAN").
- **Captions:** the hook sentence appears in full in a big bold condensed all-caps font (Anton/Bebas style), white, at the top, and stays for ~3 s. After that the caption is **one word at a time, top-centre, in large caps**, with key words in yellow ("WINNERS", "TOKEN").
- **Motion:** the camera pushes in on the figure, light rays burst on the payoff ("START", "GETTING"), and a padlock appears for "LOCKED IN". The top video has a new scene on almost every word (4.9 cuts per 10 s).
- **Structure:** insult or shock line → list of painful specifics → flip ("Now imagine…", "You can change…") → command ("Lock in", "Get up", "Pick one").
- **CTA:** in the description ("Tag the one who needs to hear it", "Send this to your homie"). The voice also ends on a command.

**Sounds (Shazam):** S0N6F0RMYD34TH (Ultra Slowed) by STAKILLAZ & DISGRACEMODE (top 1); S0N6F0RMYD34TH (Fatal Slowed) (top 2); HOPUR by cankick & NEVERLOSE (top 3); VYZEE (SOPHIE slowed) by Murat (top 4). **All four are already on our list.** The reused sounds the metadata calls "som original – 爱 N X", "audio originale – YOUNG TEKI" and "son original – Pezeul" are those same tracks re-uploaded. The bottom two had no music Shazam could match. Other tracks in the metadata: INSONAMIA (Slowed + Reverb) by Luke Muzzic and LarpMaxxing by anatary (both under 10k views).

---

## 2. richardknows22 (priority)

**Profile:** 108.4K followers, 1.2M likes, no bio. 25 videos, about 0.5 a day (every 1–2 days).

**The pivot:**
- **Up to 11 Oct:** "Man … then faced a lawsuit in court!" story videos, 4.6k–17k views.
- **From 4 Nov:** a new series, "Why do billionaires…?" tax tricks with a recurring character called **Richard**. It hit 1.4M on its second video.

**Top 4:**
| Views | Hook (verbatim) |
|---|---|
| 1,400,000 | "Why do billionaires never leave their money straight to their kids?" (irrevocable trust) |
| 951,000 | "Why do billionaires like Mark Zuckerberg and Steve Jobs take a salary of just one dollar a year? It's not because they're humble." |
| 451,700 | "Why do billionaires buy sports teams? It's not because they love the game. It's a tax trick. Richard shows you how it works." |
| 409,500 | "Why do so many billionaires suddenly move to Florida? It's not the weather. It's a tax trick. Richard shows you how it works." |

**Bottom 2:**
- **"Why do billionaires buy NFL teams?" (6,489):** almost a word-for-word remake of the basketball video, posted 2 weeks later. **(guess)** Viewers had already seen it.
- **"Why are America's millionaires moving to Puerto Rico?" (26,100):** frame 0 is nearly empty (just a plane in the corner), so it has the weakest first frame of the six.

**Look:**
- **Format:** 9:16 vertical, the only vertical account that does well.
- **Style:** **3D neon line art in gold and white** on black with a reflective floor. White glowing pawn figures; Richard wears a yellow tie. Objects are wireframe: skyscrapers, jets, basketball courts, safes, trust "boxes", IRS doors.
- **Numbers:** rolling counters ("NET WORTH $952,567,157 → $1,000,000,000"), red ✗ stamps, red for tax and loss, green for bank accounts.
- **Captions:** **one word at a time**, mid-lower screen, medium white sans with a soft shadow. Key words turn **gold** ("billionaires", "everything") or **red** ("mistake", "nothing").
- **Motion:** constant slow 3D camera moves (dolly, orbit, fly-through), coins flying in arcs, cards sliding in. No hard cuts.
- **Structure:** "Why do billionaires X?" → "It's not because [obvious reason]." → "It's a tax trick. Richard shows you how it works." → step-by-step numbers → payoff figure → CTA.
- **Ending:** a gold pill button reading "MORE TRICKS OF THE RICH – FOLLOW RICHARD" with an animated mouse cursor clicking "✓ FOLLOWING". The Puerto Rico video ends by asking for comments instead ("YES / NO?").
- **Descriptions:** `#rich #richlife #<topic>` and nothing else.

**Sounds:** the metadata gives "nhạc nền – Plennus" (Plennus' background music) on 16 videos and "Inspiring Violins" by D'MICHEL LEB / soul frequency on the 1.4M top video. Shazam found no match on any of the 6, so the music sits quietly under the voice.

---

## 3. noaudiences (priority)

**Profile:** 16.8K followers, 743K likes. Bio: "who are you when nobody is watching?" and a link to noaudiences.netlify.app. 30 videos since 11 Nov, posted daily at about 20:00–21:00 UTC.

**Top 4:**
| Views | Length | Hook (spoken at 0.0 s and on screen) |
|---|---|---|
| 1,100,000 | 30 s | "Six weeks till 2027. Get the f*ck up." |
| 708,600 | 30 s | "You've been scrolling for two hours. Don't lie." |
| 646,900 | 69 s | "One month left. Get the f*ck up. Everyone else already gave up on this year." |
| 291,100 | 17 s | "Get up. Right now. Not tomorrow. Not Monday." |

The descriptions of the top two are just "get up…".

**Bottom 2:**
- **"Send this to the friend who says tomorrow." (1,791):** a **9:16 frame with a letterboxed 16:9 picture** in the middle.
- **"One year from now, you'll wish you started today." (1,157):** small text revealed one word at a time, so frame 0 shows only "One" on an empty screen.

**Look:**
- **Background:** near-black with a warm brown/gold vignette and faint dust particles.
- **Figures:** simple cream/white glowing figures that turn gold for "you". Recurring scene: a figure lying in **bed holding a phone**.
- **Data on screen:** big counters showing the stakes ("42 DAYS LEFT", "2H SCREEN TIME", "700 GONE", "0 DONE TODAY", a December calendar filling in).
- **Captions:** **whole phrases at once** in a heavy condensed caps font (Anton style), white with **gold highlight words** ("TILL **2027**.", "GET THE **F*CK** UP."), top-centre and large. The 291k video used a smaller rounded sans revealed word by word, so that style can also work.
- **Structure:** deadline or guilt hook → specific maths ("2 hours a day is 14 a week, 60 a month, 700 a year") → "This video isn't motivation, it's a mirror" / "Here's what nobody tells you" → "Get up. Now."
- **Ending:** a figure walking off toward a gold door, or arms raised, with "NOW." / "GET UP."
- **Descriptions:** 1–4 lowercase words ending in ".." ("get up..", "start now..", "39 days…") plus `#motivation #larp #larping #takeaction #noaudiences`.

**Sounds (metadata):** "oryginalny dźwięk – oskr." (7 videos, including both 1.1M and 708k), "original sound – тек найн" (647k and others), "original sound – will kim" (291k, 177k, 156k), "som original – 爱 N X" (= S0N6F0RMYD34TH Fatal Slowed, per anti_cheat), "audio originale – YOUNG TEKI" (= HOPUR), plus one-offs: "i was born to be alone" by forworn, "Destroy it All / YUJI! (Slowed)" by Ryutqc / NORWXXD REAPER, "Chasing Cities" by Tyron, "LarpMaxxing" by anatary. **Shazam:** the "oskr." sound on the 1.1M and 709k videos is **Vyzee by SOPHIE**. The "тек найн" sound on the 647k video is **Dunkin by Hoper Lopez** (new to us). The 17 s / 291k video had no match. Flop "One year from now" = CURRENT 电流电音慢摇 by BOBOM MUSIC.

---

## 4. cryothum (priority; the best-performing account)

**Profile:** 116.7K followers, 4.3M likes. Bio: "Make Animations Like Me in 10 Minutes ⤵️", linking to humandisc.store/shop/animations. **veriternal links to the same store.** **(guess)** Same owner, or both use the same animation product.

**Posting:** exactly 1 video a day at about 14:00–21:00 UTC. All 43 videos are 49–82 s and use their own "original sound". Median views 322k; 66% of videos beat 100k.

**Top 4:**
| Views | Hook (spoken at 0.0 s) |
|---|---|
| 4,200,000 | "The student who fails the most will end up making the most money." |
| 2,300,000 | "The smartest person you know is probably broke, and the reason why explains almost everything about money." |
| 1,600,000 | "The first $10,000 is way harder than the next $100,000." |
| 1,300,000 | "Surround yourself with two millionaires, and you will become the third." |

**Bottom 2:** "The more you try to make money, the harder it becomes to get rich." (28,500) and "Being smart can actually make you broke." (22,900). They look the same and use the same structure. Differences I can see:
- "Being smart makes you broke" repeats the 2.3M topic from 3 days earlier.
- **(guess)** The flop hooks are abstract claims, while the winners name a concrete person or number ("the student", "the smartest person you know", "$10,000", "two millionaires").

**Look (very consistent):**
- **Format:** 16:9, dark charcoal background with soft spotlights and dotted floor lines.
- **Figures:** one small white glowing pawn figure (sometimes with a graduation cap).
- **Graphics:** infographic-style animation of rolling dollar counters ($0 → $73,613 → $756,052), staircases of "F" grades, graphs bending upward, phone/app UI cards, mazes, scoreboards, gears ("BUILD THE MACHINE").
- **Captions:** **almost none.** Only small UI labels inside the graphics ("FAILS THE MOST", "SMARTEST", "YOUR NET WORTH"), then 1–3 words of bold text at the very end ("START IMPERFECT.", "BUILD THE MACHINE"). The visuals carry it, and the hook works through a moving number in frame 0.
- **Voice:** calm, measured explainer (not a hype voice), about 2.9 words per second, ~190–210 words.
- **Structure (every video):** counter-intuitive claim → "Most people believe/assume…" → "But…" → "Imagine someone who…" (a short story) → reversal → one-line lesson.
- **Cuts:** zero. Everything is continuous motion.

**Sound:** "original sound – cryothum" on all 43. Shazam found no music match in the clips it checked. **(guess)** Their own voiceover over a quiet music bed.

---

## 5. notchnoir

**Profile:** 6.5K followers, 296K likes. Bio: "Step by step, one notch at a time. Mindset – Psychology – Success". 80 videos since 29 Sep, ~1.3 a day.

**Trend:** September–early October videos with their own sound got ~500–5k views. From mid-October they switched to the sound **"Goldeneye 007 – Slowed" by prodXXKTJSX** (27 videos) and a new grey silhouette style, and a few videos broke 100k. All 4 top videos are about **the people around you**:

| Views | Hook |
|---|---|
| 242,000 | "You only need three people in your corner." |
| 201,300 | "Be the dumbest person in one room, the smartest in another, and a stranger in the third." |
| 182,000 | "You need three friends. One ahead of you, one beside you, and one behind you." |
| 169,200 | "You're the average of your five closest friends. Do the math." |

**Bottom 2:**
- **"Birds of a feather flock together…" (915):** the **whole paragraph is on screen and static from frame 0**, with no build-up animation.
- **"You can't talk your friends into changing." (820):** same template but with a **blue/orange colour grade** instead of the usual grey. **(guess)** The different look or the "you can't" framing hurt it.

**Look:**
- **Background:** grey-black with **film grain and fog**, and crowds of black silhouettes under a spotlight.
- **Graphics:** recurring icons: eyes, a scale, an hourglass, a road with a centre line, a city skyline, rising graphs.
- **Captions:** **kinetic typography.** Mixed sizes (tiny "THE / OF / IN" next to huge "DUMBEST", "CORNER"), 1–2 words gold or light blue, a white brush-stroke underline, words typing on. The rest of the narration appears as a **small lowercase subtitle at the bottom**.
- **Structure:** a "number list" hook ("three people", "three rooms", "five friends") → each item explained → a twist on the last item. **(guess)** The numbered list keeps people watching for the last item.
- **Descriptions:** usually hashtags only (`#mindsetshift #mentality #win #discipline #motivation`).

**Sounds:** Goldeneye 007 – Slowed (prodXXKTJSX) ×27. Shazam says this is **"Golden Eyes" by MBK Killa Tre feat. Mbk Bill** (matched on 3 of the 4 tops). Flop "Birds of a feather" = Succession Main Theme. Others in the metadata: "som original – ★Dante" ×21; "my eyes" by ✗avee ×8; Solitude – Slowed by juno / blindheart; meaningful love (instrumental) by Silo / Steven Cranberry; Succession Main Theme (Geek Music, 915 views).

---

## 6. veriternal (Christian apologetics, not money)

**Profile:** 7.6K followers, 221K likes, 6 videos in 6 days (28 Nov–3 Dec). Uses the same humandisc.store "Make Animations Like Me" link as cryothum.

**Every video is 35k–255k views**, including the first.

| Views | Hook |
|---|---|
| 254,600 | "If God loves everyone, why does hell exist?" |
| 236,300 | "If God knows everything, why did he create people knowing they would reject him?" |
| 187,500 | "If God created everything, then what created God?" |
| 72,200 | "What was God doing before He created the universe?" |
| 58,500 | "If God is good, why does he allow suffering?" (under 1 day old when pulled) |
| 35,200 | "Why did God create humans at all?" (under 2 days old) |

**Look:**
- **Background:** 16:9 black with strong top spotlights.
- **Figures:** soft **3D clay-like white figures**, a glowing sun or star as "God", doors, hearts, scales.
- **Captions:** **left-aligned stacked text** with a thin vertical bar, the key word bold, larger and underlined ("IF **GOD** LOVES **EVERYONE**"). Words fade in as spoken.
- **Voice:** calm, long-sentence argument, ~3.2 words per second.
- **Structure:** "If X, why Y?" (a famous objection) → "Most people treat this as…" → expose the hidden assumption → analogy ("Imagine a mother…", "standing on the North Pole") → resolution.
- **Comments:** very high (1.2k–1.7k on the top videos). **(guess)** The debate topic drives them.

**Sound:** labelled "original sound – veriternal". Shazam matched **"where am i supposed to go?" by ridgeclub** (on our list) on the 255k and 188k videos. No match on the others.

---

## 7. lucerum

**Profile:** 1.4K followers, 189K likes. Bio: "Money, mind and life. Daily uploads." 93 videos in 30 days, ~3 a day. Median **670** views, so most videos fail.

**What worked vs what didn't:**
- **Specific, named facts with numbers worked:**

  | Views | Hook |
  |---|---|
  | 353,900 | "Google is 25 times harder to get into than Harvard." |
  | 248,200 | "Jane Street paid its average employee $2.7 million last year." |
  | 198,500 | "Same town, same grades, both 18. She goes to university. He becomes an apprentice electrician." |
  | 186,200 | "Same job, same pay, both saved $42,000. She buys a house, he keeps renting." |

  Also 168,700 (Jane Street interns), 119,700 (Goldman 0.7%) and 105,500 ("Four times harder than Harvard").
- **Generic motivation and fiction/anime lessons didn't:** "Work is a power too. Rock Lee…" (127), "The quiet years build you" (126), Spider-Man, Whiplash, Superman, Musashi, "Lock in. Fewer than fifty mornings left…" (381). All landed at 120–1,000 views.
- **Length:** the hits are 42–66 s.

**Look:**
- **Format:** 16:9 black with spotlights and soft bokeh circles.
- **Graphics:** white pawn figures, line-icon buildings (Google gate, Jane Street tower, university vs electrician van), counters and scales.
- **Captions:** big wide bold sans caps headlines at the top ("JANE STREET AVERAGE PAY $2.7M", "WHO WINS?"), with **gold highlight and a gold colour grade on the payoff**.
- **"Who wins?" format:** two figures side by side, with age/year counters ticking and totals under each.

**Sounds (Shazam):** **all 4 top videos use "Tuesday" by Burak Yeter feat. Danelle Sandoval**, which is **not on our list**. TikTok labels it "original sound – lucerum". The flops used other audio: VYZEE (SOPHIE slowed) on "quiet years" (126), and no match on the Rock Lee video.

---

## 8. nodecash

**Profile:** 16.5K followers, 387K likes. Bio: "Mindset, money & discipline. 1% better daily." 37 videos, ~1 a day. Median 5.3k.

**Top 4:**
| Views | Length | Hook | Retention line in the voiceover |
|---|---|---|---|
| 716,100 | 70 s | "Disappear for six months. Nobody will notice. And that's exactly the point." | "Stay until the end, because step three is the one almost everybody gets wrong." Description ends "Comment N…" |
| 250,900 | 76 s | "Five years from now, you'll be exactly five years older." | "Now imagine two versions of you." |
| 152,100 | 76 s | "You're not lazy, and I can prove it in 60 seconds." | "And the last part is the one that fixes it." |
| 114,500 | 69 s | "Millionaires pay their doctor bills with their own money." (HSA trick) | "And here is the part almost nobody knows." |

The top three were all posted at 17:00 UTC on 18 Nov, within the same minute.

**Bottom 2:**
- **529-to-Roth rule (436):** niche US tax detail with dense green UI cards.
- **"You don't run out of money. You run out of time." (442):** **9:16** black-and-white stock footage of an old man with texture-filled bold text. Not animated, so it breaks the account's style.

**Look:**
- **Top 3:** pure black, minimal. Big glowing white letter-spaced sans text ("DISAPPEAR FOR 6 MONTHS.", "2026 → 2031", "YOU'RE NOT LAZY"), small outline icons, a 3D wireframe stick figure climbing wireframe stairs, an "NODE" end card. Very slow and calm.
- **Money explainers (HSA, 529):** dark starfield, 3D glass cards with green accents, coin animations.
- **Descriptions:** "Why X explained step by step:" and `#money #personalfinance`.

**Sounds:** Shazam: "particles (super slowed)" by velours (152k); "addiction (Slowed)" by LONOWN & Asenssia (HSA, 115k); flops = "état d'esprit (state of mind) interlude" by TJester into "do i clench my fists? (slowed + reverb)" by ridgeclub (442), and "Lost and Found (Slowed)" by XdrianGM (436). The 716k video had no match. Metadata: Solitude / Solitude – Slowed / Solitude – Ultra Slowed (juno, blindheart); "The Turkish Edit" by mhmt (101k); "son original – ryna.home" (251k); "original sound – Silo" (716k); "original sound – slwdtsng" (152k); "YaaPUBG" by Leak (319k); "addiction" by Asenssia (on our list); "do i clench my fists? (slowed + reverb)" by ridgeclub (442, a flop; same artist as our "where am i supposed to go?").

---

## Cross-account patterns

### What the top videos share
1. **The first sentence is the hook, spoken at 0.0 s and on screen within 0.5 s.** Every top video starts talking immediately. Frame 0 is never empty on a top video. It already shows the hook text or a moving number.
2. **The hook is one of five types:**
   - **Counter-intuitive money claim:** "The student who fails the most will end up making the most money" (cryothum, 4.2M).
   - **"Why do billionaires…? It's not because… It's a trick":** richardknows22, 1.4M.
   - **Insult or guilt + profanity:** "You're a worthless piece of sh*t", "Get off your f*cking ass" (anti_cheat, 600k+).
   - **Deadline + guilt:** "Six weeks till 2027. Get the f*ck up." / "One month left." (noaudiences, 650k–1.1M).
   - **Specific fact with a big name and a number:** "Jane Street paid its average employee $2.7M" (lucerum).
3. **Concrete beats abstract.** Winners name a person, company, number or deadline. Abstract lines ("Being smart can make you broke", "The quiet years build you") underperformed on the same accounts. (This is mostly my reading of cryothum and lucerum, so treat it as a strong guess.)
4. **16:9 landscape on a black background** for every account except richardknows22. The vertical videos that flopped were the off-style ones. richardknows22 shows 9:16 can work if the whole video is built for it (full-screen 3D, not a letterboxed 16:9).
5. **A visible number or counter** in the first seconds: "$0 → $756,052", "42 DAYS LEFT", "2H SCREEN TIME", "NET WORTH $1,000,000,000", "25x".
6. **One glowing "you" figure** (white or gold) against grey crowds or empty space. Gold = you / success, red = loss / tax.
7. **Continuous animation, not cuts.** Scenes morph and the camera drifts. Something changes every ~1–2 s.
8. **A fixed structure:** hook → "most people think…" → story or maths → reversal → one-line lesson or command.
9. **Series and recurring characters:** "Richard", the "three people / three rooms / five friends" list series, "Who wins?" comparisons, "If God… why…?".

### What the flops share
- **Off-brand format:** 9:16 or letterboxed when the account normally posts 16:9 (anti_cheat's early videos, noaudiences "send this to the friend", nodecash stock footage), or a different colour grade (notchnoir blue/orange).
- **Weak or empty first frame:** a single small word ("One", "Get") or nothing at 0 s; or a whole static paragraph with no motion (notchnoir "Birds of a feather").
- **Repeating a recent hit too closely:** NFL after basketball (richardknows22), "Being smart makes you broke" after "Smartest person you know is broke" (cryothum).
- **Generic quotes and fiction/anime lessons** without a number or a named real example (lucerum).
- **Narrow technical topics** (nodecash 529-to-Roth).

### Length
There's no single best length. It depends on the style:
- **Shouting / command style** (anti_cheat, noaudiences): **17–31 s** hit hardest (685k, 612k, 1.1M, 709k, 291k).
- **Explainer / story style** (cryothum, richardknows22, notchnoir, veriternal, nodecash): **60–80 s**, and many top videos are over 65 s.

### Hooks that worked (verbatim first lines of top videos)
- "The student who fails the most will end up making the most money." (4.2M)
- "The smartest person you know is probably broke, and the reason why explains almost everything about money." (2.3M)
- "The first $10,000 is way harder than the next $100,000." (1.6M)
- "Why do billionaires never leave their money straight to their kids?" (1.4M)
- "Surround yourself with two millionaires, and you will become the third." (1.3M)
- "Six weeks till 2027. Get the f*ck up." (1.1M)
- "Everybody's on GTA 6. Perfect time to steal that pirate token." (981k)
- "Why do billionaires like Mark Zuckerberg and Steve Jobs take a salary of just one dollar a year? It's not because they're humble." (951k)
- "Disappear for six months. Nobody will notice. And that's exactly the point." (716k)
- "You've been scrolling for two hours. Don't lie." (709k)
- "Imagine being a fat b*tch." (695k)
- "You're a worthless piece of sh*t." (686k)
- "One month left. Get the f*ck up. Everyone else already gave up on this year." (647k)
- "Get off your f*cking ass. Right now. Nobody is coming to save you." (612k)
- "Why do billionaires buy sports teams? It's not because they love the game. It's a tax trick." (452k)
- "Why do so many billionaires suddenly move to Florida? It's not the weather. It's a tax trick." (410k)
- "Google is 25 times harder to get into than Harvard." (354k)
- "Get up. Right now. Not tomorrow. Not Monday." (291k)
- "If God loves everyone, why does hell exist?" (255k)
- "Five years from now, you'll be exactly five years older." (251k)
- "Jane Street paid its average employee $2.7 million last year." (248k)
- "You only need three people in your corner." (242k)
- "Be the dumbest person in one room, the smartest in another, and a stranger in the third." (201k)
- "Same town, same grades, both 18…" (199k)
- "You're not lazy, and I can prove it in 60 seconds." (152k)
- "Millionaires pay their doctor bills with their own money." (115k)

### Retention lines used mid-video
- "Stay until the end, because step three is the one almost everybody gets wrong."
- "And the last part is the one that fixes it."
- "Here's what nobody tells you." / "Here's the part almost nobody knows."
- "Now imagine two versions of you." / "Imagine someone who…"
- "This video isn't motivation, it's a mirror. So when this ends, don't swipe."
- "Richard shows you how it works."

### CTAs seen
- Animated "FOLLOW RICHARD / MORE TRICKS OF THE RICH" button with a cursor clicking it (richardknows22).
- "Comment N…" in the description (nodecash, 716k).
- "Tag the one who needs to hear it" / "Send this to your homie" in the description (anti_cheat).
- A yes/no comment question on screen at the end (richardknows22).
- A command as the last spoken word: "Get up. Now." / "Pick one." / "Lock in."
- Bio link selling the method: anti_cheat (beacons), cryothum and veriternal (humandisc.store animation course), noaudiences (netlify site).

---

## Sounds

Shazam was run on two 15 s clips per video (from 2 s and 25 s). Many clips returned "no match" because the voiceover covers the music, or the music is the account's own bed. The Shazam API was also slow and timed out on a few. Counts below are **how many of all 390 videos use the sound**, from the metadata, with the Shazam ID where I have one. ★ = **not on our existing list.**

### Identified by Shazam
| Song (Shazam) | Shown in TikTok metadata as | Uses (of 390) | Median views | Where |
|---|---|---|---|---|
| S0N6F0RMYD34TH (Ultra Slowed / Fatal Slowed), STAKILLAZ & DISGRACEMODE | "original sound – ANTI-CHEAT", "som original – 爱 N X", "S0N6F0RMYD34TH – Slowed" | ~22+ | 103k for the 爱 N X upload | anti_cheat top 1 (981k), top 2 (695k); noaudiences |
| HOPUR, cankick & NEVERLOSE | "audio originale – YOUNG TEKI" | 19 | 36k | anti_cheat top 3 (686k); noaudiences 88k |
| VYZEE (SOPHIE slowed), Murat | "son original – Pezeul" | 5 | 246k | anti_cheat top 4 (612k); lucerum flop (126) |
| **Vyzee, SOPHIE (unslowed per Shazam)** | "oryginalny dźwięk – oskr." | 7 | 39k | **noaudiences 1.1M and 709k** |
| ★ **Tuesday, Burak Yeter feat. Danelle Sandoval** | "original sound – lucerum" | all 4 lucerum tops | — | **lucerum's 354k, 248k, 199k, 186k**. Its two flops used other audio. Strongest single-account sound signal in the data. |
| ★ **Golden Eyes, MBK Killa Tre feat. Mbk Bill** | "Goldeneye 007 – Slowed – prodXXKTJSX" | 27 | 12k | **notchnoir 242k, 201k, 182k** |
| ★ **Dunkin, Hoper Lopez** | "original sound – тек найн" | 8 | 12k | **noaudiences 647k**; nodecash 52k, 17.5k |
| ★ particles (super slowed), velours | "original sound – slwdtsng" | 1 | 152k | nodecash top 3 |
| addiction (Slowed), LONOWN & Asenssia | "Original Sound – TikTok Advertiser" / "addiction – Asenssia" | 4 | — | nodecash top 4 (115k), and 6k |
| where am i supposed to go?, ridgeclub | "original sound – veriternal" | 2 of 4 tops checked | — | veriternal 255k, 188k |
| ★ do i clench my fists? (slowed + reverb), ridgeclub | same name | 1 | 442 | nodecash flop |
| ★ état d'esprit (state of mind) interlude, TJester | (start of the nodecash flop) | 1 | 442 | nodecash flop |
| ★ Lost and Found (Slowed), XdrianGM | "original sound – Ronny ron" | 1 | 436 | nodecash flop (529 Roth) |
| ★ Succession Main Theme, Geek Music | same name | 1 | 915 | notchnoir flop |
| ★ CURRENT 电流电音慢摇, BOBOM MUSIC | "som original – luccs'" | 1 | 1,157 | noaudiences flop |

### Not identified (no Shazam match), from metadata only
| Sound in metadata | Uses | Median views | Notes |
|---|---|---|---|
| ★ "nhạc nền – Plennus" | 16 | 152k | All richardknows22 "billionaire" videos. Quiet background bed. |
| ★ "Inspiring Violins", D'MICHEL LEB / soul frequency | 1 | 1.4M | richardknows22 top video. Named track, worth trying. |
| "original sound – cryothum" | 43 | 322k | Own VO plus quiet bed, no music match. |
| ★ "som original – ★Dante" | 21 | 10.5k | notchnoir's October sound |
| ★ "original sound – will kim" | 4 | 166k | noaudiences 291k, 177k, 156k |
| ★ "my eyes", ✗avee | 8 | 4.7k | notchnoir |
| ★ "Solitude" / "Solitude – Slowed" / "– Ultra Slowed", juno & blindheart | 6 | ~1–27k | nodecash, notchnoir |
| ★ "The Turkish Edit – orijinal ses", mhmt | 2 | 51k | nodecash 101k |
| ★ "son original – ryna.home" | 1 | 251k | nodecash top 2 |
| ★ "original sound – Silo" | 5 | 1.5k | includes nodecash 716k (top 1) |
| ★ "YaaPUBG", Leak | 1 | 319k | nodecash 30 Oct |
| ★ "son original – 𝐴𝐹 𝑀𝑈𝑆𝐼𝐶 ♪" | 1 | 66k | nodecash |
| ★ "เสียงต้นฉบับ – SAN577" | 1 | 44.5k | nodecash |
| ★ "INSONAMIA (Slowed + Reverb)", Luke Muzzic | 1 | 7.5k | anti_cheat |
| ★ "LarpMaxxing", anatary | 2 | 5.6k | anti_cheat, noaudiences |
| ★ "Destroy it All / YUJI! (Slowed)", Ryutqc / NORWXXD REAPER | 1 | 2.8k | noaudiences |
| ★ "i was born to be alone", forworn | 1 | 2.8k | noaudiences |
| ★ "Chasing Cities", Tyron | 1 | 5.5k | noaudiences |
| ★ "meaningful love – instrumental", Silo / Steven Cranberry | 1 | 15.6k | notchnoir |
| ★ "in the bleak midwinter", .diedlonely | 1 | 28.6k | richardknows22 |
| ★ "original sound – nellysmelodies", "– the_phonkface", "– DDux", "– oqgap", "– levxpiano", "– Julie J. Morris", "– Saifali", "– yvesnord", "audios • wqynes" | 1–2 each | mostly <16k | one-offs |

### New sounds worth testing first
1. **Tuesday** (Burak Yeter feat. Danelle Sandoval): on all 4 of lucerum's hits.
2. **Golden Eyes** (MBK Killa Tre), the "Goldeneye 007 – Slowed" upload: notchnoir's breakout sound.
3. **Dunkin** (Hoper Lopez), the "тек найн" upload: noaudiences 647k.
4. **Inspiring Violins** (D'MICHEL LEB): richardknows22's 1.4M.
5. **particles (super slowed)** (velours): nodecash 152k.
6. The "will kim" sound (unidentified): three noaudiences hits.

Our existing list is used widely by the winners: S0N6F0RMYD34TH, HOPUR, Vyzee, addiction (Slowed), and where am i supposed to go?. That confirms we're already on the right sounds for the shouty style.

---

## Checklist for our videos

1. **16:9, 1920×1080, black background**, unless we build a full 9:16 3D scene the way richardknows22 does. Never letterbox.
2. **Voice starts at 0.0 s** with the hook sentence. Put the hook on screen in frame 0, big and bold, with 1–2 words highlighted in gold/yellow.
3. **Something moving in frame 0:** a counter ticking, a figure lit by a spotlight, a number. Never a blank or single-word first frame.
4. **Pick one hook type per video:** counter-intuitive money claim / "Why do billionaires…? It's not because… It's a trick" / deadline + guilt ("X weeks till 2027") / insult-then-flip / named company + number fact.
5. **Make it concrete:** a named person, company, number, age or deadline in the first sentence.
6. **Structure:** hook → "Most people think…" → "Imagine someone who…" (story or maths with on-screen numbers) → reversal → one-line lesson → command or CTA.
7. **Pick the length to match the style:**
   - Shouty command videos: 17–35 s, ~3 words/s (~90 words).
   - Explainers: 60–75 s, ~3 words/s (~190–220 words).
8. **Visual language:**
   - One glowing "you" figure; gold = you / win, red = loss / tax, grey = the crowd.
   - Rolling counters, graphs bending up, staircases, scales, doors, calendars, phones in bed.
9. **No hard cuts.** Keep continuous motion (slow push-ins, pans, morphs), with something changing every 1–2 s. Light-ray bursts on the payoff word.
10. **Captions:** either (a) one word at a time, large, top-centre, key words gold (anti_cheat / richardknows22); or (b) a whole phrase at once in Anton-style condensed caps with a gold key word (noaudiences); or (c) mixed-size kinetic typography with an underline swoosh and small bottom subtitles (notchnoir). Pick one per series and keep it.
11. **Add a retention line** about a third of the way in ("Stay until the end, step three…" / "the last part is the one that fixes it").
12. **End with a command or CTA:** an animated follow button, "Comment X", "Tag the one who…", "Send this to…".
13. **Make series, not one-offs:** a recurring character (our own "Richard"), numbered lists ("three people…"), "Who wins?" comparisons. Don't remake a hit within 2 weeks with only a noun swapped.
14. **Ride trends where they fit:** GTA 6, "X weeks till 2027", New Year countdowns.
15. **Descriptions:** short ("get up..") or the hook line plus 4–5 hashtags. anti_cheat and noaudiences use `#motivation #larp #larping #takeaction #successful`; richardknows22 uses `#rich #richlife`; cryothum uses `#mindset #money #success #business #motivation`.
16. **Sound:**
    - Shouty / command style: slowed phonk, keeping our existing S0N6F0RMYD34TH / HOPUR / Vyzee set (all used by the 600k–1.1M winners).
    - Explainer style: a quiet bed under a clear voice. Test **Tuesday** (Burak Yeter), **Golden Eyes** (MBK Killa Tre) and **Inspiring Violins** (D'MICHEL LEB).
17. **Posting:** the strongest account (cryothum) posts exactly once a day. Volume alone didn't work: lucerum posts ~3 a day with a 670 median.
