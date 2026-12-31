"""Compact spec -> pipeline/v2/<id>/script.json for the data-driven look (pipeline/bold/scenes_auto.py).
  python3 tools/mkauto.py production/auto/<id>.json [...]    then queue the voice (production/voice-queue.md) and render with module scenes_auto.
Spec: {id,title,series,part,sound,backup,caption,facts,cover?, lines:[{text, sc:{place,who,who2,verb,obj,kw,big,at,col,lay,count,size}, gap?, punch?}]}
The caption chunks are made from the spoken text (3 words per caption); the word in sc.at (prefix match) gets the accent colour."""
import json, sys, re, os, pathlib
os.chdir(pathlib.Path(__file__).resolve().parent.parent)
for f in sys.argv[1:]:
    d = json.load(open(f)); lines = []
    for l in d['lines']:
        ws = l['text'].split(); at = (l.get('sc') or {}).get('at'); chunks = []; cur = []
        for w in ws:
            cur.append(w.upper().replace('*', ''))
            if len(cur) >= 3 or re.search(r'[.,?!:;]$', w) and len(cur) >= 2: chunks.append(cur); cur = []
        if cur:
            if chunks and len(cur) == 1: chunks[-1] += cur
            else: chunks.append(cur)
        caps = '|'.join(' '.join(('*' + w + '*' if at and w.lower().strip('.,?!:;').startswith(at.lower()) else w) for w in c) for c in chunks)
        lines.append({'text': l['text'], 'caps': caps, 'gap': l.get('gap', .3), **({'punch': True} if l.get('punch') else {}), 'sc': l.get('sc', {})})
    out = {'id': d['id'], 'title': d['title'], 'series': d['series'], 'part': d['part'], 'series_tag': f"{d['series'].upper()} {d['part']}", 'hooks': d.get('hooks', [d['lines'][0]['text']]),
           'engine': 'edge', 'voice': 'en-US-AndrewMultilingualNeural', 'rate': d.get('rate', '+14%'), 'pitch': '+0Hz', 'volume': '-12 dB', 'sound': d['sound'], 'backup': d.get('backup', 'Time (Hans Zimmer)'),
           'caption': d['caption'], 'facts': d['facts'], 'lines': lines, 'look': 'auto', **({'cover': d['cover']} if d.get('cover') else {})}
    os.makedirs(f"pipeline/v2/{d['id']}", exist_ok=True); json.dump(out, open(f"pipeline/v2/{d['id']}/script.json", 'w'), indent=1, ensure_ascii=False); print('wrote', d['id'])
