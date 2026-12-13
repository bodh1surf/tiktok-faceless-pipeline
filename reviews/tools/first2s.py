"""First-2-seconds gate: python3 first2s.py VIDEO words.json [script.json]
Hook phrase = first caption chunk (caps up to the first |) of line 1; it must be fully spoken by 1.5 s."""
import json,subprocess,sys,numpy as np
v,wj=sys.argv[1],sys.argv[2]
W=json.load(open(wj));W=[x for g in W for x in g] if isinstance(W[0],list) else W
def frames(n,vf):
    p=subprocess.run(['ffmpeg','-loglevel','error','-i',v,'-frames:v',str(n),'-vf',vf+',format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8)
cap=frames(1,'crop=1920:150:0:0').reshape(150,1920)
f=frames(2,'scale=480:270').reshape(2,270,480).astype(int)
mot=np.abs(f[1]-f[0]).mean()
first=W[0]['s']
# first line end: first gap >=0.25s or punctuation
import os
sj=sys.argv[3] if len(sys.argv)>3 else os.path.join(os.path.dirname(wj),'script.json')
try:
    L=json.load(open(sj))['lines'][0]; n=len(L.get('caps',L['text']).split('|')[0].split())
except Exception: n=5
end=W[min(n,len(W))-1]['e']
res=[('caption at frame 0 (max>=200)',cap.max()>=200,int(cap.max())),
     ('motion frame0->1 (>0.05)',mot>0.05,round(mot,3)),
     ('voice starts <=0.10 s',first<=0.10,round(first,2)),
     (f'hook phrase ({n} words) spoken by 1.5 s',end<=1.5,round(end,2))]
ok=all(r[1] for r in res)
for n,p,val in res: print(('PASS ' if p else 'FAIL ')+n+f'  [{val}]')
print('FIRST-2S:', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
