import subprocess,sys,json,numpy as np
def load(f,w,h):
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps=1,scale={w}:{h},format=gray','-f','rawvideo','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,h,w)
out={}
for f in sys.argv[1:]:
    W,H=640,360
    fr=load(f,W,H)[:-3]
    heights=[];lines=[];widths=[];glow=[];strokes=[]
    for im in fr:
        b=im>200
        for band,(a,z) in (('top',(0,int(H*.32))),('bot',(int(H*.62),H))):
            rows=b[a:z].mean(1)>0.02
            # runs
            runs=[];c=0
            for r in list(rows)+[False]:
                if r: c+=1
                elif c: runs.append(c); c=0
            runs=[r for r in runs if 6<=r<=90]
            if runs:
                heights.append(max(runs)/H*100); lines.append(len(runs))
                cols=b[a:z].any(0); idx=np.where(cols)[0]; widths.append((idx[-1]-idx[0])/W*100)
        # glow: mid-grey halo pixels relative to bright pixels
        nb=b.sum()
        if nb>50: glow.append(((im>50)&(im<170)).sum()/nb)
        mid=im[int(H*.35):int(H*.62)]>150
        for row in mid[::4]:
            r=np.diff(np.concatenate([[0],row.astype(int),[0]])); s=np.where(r==1)[0]; e=np.where(r==-1)[0]
            strokes+= [x for x in (e-s) if 1<=x<=12]
    k=f.split('/')[-1][:12]
    out[k]=dict(caption_line_height_pct=round(float(np.median(heights)),1) if heights else None,caption_line_height_max_pct=round(float(np.percentile(heights,90)),1) if heights else None,lines_median=float(np.median(lines)) if lines else None,caption_width_pct=round(float(np.median(widths)),0) if widths else None,glow_ratio=round(float(np.median(glow)),2) if glow else None,stroke_px_at_1080p=round(float(np.median(strokes))*3,1) if strokes else None)
    print(k,out[k],flush=True)
json.dump(out,open('typo_out.json','w'),indent=1)
