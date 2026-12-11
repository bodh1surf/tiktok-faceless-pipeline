import json,subprocess,sys,numpy as np
v,wj=sys.argv[1],sys.argv[2]
W=json.load(open(wj));W=[x for g in W for x in g] if isinstance(W[0],list) else W
p=subprocess.run(['ffmpeg','-loglevel','error','-i',v,'-vf','fps=20,crop=1920:150:0:0,scale=480:38,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(p,np.uint8).reshape(-1,38,480);mx=a.reshape(len(a),-1).max(1)
bad=[]
for i,m in enumerate(mx):
  t=i/20
  if m<120 and any(x['s']-0.05<=t<=x['e'] for x in W): bad.append(round(t,2))
# group
g=[];
for t in bad:
  if g and t-g[-1][1]<=0.06: g[-1][1]=t
  else: g.append([t,t])
print(sys.argv[1].split('/')[-1],[(a,b) for a,b in g])
