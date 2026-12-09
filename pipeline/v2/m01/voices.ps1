# Voice candidates for m01 (fast male narrator). Run from pipeline\v2. Main take = Andrew -> voice.wav + words.json.
python tts2.py m01
foreach ($v in "en-US-BrianMultilingualNeural","en-US-ChristopherNeural","en-US-GuyNeural","en-US-EricNeural","en-US-SteffanNeural") { python tts2.py m01 --voice $v --out "cand_$v.wav" }
