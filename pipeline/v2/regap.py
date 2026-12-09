"""Re-time an existing voiceover with tighter gaps, no new TTS (quality-gap fix 7, 9 Dec 2026: ~180 wpm feel).

Usage: python regap.py <id> [--gap 0.2] [--punch 0.5]
Cuts <id>/voice.wav per line using timing.json, re-joins with new gaps (default 0.2 s; 0.5 s before and after a
"punch" line), shifts words.json / edge_words.json, rewrites timing.json and stores the new gaps in script.json.
Keeps the original as voice_orig.wav / timing_orig.json (first run only)."""
import json, os, shutil, sys, argparse
import numpy as np, soundfile as sf

ap = argparse.ArgumentParser(); ap.add_argument('d'); ap.add_argument('--gap', type=float, default=.2); ap.add_argument('--punch', type=float, default=.5)
a = ap.parse_args(); D = a.d
for f in ('voice.wav', 'timing.json'):
    o = f.replace('.', '_orig.')
    if not os.path.exists(f'{D}/{o}'): shutil.copy(f'{D}/{f}', f'{D}/{o}')
x, sr = sf.read(f'{D}/voice_orig.wav', dtype='float32')
T = json.load(open(f'{D}/timing_orig.json')); S = json.load(open(f'{D}/script.json')); L = S['lines']
gaps = []
for i, l in enumerate(L):
    nxt = L[i + 1] if i + 1 < len(L) else None
    gaps.append(a.punch if l.get('punch') or (nxt and nxt.get('punch')) else a.gap)
gaps[-1] = T[-1]['next'] - T[-1]['end']   # keep the tail
out, t, newT, shift = [], 0., [], []
for tm, g in zip(T, gaps):
    seg = x[int(tm['start'] * sr):int(tm['end'] * sr)]; dur = len(seg) / sr
    shift.append(t - tm['start']); newT.append({'start': t, 'end': t + dur, 'next': t + dur + g})
    out += [seg, np.zeros(int(g * sr), np.float32)]; t += dur + g
sf.write(f'{D}/voice.wav', np.concatenate(out), sr); json.dump(newT, open(f'{D}/timing.json', 'w'), indent=1)
for f in ('words.json', 'edge_words.json'):
    p = f'{D}/{f}'
    if not os.path.exists(p): continue
    o = p.replace('.json', '_orig.json')
    if not os.path.exists(o): shutil.copy(p, o)
    W = json.load(open(o))
    json.dump([[{**w, 's': round(w['s'] + sh, 3), 'e': round(w['e'] + sh, 3)} for w in wl] for wl, sh in zip(W, shift)], open(p, 'w'), indent=0)
for l, g in zip(L[:-1], gaps[:-1]): l['gap'] = g
json.dump(S, open(f'{D}/script.json', 'w'), indent=1, ensure_ascii=False)
w = sum(len(l['text'].split()) for l in L)
print(D, f'{T[-1]["end"]:.1f}s -> {newT[-1]["end"]:.1f}s', f'{w / newT[-1]["end"] * 60:.0f} wpm')
