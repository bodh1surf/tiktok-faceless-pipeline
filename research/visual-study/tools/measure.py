import subprocess, sys, json, numpy as np, colorsys
def frames(f, fps=5, w=256):
    h = int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',f]).decode().split(',')[1]) if False else None
    p = subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps={fps},scale={w}:144','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    a = np.frombuffer(p.stdout,np.uint8)
    return a.reshape(-1,144,w,3).astype(np.float32)
res={}
for f in sys.argv[1:]:
    name=f.split('/')[-1][:12]
    fr=frames(f)
    lum=fr.mean(3)
    black=(lum<20).mean()
    d=np.abs(np.diff(lum,axis=0)).mean((1,2))
    cuts=int((d>40).sum())
    motion=float(np.median(d))
    changes=float((d>2).mean())
    # hue histogram of saturated bright pixels
    px=fr[::3].reshape(-1,3)/255
    mx=px.max(1); mn=px.min(1); s=(mx-mn)/(mx+1e-6)
    bright=px[mx>0.35]
    sat=px[(mx>0.35)&(s>0.35)]
    satfrac=len(sat)/max(1,len(bright))
    hues={}
    if len(sat):
        r,g,b=sat[:,0],sat[:,1],sat[:,2]; mx2=sat.max(1); mn2=sat.min(1); dd=mx2-mn2+1e-9
        hh=np.where(mx2==r,((g-b)/dd)%6,np.where(mx2==g,(b-r)/dd+2,(r-g)/dd+4))*60
        bins={'red':(345,15),'orange':(15,40),'gold/yellow':(40,65),'green':(65,170),'cyan':(170,200),'blue':(200,255),'purple':(255,300),'pink':(300,345)}
        for k,(a,b) in bins.items():
            m=((hh>=a)|(hh<b)) if a>b else ((hh>=a)&(hh<b))
            hues[k]=round(float(m.mean()),2)
    # where is bright content (text) vertically: rows with high-contrast pixels
    rows=(lum>200).mean((0,2))
    thirds=[float(rows[:48].sum()),float(rows[48:96].sum()),float(rows[96:].sum())]
    tot=sum(thirds)+1e-6
    res[name]=dict(black_frac=round(float(black),2),hard_cuts=cuts,cuts_per_min=round(cuts/(len(fr)/5/60),1),median_motion=round(motion,2),frac_frames_changing=round(changes,2),coloured_share_of_bright=round(satfrac,2),hues={k:v for k,v in sorted(hues.items(),key=lambda x:-x[1]) if v>=0.05},white_by_third=[round(t/tot,2) for t in thirds])
    print(name,json.dumps(res[name]),flush=True)
json.dump(res,open('visual_measurements.json','w'),indent=1)
