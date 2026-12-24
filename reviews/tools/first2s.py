"""First-2-seconds gate: python3 first2s.py VIDEO words.json [script.json]
Hook phrase = first caption chunk (caps up to the first |) of line 1; it must be fully spoken by 1.5 s."""
import json,subprocess,sys,numpy as np
v,wj=sys.argv[1],sys.argv[2]
W=json.load(open(wj));W=[x for g in W for x in g] if isinstance(W[0],list) else W
def frames(n,vf):
    p=subprocess.run(['ffmpeg','-loglevel','error','-i',v,'-frames:v',str(n),'-vf',vf+',format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8)
pr=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','json',v],capture_output=True,text=True).stdout)['streams'][0]
VERT=pr['height']>pr['width']; BOLD=False
try: BOLD='aspect' in json.load(open(sys.argv[3] if len(sys.argv)>3 else wj.replace('words.json','script.json')))
except Exception: pass
sw,sh=(270,480) if VERT else (480,270)
cap=frames(1,'crop=iw:ih*'+('0.22' if VERT else '0.139')+':0:0,scale=960:-2')
f=frames(2,f'scale={sw}:{sh}').reshape(2,sh,sw).astype(int)
def tension():
    """lit pixels at frame 0 that are neither YOU (cyan) nor the caption nor a floor line: the object that makes people stop."""
    p=subprocess.run(['ffmpeg','-loglevel','error','-i',v,'-frames:v','1','-vf',f'scale={sw}:{sh}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(p,np.uint8).reshape(sh,sw,3).astype(int); top=.25 if VERT else .28 if BOLD else .17
    a=a[int(sh*top):int(sh*(.95 if BOLD else .75))]; r,g,b=a[...,0],a[...,1],a[...,2]; lit=a.max(-1)>90
    you=(g>150)&(b>150)&(r<g-50); c=np.where(you.sum(0)>3)[0]
    if len(c) and c.max()-c.min()<sw*.3: lit[:,max(c.min()-14,0):c.max()+15]=False
    lit[lit.mean(1)>.3]=False
    return int(lit.sum())
obj=tension()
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
     ('object beside YOU at frame 0 (>=60 px at 480 wide)',obj>=60,obj),
     ('voice starts <=0.10 s',first<=0.10,round(first,2)),
     (f'hook phrase ({n} words) spoken by 1.5 s',end<=1.5,round(end,2))]
ok=all(r[1] for r in res)
for n,p,val in res: print(('PASS ' if p else 'FAIL ')+n+f'  [{val}]')
print('FIRST-2S:', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
