"""Make short voice samples so a person can pick a voice by ear.
Usage: python voice_samples.py   -> samples/<voice>__<line>.mp3 (needs internet, edge-tts)
"""
import asyncio, os, edge_tts

VOICES = [  # free Microsoft neural voices that suit motivation/money content
    ('en-US-AndrewMultilingualNeural', '+5%', '+0Hz'),
    ('en-US-BrianMultilingualNeural', '+5%', '+0Hz'),
    ('en-US-ChristopherNeural', '+5%', '-2Hz'),
    ('en-US-GuyNeural', '+8%', '+0Hz'),
    ('en-US-EricNeural', '+8%', '+0Hz'),
    ('en-US-RogerNeural', '+8%', '+0Hz'),
    ('en-US-SteffanNeural', '+5%', '+0Hz'),
    ('en-GB-RyanNeural', '+5%', '+0Hz'),
]
LINES = {
    'hype': "Get off your phone. You've spent three hours today watching other people live their dreams. Nobody is coming to save you.",
    'calm': "Ten dollars a day can make you a millionaire. Most people believe you need a big salary to get rich. So they wait.",
}

async def main():
    os.makedirs('samples', exist_ok=True)
    for v, rate, pitch in VOICES:
        for name, text in LINES.items():
            out = f'samples/{v}__{name}.mp3'
            await edge_tts.Communicate(text, v, rate=rate, pitch=pitch).save(out)
            print(out)

asyncio.run(main())
