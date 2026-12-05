import json, numpy as np, soundfile as sf
sr=44100
v,vsr=sf.read('voice.wav')
T=json.load(open('timing.json')); S=json.load(open('script.json'))
total=T[-1]['next']+2.6; n=int(total*sr); t=np.arange(n)/sr
rng=np.random.RandomState(0)
def lp(x,a):  # one-pole lowpass
    y=np.empty_like(x); acc=0.
    from scipy.signal import lfilter
    return lfilter([1-a],[1,-a],x)
# dark pad: Am - F - C - G, 4 bars cycle
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]; bar=4.0
pad=np.zeros(n)
for k in range(int(total/bar)+1):
    s0=int(k*bar*sr); s1=min(n,int((k+1)*bar*sr+sr)); 
    if s0>=n: break
    tt=np.arange(s1-s0)/sr; env=np.minimum(1,tt/1.2)*np.minimum(1,np.maximum(0,(bar+1-tt)/1.2))
    for m in chords[k%4]+[chords[k%4][0]-12]:
        f=440*2**((m-69)/12)
        for det in (-.15,.15): pad[s0:s1]+=env*np.sin(2*np.pi*f*(1+det/100)*tt+rng.rand()*6)*(.5 if m<50 else .25)
pad=lp(pad,.6)
# soft piano-ish plucks (one note per beat after 14s)
pl=np.zeros(n); notes=[69,72,76,72]
for b in range(int(total/1.0)):
    tb=b*1.0
    if tb<14.6 or tb>total-3: continue
    m=chords[int(tb/bar)%4][b%3]+12; f=440*2**((m-69)/12); s0=int(tb*sr); L=min(n-s0,int(2*sr)); tt=np.arange(L)/sr
    pl[s0:s0+L]+=np.exp(-tt*3)*(np.sin(2*np.pi*f*tt)+.3*np.sin(4*np.pi*f*tt))*.35
# sub drop + whoosh sfx
sfx=np.zeros(n)
def put(at,sig):
    s0=int(at*sr); L=min(n-s0,len(sig)); sfx[s0:s0+L]+=sig[:L]
for i,(l,tm) in enumerate(zip(S['lines'],T)):
    if i>0:
        L=int(.4*sr); tt=np.arange(L)/sr; w=lp(rng.randn(L),.92)*np.sin(np.pi*tt/.4)**2*.5; put(tm['start']-.15,w)
    if l['scene'] in('grid_gone','grid_gone2','phone_down','future','cta','bed'):
        L=int(1.6*sr); tt=np.arange(L)/sr; f=55*np.exp(-tt*1.5)+35; put(tm['start'],np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tt*2.2)*.9)
mus=pad*.10+pl*.08
# duck music under voice
vv=np.interp(t, np.arange(len(v))/vsr, v, right=0)
envv=lp(np.abs(vv),.9995); duck=1-.45*np.minimum(1,envv/ (envv.max()*.3+1e-9))
mix=vv*.95+mus*duck+sfx*.25
fade=np.minimum(1,t/.3)*np.minimum(1,(total-t)/1.2)
mix*=fade; mix/=np.abs(mix).max()*1.12
sf.write('mix.wav',np.stack([mix,mix],1),sr); print(total)
