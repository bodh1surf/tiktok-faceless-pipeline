"""Voiceover generator: one audio clip per script line, joined with pauses.

Usage:  python tts2.py vNN            (engine/voice from vNN/script.json)
        python tts2.py vNN --engine edge --voice en-US-AndrewMultilingualNeural

Writes vNN/voice.wav, vNN/timing.json (per-line start/end) and vNN/words.json (per-word times for
exact captions, see words.py), all used by engine.py.

Engines
  kokoro  offline, free, needs kokoro.onnx + kv.bin (see README). Flat delivery.
  edge    free Microsoft neural voices via the edge-tts package. Much more natural and
          expressive, needs internet (works on a normal PC; Claude's cloud sandbox is blocked).

script.json keys: "engine", "voice", "speed" (kokoro) or "rate"/"pitch" (edge, e.g. "+8%", "-2Hz").
Per line, "gap" overrides the pause after it.

Pronunciation fixes live in pronunciations.json ({"word or phrase": "respelling"}),
applied to the spoken text only (captions are untouched). Matching is whole-word, case-insensitive.
"""
import sys, json, os, re, shutil, subprocess, tempfile, argparse
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 24000

def load_pron():
    p = os.path.join(HERE, 'pronunciations.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}

def fix_pron(text, pron):
    for k in sorted(pron, key=len, reverse=True):  # longest phrases first
        text = re.sub(r'(?i)\b' + re.escape(k) + r'\b', pron[k], text)
    return text

def ffmpeg_exe():
    exe = shutil.which('ffmpeg')
    if exe: return exe
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

def decode(path):
    out = subprocess.run([ffmpeg_exe(), '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32).copy()

class KokoroTTS:
    def __init__(self, s):
        from kokoro_onnx import Kokoro
        self.k = Kokoro(os.path.join(os.getcwd(), 'kokoro.onnx'), os.path.join(os.getcwd(), 'kv.bin'))
        self.voice, self.speed = s.get('voice', 'am_michael'), s.get('speed', 1.0)
    def say(self, text):
        a, sr = self.k.create(text, voice=self.voice, speed=self.speed, lang='en-us')
        return a.astype(np.float32)

class EdgeTTS:
    def __init__(self, s):
        import edge_tts, asyncio
        self.edge_tts, self.asyncio = edge_tts, asyncio
        self.voice = s.get('voice', 'en-US-AndrewMultilingualNeural')
        self.rate, self.pitch = s.get('rate', '+0%'), s.get('pitch', '+0Hz')
        self.tmp = tempfile.mkdtemp()
    def say(self, text):
        """Returns audio and the voice's own word boundaries [(word, start_s, end_s)] (used for exact captions)."""
        path = os.path.join(self.tmp, 'line.mp3')
        async def run():
            try:   # edge-tts >= 7 only sends word boundaries when asked
                c = self.edge_tts.Communicate(text, self.voice, rate=self.rate, pitch=self.pitch, boundary='WordBoundary')
            except TypeError:
                c = self.edge_tts.Communicate(text, self.voice, rate=self.rate, pitch=self.pitch)
            with open(path, 'wb') as f:
                async for ch in c.stream():
                    if ch['type'] == 'audio': f.write(ch['data'])
                    elif ch['type'] == 'WordBoundary':
                        self.words.append((ch['text'], ch['offset'] / 1e7, (ch['offset'] + ch['duration']) / 1e7))
        # The Edge service sometimes returns no audio at random (seen with Andrew, Dec 2026): retry.
        for attempt in range(12):
            self.words = []
            try:
                self.asyncio.run(self.asyncio.wait_for(run(), 25)); break      # a line takes 1-3 s; the service sometimes just hangs
            except (self.edge_tts.exceptions.NoAudioReceived, self.asyncio.TimeoutError, OSError):
                if attempt == 11: raise
                import time; time.sleep(1 + attempt)
        return decode(path)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('--engine'); ap.add_argument('--voice')
    ap.add_argument('--rate'); ap.add_argument('--pitch'); ap.add_argument('--out', default='voice.wav')
    a = ap.parse_args()
    s = json.load(open(os.path.join(a.dir, 'script.json'), encoding='utf-8'))
    for k in ('engine', 'voice', 'rate', 'pitch'):
        if getattr(a, k): s[k] = getattr(a, k)
    eng = s.get('engine', 'kokoro')
    if a.voice and eng == 'kokoro' and '-' in a.voice: eng = 'edge'
    tts = EdgeTTS(s) if eng == 'edge' else KokoroTTS(s)
    pron = load_pron(); out = []; t = 0.0; timing = []; ew = []
    for l in s['lines']:
        x = tts.say(fix_pron(l['text'], pron))
        idx = np.where(np.abs(x) > 0.01)[0]; cut = max(0, idx[0] - 200); x = x[cut:idx[-1] + 800]   # trim silence
        ew.append([{'w': w.lower(), 's': round(t + a - cut / SR, 3), 'e': round(t + b - cut / SR, 3)} for w, a, b in getattr(tts, 'words', [])])
        gap = l.get('gap') or (0.55 if l['text'].endswith('.') else 0.2)
        dur = len(x) / SR; timing.append({'start': t, 'end': t + dur, 'next': t + dur + gap})
        out += [x, np.zeros(int(gap * SR), np.float32)]; t += dur + gap
    sf.write(os.path.join(a.dir, a.out), np.concatenate(out), SR)
    if a.out == 'voice.wav':
        json.dump(timing, open(os.path.join(a.dir, 'timing.json'), 'w'), indent=1)
        p = os.path.join(a.dir, 'edge_words.json')
        if all(ew): json.dump(ew, open(p, 'w'), indent=0)   # voice's own word timings
        elif os.path.exists(p): os.remove(p)                # stale: fall back to alignment
        try:
            import words; words.build(a.dir)                # -> words.json for exact caption timing
        except Exception as e:
            print('words.json not made (pip install pocketsphinx, then: python words.py', a.dir + '):', e)
    print(a.dir, eng, s.get('voice'), f'{t:.1f}s')

if __name__ == '__main__':
    main()
