# Lists still holds >= 1.2 s (timestamps) using the same 10 fps diff as research/deep-dive/tools/timing.py (no denoise).
import subprocess,sys,numpy as np
for f in sys.argv[1:]:
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf','fps=10,scale=320:180,format=gray','-f','rawvideo','-'],capture_output=True)
    fr=np.frombuffer(p.stdout,np.uint8).reshape(-1,180,320).astype(np.int16)
    d=np.abs(np.diff(fr,axis=0)).mean((1,2)); still=d<0.6
    out=[];i=0
    while i<len(still):
        if still[i]:
            j=i
            while j<len(still) and still[j]: j+=1
            if (j-i)>=12: out.append(f"{i/10:.1f}-{j/10:.1f}s ({(j-i)/10:.1f}s)")
            i=j
        else: i+=1
    print(f.split('/')[-1][:3],'still_share=%.2f'%still.mean(),'holds>=1.2s:',', '.join(out) or 'none')
