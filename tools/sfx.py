"""Our own sound effects (made from maths, so no licence and no TikTok sound clash). Baked quietly under the voice; music still goes on in Studio.
  python3 tools/sfx.py list /tmp/sfx            writes every effect as a wav, to listen to
  python3 tools/sfx.py mix pipeline/v2/bt07     voice.wav + effects -> voice_sfx.wav (both engines use it automatically when it exists)
Cues: script.json "sfx": [{"line": 0, "word": "sixties", "s": "thud"}, {"line": 3, "s": "whoosh"}, ...]  ("word" missing = start of the line; "db" optional).
No "sfx" key = a soft whoosh on each picture change and a pop, thud or tick on each *starred* caption word: good enough for most videos. Keep it to one effect per 2-3 s: they mark what lands on screen, they are not decoration."""
import json, os, re, sys, wave
import numpy as np
SR = 48000; rng = np.random.default_rng(7)
def T(d): return np.arange(int(SR * d)) / SR
def band(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); F *= 1 / (1 + (f / hi) ** 6) * (1 - 1 / (1 + (f / lo) ** 6)); return np.fft.irfft(F, len(x))
def whoosh(d=.34):
    t = T(d); n = rng.normal(0, 1, len(t)); u = t / d; return (band(n, 250, 900) * (1 - u) + band(n, 700, 3200) * u) * np.sin(np.pi * u) ** 2
def pop(): t = T(.09); return np.sin(2 * np.pi * (420 * t + 2600 * t ** 2)) * np.exp(-t * 45)
def thud(): t = T(.45); return np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 28)))) * np.exp(-t * 9) + .25 * band(rng.normal(0, 1, len(t)), 60, 500) * np.exp(-t * 40)
def tick(): t = T(.04); return band(rng.normal(0, 1, len(t)), 1800, 6000) * np.exp(-t * 160) + .4 * np.sin(2 * np.pi * 2100 * t) * np.exp(-t * 130)
def ding(): t = T(.9); return sum(a * np.sin(2 * np.pi * f * t) for f, a in ((1318, 1), (2637, .35), (3951, .12))) * np.exp(-t * 6)
def coin(): t = T(.5); a = np.sin(2 * np.pi * 988 * t) * (t < .08); b = np.sin(2 * np.pi * 1319 * t) * (t >= .08); return (a + b) * np.exp(-np.maximum(t - .08, 0) * 9)
def riser(d=1.2): t = T(d); u = t / d; return band(rng.normal(0, 1, len(t)), 400, 4000) * u ** 3 + .5 * np.sin(2 * np.pi * (110 * t + 160 * t ** 2 / d)) * u ** 2
def crack(): t = T(.3); return band(rng.normal(0, 1, len(t)), 900, 7000) * (np.exp(-t * 60) + .6 * np.exp(-np.abs(t - .07) * 120) + .4 * np.exp(-np.abs(t - .13) * 140))
def scratch(): t = T(.28); return band(rng.normal(0, 1, len(t)), 1500, 5000) * np.abs(np.sin(2 * np.pi * 9 * t)) * np.exp(-t * 4)      # pen / cross-out
FX = {f.__name__: f for f in (whoosh, pop, thud, tick, ding, coin, riser, crack, scratch)}
def fx(n):
    x = FX[n](); k = int(.003 * SR); x[:k] *= np.linspace(0, 1, k); k = int(.012 * SR); x[-k:] *= np.linspace(1, 0, k); return x / np.abs(x).max()
def save(p, x, sr=SR):
    with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
def load(p):
    import soundfile as sf; x, sr = sf.read(p, dtype='float64'); x = x if x.ndim == 1 else x.mean(1)
    if sr != SR: from scipy.signal import resample_poly; from math import gcd; g = gcd(SR, sr); x = resample_poly(x, SR // g, sr // g)
    return x
def cues(d):
    c = json.load(open(f'{d}/script.json', encoding='utf-8')); W = json.load(open(f'{d}/words.json')); key = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
    L = c.get('sfx'); out = []
    if L is None:      # no cues written: a soft whoosh on each picture change, and a sound on each *starred* caption word
        L = [{'line': i, 's': 'whoosh', 'db': -25} for i in range(1, len(W))]; n = 0
        for i, l in enumerate(c['lines']):
            hit = [key(k) for k in re.findall(r'\*([^*]+)\*', l.get('caps', ''))]; hit = [k for k in hit if any(key(x['w']).startswith(k) for x in W[i])]
            if hit: L.append({'line': i, 's': 'ding' if l.get('punch') else ('pop', 'thud', 'pop', 'tick')[n % 4], 'word': hit[0]}); n += 1
    for q in L:
        w = W[q['line']]; at = w[0]['s'] - .12
        if q.get('word'):
            h = [x['s'] for x in w if key(x['w']).startswith(key(q['word']))]
            if not h: sys.exit(f"sfx: line {q['line']} has no word \"{q['word']}\"")
            at = h[0]
        if q['s'] not in FX: sys.exit(f"sfx: no effect \"{q['s']}\" (have {', '.join(FX)})")
        if q['s'] == 'riser': at -= 1.2
        out.append((max(at, 0), q['s'], q.get('db', -18)))
    return sorted(out)
def mix(d):
    v = load(f'{d}/voice.wav'); act = np.abs(v)[np.abs(v) > .02]; ref = np.sqrt((act ** 2).mean()) * 3.5 if len(act) else .5; C = cues(d); n0 = len(v)
    for at, s, db in C:
        x = fx(s) * ref * 10 ** (db / 20); i = int(at * SR); m = min(len(x), n0 - i)
        if m > 0: v[i:i + m] += x[:m]
    pk = np.abs(v).max(); save(f'{d}/voice_sfx.wav', v / pk * .98 if pk > .98 else v); print(f'wrote {d}/voice_sfx.wav, {len(C)} effects:', ', '.join(f'{s}@{a:.1f}' for a, s, _ in C))
if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    if sys.argv[1] == 'list': os.makedirs(sys.argv[2], exist_ok=True); [save(f'{sys.argv[2]}/{n}.wav', fx(n) * .7) for n in FX]; print(', '.join(FX))
    else: mix(sys.argv[2].rstrip('/'))
