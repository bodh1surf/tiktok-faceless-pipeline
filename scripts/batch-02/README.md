# Batch 02: 2 scripts per test style (written 2026-12-05)

Voice for all: `en-US-EmmaMultilingualNeural` (channel voice). Delivery is set per script via `rate`/`pitch`:
calm explainers `-2% / -2Hz`, Max `+0% / -2Hz`, hype + insult `+12% / +0Hz`.
Lengths are estimates from word count (Andrew-calibrated); **check real length after TTS** — explainers must stay over 60 s
for Creator Rewards. If one lands under 62 s, lower `rate` to `-6%` or add `gap`s.

| # | File | Style | Words | Est. length |
|---|---|---|---|---|
| 01 | b02-01-car-payment-million | 1 money explainer | 173 | ~68 s |
| 02 | b02-02-rule-of-72 | 1 money explainer | 202 | ~78 s |
| 03 | b02-03-four-weeks-left | 2 deadline hype | 66 | ~24 s |
| 04 | b02-04-one-year-older | 2 deadline hype | 72 | ~26 s |
| 05 | b02-05-broke-because-comfortable | 3 insult hook | 65 | ~24 s |
| 06 | b02-06-nobody-cares-excuses | 3 insult hook | 61 | ~22 s |
| 07 | b02-07-max-one-dollar-salary | 4 Max, **9:16** | 181 | ~70 s |
| 08 | b02-08-max-no-cash | 4 Max, **9:16** | 173 | ~67 s |
| 09 | b02-09-start-early-who-wins | 5 who wins, numbers | 178 | ~69 s |
| 10 | b02-10-read-vs-scroll | 5 who wins, numbers | 172 | ~66 s |

## Pronunciation flags (check after TTS)
- Numbers are written as words in `text` on purpose (TTS reads "$1.3M" badly). Keep it that way.
- Avoided "live", "read" (past tense) and "lead". 10 uses "open a book" / "gone through" instead of "read" for that reason.
- `seventy two` (02, 08): make sure it isn't read as "seventy, two" — if so, change to `seventy-two`.
- `Zuckerberg` (07): Edge usually fine; fallback "Mark Zuckerberg" → "the founder of Facebook".
- `Max's` (08): listen for "Max is".
- `US` (07, 08): should say "U.S."; if it says "us", change text to `U.S.`.
- Profanity in 03, 05, 06 voiceover (on-screen caption censored). Same risk note as style 3.

## Captions, hashtags, sounds

**01 Car payment** · Sound: Tuesday (Burak Yeter) or Inspiring Violins
Caption: Your car payment is a $1.3M decision. Run the math. #money #investing #personalfinance #cars #compoundinterest
Facts: $500/month at 7%/yr, compounded monthly: 10y ≈ $87k, 20y ≈ $260k, 30y ≈ $610k, 40y ≈ $1.31M. Illustrative, not advice.

**02 Rule of 72** · Sound: Tuesday or particles (super slowed)
Caption: The one number that tells you when your money doubles. #money #investing #ruleof72 #financetips #compoundinterest
Facts: 72/0.5 = 144 y; 72/7 ≈ 10 y; $10k × 1.07^40 ≈ $150k; 72/24 = 3 y.

**03 Four weeks left** · Sound: S0N6F0RMYD34TH (Fatal Slowed) or HOPUR
Caption: Less than 4 weeks left. What did you actually do? #motivation #discipline #2027 #newyear #mindset
⚠️ Time-bound: post by Dec 31 2026 (true from Dec 4).

**04 One year older** · Sound: Vyzee (SOPHIE) slowed or HOPUR
Caption: 365 days from now, who shows up? #motivation #discipline #2027 #selfimprovement #mindset
Best posted late Dec / early Jan.

**05 Broke because comfortable** · Sound: Vyzee (SOPHIE) slowed
Caption: Comfort is the most expensive thing you own. #discipline #money #motivation #getuncomfortable #mindset

**06 Nobody cares** · Sound: HOPUR or Fatal Slowed
Caption: Results don't care how you feel. #discipline #noexcuses #motivation #selfimprovement #mindset

**07 Max: $1 salary** (vertical) · Sound: Inspiring Violins or Golden Eyes (slowed)
Caption: Why billionaires pay themselves $1 👑 Follow Max for more. #money #billionaire #tax #wealth #finance
Facts: Steve Jobs (Apple) and Mark Zuckerberg (Meta, since 2013) took $1 salaries. Top US federal income tax rate 37%. Unrealised gains untaxed until sale; loans aren't income. Simplified, not tax advice.

**08 Max: no cash** (vertical) · Sound: Golden Eyes (slowed) or Inspiring Violins
Caption: Why billionaires don't keep cash in the bank 👑 Follow Max. #money #billionaire #inflation #wealth #investing
Facts: US inflation long-run avg ≈ 3%; 72/3 = 24 y to halve purchasing power. FDIC insures $250k per depositor, per bank, per ownership category (simplified to "per person, per bank").

**09 Start early** · Sound: Tuesday or particles (super slowed)
Caption: $50k beat $150k. Time > money. #investing #money #compoundinterest #retirement #financetips
Facts: $5k/yr end-of-year at 7%. A: 25-35 → $69k at 35 → × 1.07^30 ≈ $526k at 65. B: 35-65 → ≈ $472k.

**10 Read vs scroll** · Sound: particles (super slowed) or Inspiring Violins
Caption: 20 minutes a day. 10 years. Two different people. #selfimprovement #reading #habits #discipline #mindset
Facts: 20 pages/day × 365 = 7,300 pages ≈ 25 books (~290 pp). 20 min × 365 = 122 h ≈ 5 days; × 10 ≈ 51 days.
