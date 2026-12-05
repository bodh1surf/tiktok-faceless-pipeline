"""20 more distinctive voice options (round 2).
Usage: python voice_lineup2.py -> docs/voice-lineup-2/NN-<label>.mp3 + lineup.md
Mix of: tuned versions of the chosen voices, rarer accents, and multilingual voices reading English.
"""
import asyncio, os, edge_tts

LINE = "Get off your phone. Nobody is coming to save you. It's you, or it's nobody."
# (label, voice, rate, pitch)
WANT = [
 ('emma-hype',            'en-US-EmmaMultilingualNeural', '+14%', '+2Hz'),
 ('emma-calm-low',        'en-US-EmmaMultilingualNeural', '-6%',  '-6Hz'),
 ('ava-hype',             'en-US-AvaMultilingualNeural',  '+14%', '+0Hz'),
 ('ava-deep-slow',        'en-US-AvaMultilingualNeural',  '-8%',  '-8Hz'),
 ('andrew-trailer-deep',  'en-US-AndrewMultilingualNeural','-10%','-14Hz'),
 ('christopher-very-deep','en-US-ChristopherNeural',      '-8%',  '-12Hz'),
 ('guy-fast-coach',       'en-US-GuyNeural',              '+20%', '+0Hz'),
 ('british-man-deep',     'en-GB-RyanNeural',             '-6%',  '-10Hz'),
 ('british-girl-maisie',  'en-GB-MaisieNeural',           '+0%',  '+0Hz'),
 ('french-man-remy',      'fr-FR-RemyMultilingualNeural', '+0%',  '+0Hz'),
 ('french-woman-vivienne','fr-FR-VivienneMultilingualNeural','+0%','+0Hz'),
 ('german-man-florian',   'de-DE-FlorianMultilingualNeural','+0%','+0Hz'),
 ('german-woman-seraphina','de-DE-SeraphinaMultilingualNeural','+0%','+0Hz'),
 ('italian-man-giuseppe', 'it-IT-GiuseppeMultilingualNeural','+0%','+0Hz'),
 ('korean-man-hyunsu',    'ko-KR-HyunsuMultilingualNeural','+0%', '+0Hz'),
 ('indian-woman-neerja',  'en-IN-NeerjaExpressiveNeural', '+0%',  '+0Hz'),
 ('singapore-man-wayne',  'en-SG-WayneNeural',            '+0%',  '+0Hz'),
 ('kenyan-man-chilemba',  'en-KE-ChilembaNeural',         '+0%',  '+0Hz'),
 ('nigerian-woman-ezinne','en-NG-EzinneNeural',           '+0%',  '+0Hz'),
 ('south-african-woman-leah','en-ZA-LeahNeural',          '+0%',  '+0Hz'),
 # fallbacks if any above are missing
 ('philippines-man-james','en-PH-JamesNeural',            '+0%',  '+0Hz'),
 ('nz-woman-molly',       'en-NZ-MollyNeural',            '+0%',  '+0Hz'),
 ('tanzanian-man-elimu',  'en-TZ-ElimuNeural',            '+0%',  '+0Hz'),
 ('irish-man-connor',     'en-IE-ConnorNeural',           '+0%',  '+0Hz'),
 ('aussie-man-william',   'en-AU-WilliamMultilingualNeural','+0%','+0Hz'),
]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'voice-lineup-2')

async def main():
    os.makedirs(OUT, exist_ok=True)
    have = {v['ShortName'] for v in await edge_tts.list_voices()}
    picks = [w for w in WANT if w[1] in have][:20]
    md = ['# Voice lineup 2 (20 distinctive options)', '', f'Line: "{LINE}"', '', '| # | Label | Voice | Rate | Pitch |', '|---|---|---|---|---|']
    for i, (label, v, rate, pitch) in enumerate(picks, 1):
        out = os.path.join(OUT, f'{i:02d}-{label}.mp3')
        for attempt in range(3):
            try:
                await edge_tts.Communicate(LINE, v, rate=rate, pitch=pitch).save(out); break
            except Exception:
                if attempt == 2: raise
                await asyncio.sleep(3)
        md.append(f'| {i} | {label} | {v} | {rate} | {pitch} |'); print(i, label)
    open(os.path.join(OUT, 'lineup.md'), 'w').write('\n'.join(md) + '\n')

asyncio.run(main())
