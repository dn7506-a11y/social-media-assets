# Original 22 s track, E minor, 110 BPM, for the "One ₹599 order" text Reel (no voice).
import numpy as np, wave, sys
sr=44100; dur=22.0; n=int(sr*dur)
rng=np.random.default_rng(599)
def note(m): return 440.0*2**((m-69)/12)
def env(L,a=0.005,dec=6.0): tt=np.arange(L)/sr; return np.minimum(tt/a,1)*np.exp(-tt*dec)
def place(buf,sig,start,gain=1.0):
    i=int(round(start*sr)); L=len(sig); j=min(n,i+L)
    if i<n: buf[i:j]+=gain*sig[:j-i]
beat=60/110; bar=4*beat
prog=[[52,55,59],[48,52,55],[55,59,62],[50,54,57]]   # Em C G D
music=np.zeros(n); drums=np.zeros(n); fx=np.zeros(n)
nbars=int(dur/bar)+1
for b in range(nbars):
    ch=prog[b%4]; L=int(bar*sr); tt=np.arange(L)/sr
    pad=sum(np.sin(2*np.pi*note(m)*tt)+0.25*np.sin(2*np.pi*note(m+12)*tt+0.7) for m in ch)/3
    e=np.minimum(tt/0.25,1)*np.minimum((bar-tt)/0.25,1)
    place(music,pad*e,b*bar,0.06)
    if 1<=b*bar<14.5 or b*bar>=17.5:
        bl=int(0.4*sr); bt=np.arange(bl)/sr; bs=np.sin(2*np.pi*note(ch[0]-12)*bt)+0.4*np.sin(2*np.pi*note(ch[0])*bt)
        for k in range(4): place(music,bs*env(bl,0.004,6),b*bar+k*beat,0.15)
def pluck(m,Ld=0.4):
    L=int(Ld*sr); tt=np.arange(L)/sr; fq=note(m)
    return (np.sin(2*np.pi*fq*tt)+0.3*np.sin(2*np.pi*2*fq*tt)+0.1*np.sin(2*np.pi*5*fq*tt))*env(L,0.002,8)
motif=[(0,76),(beat,79),(1.5*beat,83),(2*beat,81),(3*beat,79)]
for b in range(nbars):
    if b*bar<12 or 14.5<=b*bar<21:
        for dt,m in motif: place(music,pluck(m),b*bar+dt,0.07)
def kick():
    L=int(0.25*sr); tt=np.arange(L)/sr; return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-tt*30))/sr)*np.exp(-tt*14)
def hat(): L=int(0.04*sr); return rng.standard_normal(L)*env(L,0.0005,80)
def snare(): L=int(0.18*sr); return rng.standard_normal(L)*env(L,0.001,22)
k=0
while k*beat<dur-0.6:
    s=k*beat
    if 2.4<=s<11.5 or 17.5<=s<21:
        place(drums,kick(),s,0.32); place(drums,hat(),s+beat/2,0.04)
        if k%2==1: place(drums,snare(),s,0.10)
    elif s<2.4 and k%2==0: place(drums,kick(),s,0.15)
    k+=1
def boom(start,g):
    L=int(1.0*sr); tt=np.arange(L)/sr; place(fx,np.sin(2*np.pi*np.cumsum(38+90*np.exp(-tt*10))/sr)*np.exp(-tt*3.5),start,g)
boom(0.0,0.35)
def impact(m):
    L=int(0.5*sr); tt=np.arange(L)/sr; return (np.sin(2*np.pi*note(m)*tt)+0.5*rng.standard_normal(L)*np.exp(-tt*40))*env(L,0.002,7)
for m,s in ((71,2.5),(69,4.0),(67,5.5),(66,7.0),(64,8.5),(62,10.0)): place(fx,impact(m),s,0.14)   # each cost, falling pitch
L=int(1.0*sr); tt=np.arange(L)/sr; place(fx,rng.standard_normal(L)*(tt/1.0)**2,11.1,0.10)              # riser
boom(12.1,0.6)                                                                                          # ₹18 lands
for m,dt in ((88,0),(91,0.08),(95,0.16)): place(fx,pluck(m,1.0),19.8+dt,0.09)                          # save chime
mix=music+drums+fx
fade=np.ones(n); fo=int(1.2*sr); fade[-fo:]=np.linspace(1,0,fo); mix*=fade
mix/=np.abs(mix).max()/0.8
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
