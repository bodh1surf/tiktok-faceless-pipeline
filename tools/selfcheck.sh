#!/bin/bash
# One-command self-check of the measurable gates in reviews/STANDARDS.md (Reviewer owns the bar; keep these limits in step with it). Usage: tools/selfcheck.sh <upload.mp4> <words.json> [money]
V="$1"; W="$2"; KIND="${3:-growth}"; R=$(cd "$(dirname "$0")/.." && pwd)
python3 - "$V" "$W" "$KIND" <<'PY'
import json,subprocess,sys,re,os,numpy as np
v,wj,kind=sys.argv[1:4]
def ok(c,name,msg): print(('PASS' if c else 'FAIL'),name,msg); return c
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=width,height,r_frame_rate,codec_name:format=duration,size','-of','json',v],capture_output=True,text=True).stdout)
vs=[s for s in pr['streams'] if s.get('width')][0]; dur=float(pr['format']['duration']); mb=int(pr['format']['size'])/1e6
VERT=vs['height']>vs['width']
ok((vs['width'],vs['height']) in((1920,1080),(1080,1920)) and vs['r_frame_rate'] in('60/1','60000/1001') and mb<float(os.environ.get('MAXMB',10)),'M1',f"{vs['width']}x{vs['height']} {vs['r_frame_rate']} {mb:.1f}MB")
e=subprocess.run(['ffmpeg','-nostats','-i',v,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]); tp=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1])
ok(abs(I+15)<=0.5 and tp<=-1.5,'M2',f'{I} LUFS, TP {tp}')
Wd=json.load(open(wj)); Wd=[x for g in Wd for x in g] if isinstance(Wd[0],list) else Wd
ok(Wd[0]['s']<=0.2,'M3',f"first word {Wd[0]['s']:.2f}s")
sd=subprocess.run(['ffmpeg','-nostats','-i',v,'-af','silencedetect=n=-40dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',sd)]; se=[float(x) for x in re.findall(r'silence_end: (-?[\d.]+)',sd)]
tail=dur-ss[-1] if ss and (len(ss)>len(se) or se[-1]>=dur-0.05) else 0.0
ok(tail<=1.0,'M4',f"tail {tail:.2f}s after last sound")
p=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf','fps=10,scale='+('180:320' if VERT else '320:180')+',format=gray','-f','rawvideo','-'],capture_output=True).stdout
fr=np.frombuffer(p,np.uint8).reshape(-1,*((320,180) if VERT else (180,320))).astype(np.int16); st=np.abs(np.diff(fr,axis=0)).mean((1,2))<0.6
runs=[];i=0
while i<len(st):
  if st[i]:
    j=i
    while j<len(st) and st[j]: j+=1
    if j-i>8: runs.append(f'{i/10:.1f}s+{(j-i)/10:.1f}')
    i=j
  else: i+=1
ok(not runs and st.mean()<0.10,'M5',f'still {st.mean():.2f}, holds>0.8s {runs or "none"}')
p=subprocess.run(['ffmpeg','-loglevel','error','-i',v,'-vf','fps=20,crop='+('1080:420:0:0,scale=108:42' if VERT else '1920:150:0:0,scale=480:38')+',format=gray','-f','rawvideo','-'],capture_output=True).stdout
mx=np.frombuffer(p,np.uint8).reshape(-1,42*108 if VERT else 38*480).max(1)
bl=[i/20 for i,m in enumerate(mx) if m<120 and any(x['s']-0.05<=i/20<=x['e'] for x in Wd)]
gaps=[];
for t in bl:
  if gaps and t-gaps[-1][1]<=0.06: gaps[-1][1]=t
  else: gaps.append([t,t])
big=[g for g in gaps if g[1]-g[0]>=0.1]
ok(not big,'M6',f'caption blanks >0.1s {big or "none"}')
ps=[(Wd[k+1]['s']-Wd[k]['e'],round(Wd[k]['e'],1)) for k in range(len(Wd)-1)]; lp=[x for x in ps if x[0]>0.6]
ok(len(lp)<=1,'M7',f'pauses>0.6s {lp or "none"} (1 allowed before punch)')
lo,hi=(61,999) if kind=='money' else (20,55)
ok(lo<=dur<=hi,'M8',f'{dur:.1f}s ({kind} {lo}-{hi})')
PY
# M9 (WARN, judged by Reviewer): near-empty spans = YOU alone or YOU + a thin pill/outline for >=0.5 s. Look at every listed span; fill it or have a reason.
python3 "$R/reviews/tools/emptyscan.py" "$V" 300 | sed 's/^RUNS \[\]$/WARN M9 near-empty spans: none/; s/^RUNS /WARN M9 near-empty spans (check frames): /'
# M10 (gate): first two seconds, incl. an object on screen at frame 0. M11 (gate): layout (missing symbols, cut edges, caption band, heads, overlaps).
SJ="$(dirname "$W")/script.json"; ID="$(basename "$(dirname "$W")")"
python3 "$R/reviews/tools/first2s.py" "$V" "$W" "$SJ" | sed 's/^PASS /PASS M10 /; s/^FAIL /FAIL M10 /; /^FIRST-2S/d'
if [ -f "$R/pipeline/motiv/$ID.py" ] || [ -f "$R/pipeline/bold/scenes_$ID.py" ]; then python3 "$R/tools/layoutcheck.py" "$ID" | sed 's/^FAIL /FAIL M11 /; s/^LAYOUT [^:]*: PASS/PASS M11 layout/; /^LAYOUT/d'; fi
