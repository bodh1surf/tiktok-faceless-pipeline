# Pipeline notes and constraints

- Niche: faceless motivational / money / self-improvement / stoic facts. Black background, glowing line-art figure, bold captions synced to voice.
- Reference clips are other creators' TikToks. Make ORIGINAL videos in that style; never repost theirs (copyright + Creator Rewards "original content" rule). They are not in this repo.
- v1 (`pipeline/v1`): 9:16 1080x1920, ~61s (Creator Rewards needs >60s), Kokoro TTS (am_michael) -> numpy synth music/SFX -> pycairo renderer -> ffmpeg. Synth music was rejected as "AI slop".
- v2 (`pipeline/v2`): 16:9 1920x1080, voice-only export. Add a trending sound in TikTok's sound picker when posting (see `docs/sounds/sounds.md`).
- Reference sounds are slowed phonk: Vyzee (SOPHIE + slowed versions), S0N6F0RMYD34TH (Fatal Slowed), two faced (purc).
- Cloud sandbox network: HuggingFace, edge-tts, ElevenLabs and whisper downloads were blocked; PyPI and GitHub releases work. On a normal PC none of this applies.
- Auto-posting options: TikTok Content Posting API (needs a dev app + audit), or a scheduler (Buffer / Later / Metricool). Either needs the account owner to set it up.
