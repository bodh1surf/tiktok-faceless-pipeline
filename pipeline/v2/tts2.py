import sys; D=sys.argv[1]
import json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
s=json.load(open(D+'/script.json')); k=Kokoro('kokoro.onnx','kv.bin')
sr=24000; out=[]; t=0.0; timing=[]
for i,l in enumerate(s['lines']):
    a,sr=k.create(l['text'],voice=s['voice'],speed=s['speed'],lang='en-us')
    # trim silence
    idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-200):idx[-1]+800]
    gap=0.55 if l['text'].endswith('.') else 0.2
    if l.get('gap'): gap=l['gap']
    dur=len(a)/sr; timing.append({'start':t,'end':t+dur,'next':t+dur+gap})
    out.append(a); out.append(np.zeros(int(gap*sr),dtype=a.dtype)); t+=dur+gap
sf.write(D+'/voice.wav',np.concatenate(out),sr)
json.dump(timing,open(D+'/timing.json','w'),indent=1); print('total',t)
