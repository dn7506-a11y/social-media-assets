# Original 30 s track, B minor, 100 BPM, synced to the Thursday quick-commerce animated Reel (script version).
import numpy as np, wave, sys
sr=44100; dur=38.6; n=int(sr*dur); t=np.arange(n)/sr
rng=np.random.default_rng(103)
def note(m): return 440.0*2**((m-69)/12)
def env(L,a=0.005,dec=6.0): tt=np.arange(L)/sr; return np.minimum(tt/a,1)*np.exp(-tt*dec)
def place(buf,sig,start,gain=1.0):
    i=int(round(start*sr)); L=len(sig); j=min(n,i+L)
    if i<n: buf[i:j]+=gain*sig[:j-i]
beat=0.6; bar=2.4
prog=[[59,62,66],[55,59,62],[50,54,57],[57,61,64]]   # Bm G D A
music=np.zeros(n); drums=np.zeros(n); fx=np.zeros(n)
for b in range(17):
    ch=prog[b%4]; L=int(bar*sr); tt=np.arange(L)/sr
    pad=sum(np.sin(2*np.pi*note(m)*tt)+0.3*np.sin(2*np.pi*note(m+12)*tt+0.5) for m in ch)/3
    e=np.minimum(tt/0.3,1)*np.minimum((bar-tt)/0.3,1)
    place(music,pad*e,b*bar,0.06 if b<3 else 0.05)
    if b>=3:
        bl=int(0.5*sr); bt=np.arange(bl)/sr
        bs=np.sin(2*np.pi*note(ch[0]-12)*bt)+0.4*np.sin(2*np.pi*note(ch[0])*bt)
        for k in range(4): place(music,bs*env(bl,0.004,5),b*bar+k*beat,0.17)
motif=[(0,78),(0.6,81),(0.9,83),(1.2,86),(1.8,83),(2.1,81)]
def pluck(m,Ld=0.4):
    L=int(Ld*sr); tt=np.arange(L)/sr; f=note(m)
    return (np.sin(2*np.pi*f*tt)+0.35*np.sin(2*np.pi*3*f*tt)+0.12*np.sin(2*np.pi*6*f*tt))*env(L,0.002,9)
for b in [1,2,4,5,6,7,8,9,10,11,12,13,14,15]:
    for dt,m in motif: place(music,pluck(m),b*bar+dt,0.09)
def kick():
    L=int(0.25*sr); tt=np.arange(L)/sr; return np.sin(2*np.pi*np.cumsum(50+120*np.exp(-tt*30))/sr)*np.exp(-tt*14)
def snare():
    L=int(0.18*sr); return rng.standard_normal(L)*env(L,0.001,22)
def hat(): L=int(0.04*sr); return rng.standard_normal(L)*env(L,0.0005,80)
nb=int(dur/beat)
for k in range(nb):
    s=k*beat
    if s<12.6: 
        if k%2==0: place(drums,kick(),s,0.18)
        place(drums,hat(),s+0.3,0.02)
    elif s<37.4:
        place(drums,kick(),s,0.38); place(drums,hat(),s+0.3,0.045)
        if k%2==1: place(drums,snare(),s,0.12)
L=int(0.8*sr); tt=np.arange(L)/sr
place(fx,np.sin(2*np.pi*np.cumsum(40+90*np.exp(-tt*12))/sr)*np.exp(-tt*4),0.0,0.35)          # opening hit (stamp)
place(fx,np.sin(2*np.pi*np.cumsum(40+90*np.exp(-tt*12))/sr)*np.exp(-tt*4),0.85,0.25)          # stamp lands
L=int(1.6*sr); tt=np.arange(L)/sr; r=rng.standard_normal(L)*(tt/1.6)**2
place(fx,r,11.2,0.10)                                                                         # riser into the math
L=int(1.2*sr); tt=np.arange(L)/sr
place(fx,np.sin(2*np.pi*np.cumsum(35+70*np.exp(-tt*8))/sr)*np.exp(-tt*3),12.8,0.55)           # drop
def impact(m):
    L=int(0.5*sr); tt=np.arange(L)/sr; return (np.sin(2*np.pi*note(m)*tt)+0.5*rng.standard_normal(L)*np.exp(-tt*40))*env(L,0.002,7)
for i,(m,s) in enumerate([(66,5.11),(69,8.7),(71,11.2),(71,14.04),(74,15.88),(78,17.58),(81,18.63)]): place(fx,impact(m),s,0.13)        # each cost peels off
for s in (26.66,29.53,31.12): place(fx,pluck(90,0.5),s,0.08)
place(fx,pluck(93,0.8),20.13,0.10)                                   # steps
for m,dt in ((90,0),(95,0.08)): place(fx,pluck(m,1.0),34.52+dt,0.10)                          # tagline chime
mix=music+drums+fx
fade=np.ones(n); fo=int(1.5*sr); fade[-fo:]=np.linspace(1,0.25,fo); mix*=fade
mix/=np.abs(mix).max()/0.72
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
def sec(a,b): x=mix[int(a*sr):int(b*sr)]; return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
print(" | ".join(f"{a}-{b}s {sec(a,b):.1f} dB" for a,b in [(0,12.8),(12.8,22.2),(22.2,32.4),(32.4,38.6)]))
