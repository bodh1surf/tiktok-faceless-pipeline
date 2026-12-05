"""Check generated voiceovers: length (explainers must be > 62 s) and spoken words (Whisper transcript).
Usage: python check_voice.py b02_01 b02_02 ...   (needs: pip install faster-whisper)
If an explainer is too short, re-runs tts2.py with a slower rate (-6%, then -10%) and updates script.json.
Writes vNN/transcript.txt and prints a report.
"""
import sys, json, os, subprocess, re, soundfile as sf
LONG = ('explainer', 'Max', 'who wins')   # style keywords that need > 62 s
FLAGS = ['seventy-two', 'seventy two', 'u.s.', 'zuckerberg', "max's", 'live']

def dur(d): x, sr = sf.read(os.path.join(d, 'voice.wav')); return len(x) / sr

def main():
    from faster_whisper import WhisperModel
    m = WhisperModel('base.en', device='cpu', compute_type='int8')
    for d in sys.argv[1:]:
        p = os.path.join(d, 'script.json'); s = json.load(open(p, encoding='utf-8'))
        need = any(k.lower() in s.get('style', '').lower() for k in LONG)
        for rate in ('-6%', '-10%'):
            if not need or dur(d) + 2.2 >= 62: break
            s['rate'] = rate; json.dump(s, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
            subprocess.run([sys.executable, 'tts2.py', d], check=True)
        segs, _ = m.transcribe(os.path.join(d, 'voice.wav'))
        tr = ' '.join(x.text.strip() for x in segs)
        open(os.path.join(d, 'transcript.txt'), 'w', encoding='utf-8').write(tr + '\n')
        script = ' '.join(l['text'] for l in s['lines'])
        hits = [f for f in FLAGS if f in script.lower()]
        print(f'== {d}: {dur(d) + 2.2:.1f}s (video), rate {s.get("rate")}, needs>62: {need}')
        print('   flagged words in script:', hits)
        print('   transcript:', tr)

main()
