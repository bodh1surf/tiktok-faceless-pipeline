# Posting notes: 5-style test (voice only, add the sound in TikTok)

Account: post from a **personal (creator) account**, not Business. Business accounts only get TikTok's
commercial music library, so they can't use the trending phonk sounds the niche relies on, and Creator
Rewards runs on personal accounts.

Voice: free Microsoft Edge neural voices (Andrew for calm styles, Guy for hype), made with `pipeline/v2/tts2.py`. Samples of 8 voices in `docs/voice-samples/`.
Note: Creator Rewards only pays on videos over 60 s; style 1 is now 54 s, so stretch future explainers to 60-80 s.

Add the sound in TikTok's sound picker at low volume (~10-15%) so the voice stays clear.
Post one style per day, same time of day, and log results in `analytics/tracker.csv` at 24 h and 48 h.

| # | File | Style | Length | Modelled on |
|---|---|---|---|---|
| 1 | test-02-ten-dollars-a-day.mp4 | Calm money explainer | 54 s | cryothum |
| 2 | test-03-your-year.mp4 | Deadline hype | 26 s | noaudiences |
| 3 | style3-get-off-your-phone.mp4 | Profane insult hook | 24 s | _.anti_cheat._ |
| 4 | style4-why-billionaires-borrow.mp4 | "Why do billionaires X?" + recurring character Max, **vertical** | 34 s | richardknows22 |
| 5 | style5-one-percent.mp4 | "Same start, who wins?" with real numbers | 34 s | lucerum |

## 1. test-02-ten-dollars-a-day.mp4
Sound: Tuesday (Burak Yeter) or Inspiring Violins (D'MICHEL LEB)
Caption: $10 a day = $1,000,000. The math nobody taught you. #money #investing #compoundinterest #financetips #motivation
Note: assumes 7% average annual return, $10/day from age 20 vs 30, to 65. Illustrative, not financial advice.

## 2. test-03-your-year.mp4
Sound: S0N6F0RMYD34TH (Fatal Slowed) or HOPUR (cankick & NEVERLOSE)
Caption: You said this was your year. #motivation #discipline #2027 #selfimprovement #mindset

## 3. style3-get-off-your-phone.mp4
Sound: Vyzee (SOPHIE) slowed, or HOPUR
Caption: Nobody is coming to save you. #discipline #motivation #getup #selfimprovement #mindset
Note: profanity in the voiceover (on-screen caption is censored). If TikTok limits reach, re-render with "get off your phone".

## 4. style4-why-billionaires-borrow.mp4 (vertical)
Sound: Inspiring Violins (D'MICHEL LEB) or Golden Eyes / "Goldeneye 007 - Slowed" (MBK Killa Tre)
Caption: Why billionaires never sell their stock 👑 Follow Max for more money tricks. #money #billionaire #tax #finance #wealth
Note: "buy, borrow, die" is a real, widely reported US strategy; simplified for the video, not tax advice.

## 5. style5-one-percent.mp4
Sound: Tuesday (Burak Yeter) or particles (super slowed) (velours)
Caption: 1% better every day = 37x in a year. 1.01^365 = 37.8, 0.99^365 = 0.03. #selfimprovement #discipline #mindset #motivation #habits

> Schedule and final captions for the test: see `posting/test-schedule.md`.
