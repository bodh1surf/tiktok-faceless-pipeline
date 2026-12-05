"""25-voice lineup so the owner can pick ONE channel voice by ear.
Usage: python voice_lineup.py  -> docs/voice-lineup/NN_<voice>.mp3, lineup_all.mp3 (each clip announced by number), lineup.md
Needs internet (edge-tts) and ffmpeg (or imageio-ffmpeg).
"""
import asyncio, os, shutil, subprocess, edge_tts

LINE = "Get off your phone. Nobody is coming to save you. It's you, or it's nobody."
# (voice, label) in preference order; missing voices are skipped and later ones fill to 25
WANT = [
 ('en-US-AndrewMultilingualNeural', 'US man, warm'), ('en-US-BrianMultilingualNeural', 'US man, casual'),
 ('en-US-GuyNeural', 'US man, energetic'), ('en-US-ChristopherNeural', 'US man, deep'),
 ('en-US-EricNeural', 'US man, confident'), ('en-US-RogerNeural', 'US man, older'),
 ('en-US-SteffanNeural', 'US man, calm'), ('en-US-DavisNeural', 'US man, deep calm'),
 ('en-US-TonyNeural', 'US man, punchy'), ('en-US-JasonNeural', 'US man, bright'),
 ('en-GB-RyanNeural', 'British man'), ('en-GB-ThomasNeural', 'British man, soft'),
 ('en-AU-WilliamMultilingualNeural', 'Australian man'), ('en-AU-WilliamNeural', 'Australian man'),
 ('en-CA-LiamNeural', 'Canadian man'), ('en-IE-ConnorNeural', 'Irish man'),
 ('en-NZ-MitchellNeural', 'New Zealand man'), ('en-ZA-LukeNeural', 'South African man'),
 ('en-NG-AbeoNeural', 'Nigerian man'), ('en-IN-PrabhatNeural', 'Indian man'),
 ('en-US-AvaMultilingualNeural', 'US woman, warm'), ('en-US-EmmaMultilingualNeural', 'US woman, clear'),
 ('en-US-AriaNeural', 'US woman, confident'), ('en-US-JennyNeural', 'US woman, friendly'),
 ('en-US-MichelleNeural', 'US woman, calm'), ('en-GB-SoniaNeural', 'British woman'),
 ('en-GB-LibbyNeural', 'British woman, young'), ('en-AU-NatashaNeural', 'Australian woman'),
 ('en-CA-ClaraNeural', 'Canadian woman'), ('en-IE-EmilyNeural', 'Irish woman'),
]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'voice-lineup')

def ff():
    return shutil.which('ffmpeg') or __import__('imageio_ffmpeg').get_ffmpeg_exe()

async def main():
    os.makedirs(OUT, exist_ok=True)
    have = {v['ShortName'] for v in await edge_tts.list_voices()}
    picks = [w for w in WANT if w[0] in have]
    # keep a male/female balance: up to 15 men, rest women
    men = [p for p in picks if ' man' in p[1]][:15]; women = [p for p in picks if 'woman' in p[1]]
    picks = (men + women)[:25]
    parts, md = [], ['# Voice lineup (same line, 25 voices)', '', f'Line: "{LINE}"', '', '| # | Voice | Type |', '|---|---|---|']
    for i, (v, label) in enumerate(picks, 1):
        clip = os.path.join(OUT, f'{i:02d}_{v}.mp3')
        for attempt in range(3):
            try:
                await edge_tts.Communicate(LINE, v, rate='+5%').save(clip); break
            except Exception as e:
                if attempt == 2: raise
                await asyncio.sleep(3)
        ann = os.path.join(OUT, f'_n{i:02d}.mp3')
        await edge_tts.Communicate(f'Number {i}.', 'en-US-JennyNeural', rate='+15%').save(ann)
        parts += [ann, clip]; md.append(f'| {i} | {v} | {label} |'); print(i, v)
    lst = os.path.join(OUT, '_list.txt')
    with open(lst, 'w') as f:
        for p in parts: f.write(f"file '{os.path.abspath(p)}'\n")
    subprocess.run([ff(), '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-af', 'apad=pad_dur=0', '-ar', '24000', '-ac', '1', '-b:a', '96k', os.path.join(OUT, 'lineup_all.mp3')], check=True)
    for p in parts[::2] + [lst]: os.remove(p)
    open(os.path.join(OUT, 'lineup.md'), 'w').write('\n'.join(md) + '\n')

asyncio.run(main())
