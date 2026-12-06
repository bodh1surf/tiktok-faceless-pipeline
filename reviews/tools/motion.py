import subprocess,sys,json,numpy as np
def load(f,fps,w,h):
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps={fps},scale={w}:{h},hqdn3d=8:8:6:6,format=gray','-f','rawvideo','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,h,w).astype(np.int16)
def runs(mask):
    out=[];c=0;v=None
    for m in mask:
        if m==v: c+=1
        else:
            if v is not None: out.append((v,c))
            v=m;c=1
    out.append((v,c));return out
res={}
for f in sys.argv[1:]:
    probe=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f]).decode().split(',')
    W0,H0=int(probe[0]),int(probe[1]); vert=H0>W0
    w,h=(180,320) if vert else (320,180)
    fr=load(f,10,w,h)
    n=len(fr)
    # drop tiktok end card: last frames, detect by mean ~ (dark navy) & stop at last 3s
    pass
    d=np.abs(np.diff(fr,axis=0)).mean((1,2))
    # hold = runs with d<0.6
    still=d<0.6
    holds=[c/10 for v,c in runs(still) if v]
    moves=[c/10 for v,c in runs(still) if not v]
    # caption band: top 30% vs bottom 35%
    top=fr[:,:int(h*.3)]; bot=fr[:,int(h*.62):]
    tb=(top>200).mean(); bb=(bot>200).mean()
    band=top if tb>=bb else bot
    bright=(band>200).mean((1,2))
    first_text=next((i/10 for i,b in enumerate(bright) if b>0.004),None)
    bd=np.abs(np.diff((band>180).astype(np.int16),axis=0)).mean((1,2))
    ev=np.where(bd>0.012)[0]
    # merge events within 0.3s
    evs=[];last=-99
    for e in ev:
        if e-last>3: evs.append(e)
        last=e
    gaps=np.diff(evs)/10 if len(evs)>1 else []
    res[f.split('/')[-1][:3]]=dict(vertical=vert,frame0_brightness=round(float(fr[0].mean()),1),frame0_has_bright=bool((fr[0]>200).mean()>0.002),first_caption_s=first_text,caption_band='top' if tb>=bb else 'bottom',caption_changes_per_min=round(len(evs)/(len(fr)/600),1),caption_gap_median_s=round(float(np.median(gaps)),2) if len(gaps) else None,hold_median_s=round(float(np.median(holds)),2) if holds else 0,hold_max_s=max(holds) if holds else 0,move_median_s=round(float(np.median(moves)),2) if moves else 0,still_share=round(float(still.mean()),2))
    print(json.dumps({list(res)[-1]:res[list(res)[-1]]}),flush=True)
json.dump(res,open(sys.argv[-1].rsplit('/',1)[0]+'/../../../reviews/data/motion.json','w'),indent=1) if 0 else None
