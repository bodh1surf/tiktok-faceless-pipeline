# Voice candidates for m01 (fast male narrator, target 210-240 wpm). Run from pipeline\v2.
# Main take = Andrew +24% -> voice.wav + timing.json + words.json. Candidates only write audio.
python tts2.py m01
python tts2.py m01 --rate "+14%" --out "cand_andrew_14.wav"
foreach ($v in "en-US-BrianMultilingualNeural","en-US-ChristopherNeural","en-US-GuyNeural","en-US-EricNeural","en-US-SteffanNeural") { python tts2.py m01 --voice $v --out "cand_$v.wav" }
