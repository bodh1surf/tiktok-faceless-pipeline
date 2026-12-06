# Hook test: best01 "Your next raise is worth $472,000"

Body = `pipeline/v2/best01` from line 2 ("Most people spend it in about a month.") to the end, unchanged.
Each `hook-X.json` is the full pipeline script with only line 1 swapped. Voice: Ava, +5%, as best01.
Original hook is 12 words / 3.36 s; B and C are also 12 words, so length should stay ~61 s. **Check real length after TTS; must be > 60.0 s.**

| Var | Spoken line 1 | Caption (frame 0) | Opening visual | Why it might win |
|---|---|---|---|---|
| **A** control | Your next pay rise could be worth nearly half a million dollars. | YOUR NEXT RAISE = **$472,000** | Emerald $ counter rolls 0 → 472,000 (as rendered) | Big concrete number in sentence 1 (cryothum formula, top data) |
| **B** loss | Spending your next pay rise could cost you nearly half a million dollars. | SPENDING YOUR RAISE = **-$472,000** (red, `^…^` markup) | Counter starts at $472,000 and drains to $0 in red, coins falling | Loss aversion: "cost you" beats "worth" on money hooks; red used only for loss (theme rule) |
| **C** curiosity | Here's what one five thousand dollar raise turns into after thirty years. | $5,000 RAISE + 30 YEARS = **?** | $5,000 tag, counter spinning blurred digits, "?" pulses | Open loop: number withheld until the 30-year reveal (~40 s), pulls watch time |

## Order (one per test slot, 19:30 UK, same weekday if possible)
1. **A first.** Already rendered and saved as a TikTok draft, so it's free to post and gives the baseline.
2. **B next** (strongest challenger: same number, loss framing). Post 3-4 days after A with other videos between.
3. **C last**, only if B doesn't clearly beat A.

## How we pick the winner (Analytics, 48 h, from TikTok Studio)
1. **% viewers past 2-3 s** (Studio retention graph, the hook metric) — main decider.
2. Avg watch time / full-watch %.
3. Views at 48 h (noisy, tie-break only).
A variant wins if it beats the other by **≥5 points** on 2-3 s retention. Smaller gap = tie, keep A (simpler).

## Captions (TikTok post text)
- A: Your next raise is worth $472,000. Most people spend it in a month. #money #investing #personalfinance #compoundinterest #financetips
- B: Spending your next raise could cost you $472,000. #money #investing #personalfinance #compoundinterest #financetips
- C: What one $5,000 raise turns into after 30 years. #money #investing #personalfinance #compoundinterest #financetips

**Sound (all three):** Tuesday (Burak Yeter), volume ~10%. **Backup:** Inspiring Violins (D'MICHEL LEB), ~10%.

## Render notes (when owner says go)
- TTS only line 1 on the owner's PC (`tts2.py`, Edge Ava +5%), splice with the existing best01 `voice.wav` from line 2 on, shift `timing.json`.
- New hook scene in `scenes_best01.py` per variant (B: red draining counter; C: spinning "?"). Rest of scenes reused.
- 4K/60 fps standard: Studio's Chrome upload may cap file size; may need the phone app.
- Facts: $5,000/yr at 7%, invested at year end: 30y $472,304. Illustrative, not advice.
