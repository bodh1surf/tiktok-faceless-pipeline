"""Exact word timings for captions.

Usage:  python words.py <video_dir>        -> <video_dir>/words.json

words.json = one list per script line: [{"w": "pay", "s": 0.34, "e": 0.57}, ...]  (seconds in voice.wav)

Sources, best first:
  1. Edge voice word boundaries, saved by tts2.py while making the voice (edge_words.json).
  2. Offline forced alignment of voice.wav against the spoken text with pocketsphinx
     (pip install pocketsphinx; ships its own English model, no download, works in the cloud).

engine.py reads words.json and pops each caption word in on the frame its spoken word starts.
Caption words that are not said out loud (e.g. "$472,000" when the voice says "half a million")
are spread evenly between the nearest matched words.
"""
import json, os, re, sys
import numpy as np

SR = 24000
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()

def num_words(n):
    """1972 -> ['one', 'thousand', 'nine', 'hundred', 'seventy', 'two'] (good enough to match captions)."""
    if n < 20: return [ONES[n]]
    if n < 100: return [TENS[n // 10]] + (num_words(n % 10) if n % 10 else [])
    for v, name in ((10 ** 9, 'billion'), (10 ** 6, 'million'), (1000, 'thousand'), (100, 'hundred')):
        if n >= v: return num_words(n // v) + [name] + (num_words(n % v) if n % v else [])

def norm(w):
    return re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'")).strip("'")

def spoken_tokens(text):
    """Spoken text -> plain words the aligner can use (hyphens split, digits spelled out)."""
    out = []
    for w in re.sub(r'[-–—/]', ' ', text).split():
        n = norm(w.replace(',', ''))
        if not n: continue
        out += num_words(int(n)) if n.isdigit() and len(n) < 10 else [n]
    return out

# ---------- source 2: pocketsphinx forced alignment ----------
def align_line(dec, x, a, b, text):
    from scipy.signal import resample_poly
    a = max(0., a - .05); seg = x[int(a * SR):int((b + .05) * SR)]
    pcm = (np.clip(resample_poly(seg, 2, 3), -1, 1) * 32767).astype('<i2').tobytes()   # 24 kHz -> 16 kHz
    toks = [t for t in spoken_tokens(text) if dec.lookup_word(t)]
    dec.set_align_text(' '.join(toks)); dec.start_utt(); dec.process_raw(pcm, full_utt=True); dec.end_utt()
    res = []
    if not toks or dec.hyp() is None: return res   # alignment failed: engine falls back to even spread
    for s in dec.seg():
        w = re.sub(r'\(\d+\)$', '', s.word)
        if w.startswith('<') or w.startswith('['): continue
        res.append({'w': w, 's': round(a + s.start_frame / 100, 3), 'e': round(a + (s.end_frame + 1) / 100, 3)})
    return res

def align(d):
    import soundfile as sf
    from pocketsphinx import Decoder
    S = json.load(open(os.path.join(d, 'script.json'), encoding='utf-8')); T = json.load(open(os.path.join(d, 'timing.json')))
    x, sr = sf.read(os.path.join(d, 'voice.wav'), dtype='float32')
    if x.ndim > 1: x = x.mean(1)
    assert sr == SR, sr
    dec = Decoder(samprate=16000, bestpath=False, loglevel='FATAL')
    out = []
    for i, (l, t) in enumerate(zip(S['lines'], T)):
        r = align_line(dec, x, t['start'], t['end'], l['text'])
        if not r: r = align_line(dec, x, t['start'] - .2, t['end'] + .3, l['text'])   # retry with a wider window
        if not r: print(f'  line {i + 1}: could not align, captions spread evenly:', l['text'][:50])
        out.append(r)
    return out

def build(d):
    p = os.path.join(d, 'edge_words.json')
    words = json.load(open(p)) if os.path.exists(p) else align(d)
    json.dump(words, open(os.path.join(d, 'words.json'), 'w'), indent=0)
    src = 'edge' if os.path.exists(p) else 'pocketsphinx'
    print(d, 'words.json from', src, sum(map(len, words)), 'words')
    return words

# ---------- caption word -> time ----------
def caption_times(cap_words, spoken, start, end):
    """Time each caption word appears. cap_words: caption words (no * marks). spoken: this line's words.json entry."""
    n = len(cap_words); times = [None] * n
    if not spoken: return [start + i / max(1, n) * (end - start) * .7 for i in range(n)]
    sw = [norm(s['w']) for s in spoken]; j = 0
    for i, cw in enumerate(cap_words):
        c = norm(cw.replace(',', '').lstrip('$'))
        if not c: continue
        keys = [c] + ([num_words(int(c))[0]] if c.isdigit() and len(c) < 10 else []) + ([c[:-2]] if c.endswith("'s") else [])
        for k in range(j, len(sw)):   # in order only: captions never jump backwards
            if sw[k] in keys or (len(c) >= 5 and sw[k][:5] == c[:5]):
                times[i] = spoken[k]['s']; j = k + 1; break
    # unmatched words: spread evenly between the matched neighbours
    first, last = spoken[0]['s'], spoken[-1]['e']
    known = [(-1, first)] + [(i, t) for i, t in enumerate(times) if t is not None] + [(n, max(first, last - .25))]
    for (i0, t0), (i1, t1) in zip(known, known[1:]):
        for i in range(i0 + 1, i1):
            times[i] = t0 + (t1 - t0) * (i - i0) / (i1 - i0) if i0 >= 0 else t0 + (t1 - t0) * i / i1
    for i in range(1, n): times[i] = max(times[i], times[i - 1])
    return times

if __name__ == '__main__':
    for d in sys.argv[1:]: build(d)
