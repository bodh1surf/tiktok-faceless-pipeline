# Quality gap: ours vs competitors (Researcher, 9 Dec 2026)

Method: watched our posted o06 (Two bosses) on TikTok web in the feed player on the owner's PC, then @noaudiences top video (1.1M) the same way. Compared 8-frame strips of o01, b01, o06 vs cryothum top1 (4.2M), anti_cheat top1, noaudiences top1 (`frames-ours-vs-competitors.jpg`, rows 1-3 ours, 4-6 theirs). Measured loudness + speech rate.

Verdict: our videos are not broken, they are **too small, too thin and too busy to read at feed size**. On a phone a 16:9 video is a strip about a third of the screen tall. In that strip ours is a black band with a tiny caption and 2 px stick figures half hidden under TikTok's username/caption/AI-label overlay (`feed-ours-o06-zoom.png`). Theirs is one giant word and one solid, warm figure (`feed-noaudiences-1.1M.png`).

## Gaps ranked by impact, with fixes for the 2D engine
1. **Scale (biggest).** Caption text is ~4% of frame height (~40 px at 1080p); figures are thin line stick men ~15% tall; many labels 15-25 px. Competitors: caption 15-25% of height, figures 40-60%.
   Fix: caption 150-200 px Anton/Montserrat Black, max 3 words, centred upper-middle; hero figure/object 3-4x bigger (fills ~50% height); delete every label under 60 px.
2. **Bottom third is covered by TikTok UI.** Our floor line, figures and sub-labels sit in the bottom 35%, exactly under the username, caption and AI label.
   Fix: safe area y 8%-62%. Nothing important below 62%.
3. **Clutter / template look.** Ghost outline giant words behind, floor grids, spotlights, 5-10 small figures, mini charts, tick boxes all at once. Competitors show ONE idea per frame.
   Fix: drop the outline background words and grids; one hero + one caption per beat; crowds max 3 figures.
4. **Cold, thin, flat art.** 2 px white/grey strokes on black lose contrast and look cheap. Competitors use filled solid silhouettes with one warm accent (gold) and a glow on the hero.
   Fix: filled silhouettes (min 8 px stroke equivalent), one warm accent (#F5B82E) for YOU/money, red only for loss; light grain + vignette.
5. **Double compression.** Upload copies are crushed to <10 MB (0.9-1.6 Mbps + hqdn3d denoise) and TikTok re-encodes again. Thin lines and spotlight gradients turn to mush/banding. There is no 10 MB limit on TikTok web uploads.
   Fix: upload 1080p60 at CRF 16-18 (~12-20 Mbps), no hqdn3d. Thicker shapes (gap 4) also survive compression better.
6. **Voice (honest flag, owner-locked).** Ava/Emma Edge TTS reads as default TTS; every top competitor in our set uses a deeper male narrator. Recommend ONE A/B test with a free Edge male voice (e.g. Andrew) on an approved script. Owner's call.
7. **Pacing.** 163-169 wpm with 0.35-0.4 s gaps between two-word fragments ("Two bosses. / Same team.") feels slow and robotic vs ~180 wpm top videos.
   Fix: rate +8%, gaps 0.15-0.25 s, longer pause only before the punch line.

Not a gap: loudness (ours -15 LUFS, theirs -12 to -19), 16:9 format, hook-in-frame-0.

Quality Reviewer gate should add: a "feed test" (view at 360x203 px with TikTok overlay mask on the bottom 35%) - caption readable, hero visible, otherwise DENIED.
