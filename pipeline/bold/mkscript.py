"""Make pipeline/v2/<id>/script.json from production/bolder-test/<id>.json (+ optional caps overrides in pipeline/bold/caps_<id>.json
{"0": "CAPS|CHUNKS *KEY* $420,000=5"}  token "X=N" shows X while N spoken words go by, "_" = space in X)."""
import json, os, re, sys
NUMW = {'hundred','thousand','million','billion','percent','dollars','days','weeks','years','one','two','three','four','five','six','seven','eight','nine','ten','twelve','fifty','sixty','eighty','free','never','nobody','nothing','everything','only','broke','rich','late','early','gone'}
def auto_caps(text):
    toks = text.upper().replace('—', ' ').split(); out = []; ch = []
    def flush():
        nonlocal ch
        if not ch: return
        k = next((j for j, w in enumerate(ch) if w.strip('.,!?').lower() in NUMW), None)
        if k is None and max(len(w) for w in ch) >= 6: k = max(range(len(ch)), key=lambda j: len(ch[j]))
        if k is not None: ch[k] = '*' + ch[k] + '*'
        out.append(' '.join(ch)); ch = []
    for i, t in enumerate(toks):
        ch.append(t); end = t[-1] in '.,!?:;'
        if len(ch) >= 3 or sum(len(w) for w in ch) >= 15 or (end and len(ch) >= 2) or (end and len(ch) == 1 and len(t) > 5): flush()
    flush()
    # merge a lone trailing 1-word chunk into previous if short
    if len(out) > 1 and ' ' not in out[-1].strip('*') and len(out[-1]) < 8 and len(out[-2].split()) < 3: out[-2] += ' ' + out.pop()
    return '|'.join(out)
vid = sys.argv[1]; voice = sys.argv[2] if len(sys.argv) > 2 else 'en-US-AvaMultilingualNeural'
d = json.load(open(f'production/bolder-test/{vid}.json', encoding='utf-8'))
ov = json.load(open(f'pipeline/bold/caps_{vid}.json')) if os.path.exists(f'pipeline/bold/caps_{vid}.json') else {}
for i, l in enumerate(d['lines']):
    l['caps'] = ov.get(str(i)) or auto_caps(l['text']); l['gap'] = 0.45 if l.get('punch') else 0.22
d['voice'] = voice; d['aspect'] = d.get('orientation', '16:9'); d['look'] = 'bold'
d['rate'] = {'money': '+3%'}.get(d.get('type'), '+6%'); d['pitch'] = '+0Hz'
os.makedirs(f'pipeline/v2/{vid}', exist_ok=True); json.dump(d, open(f'pipeline/v2/{vid}/script.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(vid, len(d['lines']), 'lines')
