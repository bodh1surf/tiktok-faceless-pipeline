import subprocess,sys,json,numpy as np
SR=16000
def pcm(f,af):
    p=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-af',af,'-f','s16le','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.int16).astype(np.float32)/32768
def env(x,hop=160):
    n=len(x)//hop; x=x[:n*hop].reshape(n,hop); return 20*np.log10(np.sqrt((x**2).mean(1))+1e-6)
out={}
for f in sys.argv[1:]:
    v=env(pcm(f,'highpass=f=300,lowpass=f=3400'))  # 10ms frames
    hi=env(pcm(f,'highpass=f=5000'))
    v=v[:-300] if len(v)>600 else v  # drop end card
    # voice start: first frame within 15dB of 90th pct
    ref=np.percentile(v,90)
    start=next((i/100 for i,e in enumerate(v) if e>ref-15),None)
    # pauses: smoothed env below ref-14 for >=0.25s, between speech
    sm=np.convolve(v,np.ones(5)/5,'same')
    low=sm<ref-14
    pauses=[];c=0
    for i,l in enumerate(low):
        if l: c+=1
        else:
            if c>=25 and i-c>int(start*100 if start else 0): pauses.append(c/100)
            c=0
    # dynamic range of voice band: p90-p10 (low = music bed fills gaps)
    dr=float(np.percentile(v,90)-np.percentile(v,10))
    # sfx onsets in hi band: jumps >10dB within 30ms above local median
    h=hi[:len(v)]
    med=np.median(h)
    on=np.where((h[3:]-h[:-3]>10)&(h[3:]>med+6))[0]
    evs=[];last=-999
    for e in on:
        if e-last>25: evs.append(e)
        last=e
    dur=len(v)/100
    k=f.split('/')[-2][:14]+'/'+f.split('/')[-1][:14]
    out[k]=dict(voice_start_s=start,pauses_per_min=round(len(pauses)/dur*60,1),pause_median_s=round(float(np.median(pauses)),2) if pauses else None,pause_max_s=max(pauses) if pauses else None,voiceband_range_db=round(dr,1),hf_onsets_per_min=round(len(evs)/dur*60,1))
    print(k,out[k],flush=True)
json.dump(out,open('audio_out.json','w'),indent=1)
