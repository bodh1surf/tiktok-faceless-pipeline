# Voice queue (made on the PC when it's on: Edge TTS is blocked in the cloud)

Command on the PC (repo root): `python pipeline/v2/tts2.py <id>` -> `pipeline/v2/<id>/voice.wav + words.json`, then push to main.
Voices: motiv look = Andrew +14% (as m01-m09, owner-approved look); all other formats Ava 75% / Emma 25%.

| id | script | voice | status |
|---|---|---|---|
| m10 | pipeline/v2/m10/script.json | as script.json | QUEUED |
| d01 | scripts/batch-06/d01.json | Ava -4% | QUEUED (needs copying into pipeline/v2/d01 first) |
