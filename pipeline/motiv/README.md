# motiv: @motivxmab-look engine (2D, cairo)
Spec: `research/motivxmab/BRIEF.md`. Black + drifting dust, faint floor grid, glowing cyan YOU pawn, white/grey others,
Montserrat Bold caps captions at the top (64 px, one blue keyword), constant camera push/drift, sideways slide between lines.
Safe area: floor y=640, labels <= y 715, nothing important in the bottom third.

- `engine.py` shapes (pawn, pill, ring, text, floor), background, captions, glow pass, renderer.
- `m01.py` scenes for m01 "The kid who asked why" (one picture per script line). Voice/data: `pipeline/v2/m01/`.
- Caption chunks come from `"caps"` in script.json (`|` = break, `*word*` = blue keyword), timed by words.json.

Render (cloud, 4 cores ~3 min for 50 s):
```
pip install pycairo; cp pipeline/motiv/fonts/*.ttf ~/.fonts && fc-cache -f
cd pipeline/motiv && python3 engine.py ../v2/m01 m01            # -> ../v2/m01/out.mp4 (1080p60, voice only)
python3 engine.py ../v2/m01 m01 1.0,5.2                          # preview stills
```
Voice: on the PC, `pipeline/v2/tts2.py m01` (Edge TTS is blocked in the cloud).
