# tools/hear - Claude's ears

Claude can't hear audio directly. These two scripts turn sound into things Claude can read
(numbers, text) and see (a spectrogram picture). Free tools only.

| Script | Runs where | What it hears |
|---|---|---|
| `hear.py` | cloud container (no internet needed) | loudness (LUFS, peak, clipping), silences, **music bed present or not**, tempo/BPM, rough key, voice-vs-bass balance, **which researched sound it matches** (Chromaprint fingerprint vs `references/`), plus a spectrogram + level PNG |
| `pc_hear.py` | owner's Windows PC (via Remote Control) | **speech-to-text** (faster-whisper; on a music track any words = vocals = banned), **Shazam song ID** (title/artist), **live listen**: records what the PC is playing (e.g. a TikTok Studio draft in Chrome) and IDs + transcribes it |

Why split: the cloud blocks HuggingFace/Whisper model downloads and Shazam; the PC doesn't.

## Cloud
```
pip install -r tools/hear/requirements-cloud.txt   # libchromaprint is already on the image
python3 tools/hear/hear.py FILE            # report + /tmp/hear/<name>_hear.png (open with Read)
python3 tools/hear/hear.py FILE --no-refs  # skip reference matching (faster)
```
Reference match: >=0.85 same recording, 0.75-0.85 possible, <0.75 no match (noise floor ~0.67).

## PC (Remote Control, repo at C:\repo\tikok auto account\tiktok-faceless-pipeline)
```
py -3.11 -m pip install -r tools/hear/requirements-pc.txt
py -3.11 tools/hear/pc_hear.py all FILE           # transcript + Shazam
py -3.11 tools/hear/pc_hear.py listen 20          # play the draft in Chrome first, unmuted
```
First transcribe downloads the Whisper "small" model (~460 MB) once, then works offline.

## Typical checks
- Video Maker, before Studio: `hear.py` on the render -> LUFS about -14 to -16, no clipping, music_bed as expected.
- Video Maker, after adding the sound in Studio: play the draft, `pc_hear.py listen 25` -> Shazam title must match `references/sounds.md`; transcript of the music must be empty (no vocals).
- Quality Reviewer: `hear.py` picture + PC transcript to check the voice is clear over the music and the words match the script.

## Vetting (10 Dec 2026)
faster-whisper 1.2.1 (SYSTRAN, MIT), shazamio 0.9.0 (MIT, unofficial Shazam API), SoundCard 0.4.6 (bastibe, BSD),
librosa, pyloudnorm, pyacoustid/libchromaprint (beets project). All on PyPI, maintained, no install hooks or network
calls beyond model download / Shazam lookup.

## Tested 10 Dec 2026 (PC)
- ref07 clip: Shazam = "VYZEE (SOPHIE slowed)" by Murat; transcript caught the competitor's voiceover.
- m01 render: full voiceover transcribed word for word (23 segments).
- Live listen (ref01 playing in Media Player, 12 s): Shazam = "S0N6F0RMYD34TH (Fatal Slowed)" by STAKILLAZ & DISGRACEMODE.
Limits: Shazam IDs the song even under voiceover, but the transcript can't separate sung vocals from our voiceover, so check
the bare sound for vocals. Live listen records everything playing: mute other audio. Harmless shazamio connection warnings.
