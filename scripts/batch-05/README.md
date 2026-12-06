# Batch 05 (2026-12-06): 21-25 Dec + 1 spare

Rules: `scripts/WRITING-RULES.md` (discplined.mind formula). Same per-line fields as batch-04 (`word`, `diagram`, one `punch`), plus `slot` (planned post day).
Sentences are short with commas every few words so the engine's caption chunker (≤4 words, breaks at commas/full stops) splits cleanly; no `split` overrides needed.
`total` = estimate from word count; check after TTS. Money videos must stay > 60 s (lower `rate` to -4% if short).

| ID | Slot | Title | Type | Theme | Voice | Rate | Words | Est. |
|---|---|---|---|---|---|---|---|---|
| c01 | 21 Dec | Still paying for Christmas | Money, Christmas | red | Ava | -3% | 177 | ~70 s |
| c02 | 22 Dec | What your hourly pay really is | Money | mono | Ava | +0% | 171 | ~66 s |
| c03 | 23 Dec | The 1% fee that costs $176K | Money | grey | Ava | -2% | 163 | ~64 s |
| c04 | 24 Dec | Who you're pretending for at Christmas | People, Christmas | grey | Emma | +0%/-2Hz | 99 | ~39 s |
| c05 | 25 Dec | Your parents' money habits | Growth/people | red | Emma | +2% | 134 | ~50 s |
| c06 | spare | You're not productive, you're busy | Growth | mono | Ava | +3% | 119 | ~45 s |

Captions, hashtags, pinned comment, sound + backup + volume are in each JSON. Source figures are in `facts` (money maths computed; c05 = Whitebread & Bingham, Cambridge 2013, habits set by ~age 7). No profanity, no 2027 hype.
