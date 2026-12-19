import sys,subprocess,numpy as np
# emptyscan: lit pixels in the scene band that are not YOU (YOU columns, ground line, caption band excluded), 10 fps. Spans >=0.5 s under the threshold are printed. Calibrated 19 Dec on m27-m32 r1 denials (caught all) and approvals (thin line-art can flag: check by eye).
V=sys.argv[1]; fps=10; W,H=480,270
p=subprocess.run(['ffmpeg','-v','error','-i',V,'-vf',f'fps={fps},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
a=np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3).astype(int)
sc=a[:,int(H*0.17):int(H*0.95)]
r,g,b=sc[...,0],sc[...,1],sc[...,2]
mx=np.maximum(np.maximum(r,g),b)
lit=mx>90
you=(g>150)&(b>150)&(r<g-50)
out=[]
for i in range(len(sc)):
    L=lit[i].copy()
    cols=np.where(you[i].sum(0)>3)[0]
    if len(cols):
        # YOU = largest cyan run: blank its columns +-12
        L[:,max(cols.min()-12,0):cols.max()+13]=False if (cols.max()-cols.min())<120 else L[:,max(cols.min()-12,0):cols.max()+13]
    rows=L.mean(1)>0.3; L[rows]=False
    out.append(int(L.sum()))
pass
TH=int(sys.argv[2]) if len(sys.argv)>2 else 300
runs=[];s=None
for t,x in enumerate(out+[10**9]):
    if x<TH and s is None:s=t
    if x>=TH and s is not None:
        if t-s>=5:runs.append((s/fps,t/fps))
        s=None
print('RUNS', runs)
