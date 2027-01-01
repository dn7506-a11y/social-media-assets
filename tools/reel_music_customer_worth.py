# Original 22 s track, A minor, 104 BPM, for the "What is one customer worth" text Reel (no voice).
import numpy as np, wave, sys
sr=44100; dur=22.0; n=int(sr*dur)
rng=np.random.default_rng(2027)
def note(m): return 440.0*2**((m-69)/12)
def env(L,a=0.005,dec=6.0): tt=np.arange(L)/sr; return np.minimum(tt/a,1)*np.exp(-tt*dec)
def place(buf,sig,start,gain=1.0):
    i=int(round(start*sr)); L=len(sig); j=min(n,i+L)
    if i<n: buf[i:j]+=gain*sig[:j-i]
beat=60/104; bar=4*beat
prog=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]   # Am F C G
music=np.zeros(n); drums=np.zeros(n); fx=np.zeros(n)
nbars=int(dur/bar)+1
for b in range(nbars):
    ch=prog[b%4]; L=int(bar*sr); tt=np.arange(L)/sr
    pad=sum(np.sin(2*np.pi*note(m)*tt)+0.25*np.sin(2*np.pi*note(m+12)*tt+0.7) for m in ch)/3
    e=np.minimum(tt/0.25,1)*np.minimum((bar-tt)/0.25,1)
    place(music,pad*e,b*bar,0.06)
    if 1<=b*bar<7.8 or b*bar>=11.5:
        bl=int(0.4*sr); bt=np.arange(bl)/sr; bs=np.sin(2*np.pi*note(ch[0]-12)*bt)+0.4*np.sin(2*np.pi*note(ch[0])*bt)
        for k in range(4): place(music,bs*env(bl,0.004,6),b*bar+k*beat,0.15)
def pluck(m,Ld=0.4):
    L=int(Ld*sr); tt=np.arange(L)/sr; fq=note(m)
    return (np.sin(2*np.pi*fq*tt)+0.3*np.sin(2*np.pi*2*fq*tt)+0.1*np.sin(2*np.pi*5*fq*tt))*env(L,0.002,8)
motif=[(0,81),(0.5*beat,84),(beat,88),(2*beat,86),(2.5*beat,84),(3*beat,81)]
for b in range(nbars):
    if b*bar<9.5 or 11.5<=b*bar<21:
        for dt,m in motif: place(music,pluck(m),b*bar+dt,0.07)
def kick():
    L=int(0.25*sr); tt=np.arange(L)/sr; return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-tt*30))/sr)*np.exp(-tt*14)
def hat(): L=int(0.04*sr); return rng.standard_normal(L)*env(L,0.0005,80)
def snare(): L=int(0.18*sr); return rng.standard_normal(L)*env(L,0.001,22)
k=0
while k*beat<dur-0.6:
    s=k*beat
    if 2.0<=s<7.8 or 11.5<=s<21:
        place(drums,kick(),s,0.32); place(drums,hat(),s+beat/2,0.04)
        if k%2==1: place(drums,snare(),s,0.10)
    elif s<2.0 and k%2==0: place(drums,kick(),s,0.15)
    k+=1
def boom(start,g):
    L=int(1.0*sr); tt=np.arange(L)/sr; place(fx,np.sin(2*np.pi*np.cumsum(38+90*np.exp(-tt*10))/sr)*np.exp(-tt*3.5),start,g)
boom(0.0,0.35)
def impact(m):
    L=int(0.5*sr); tt=np.arange(L)/sr; return (np.sin(2*np.pi*note(m)*tt)+0.5*rng.standard_normal(L)*np.exp(-tt*40))*env(L,0.002,7)
for m,s in ((69,2.0),(72,3.5),(76,12.6),(74,13.9),(64,15.2)): place(fx,impact(m),s,0.14)
L=int(1.0*sr); tt=np.arange(L)/sr; place(fx,rng.standard_normal(L)*(tt/1.0)**2,9.0,0.10)
boom(5.0,0.5); boom(10.0,0.6)
for m,dt in ((88,0),(91,0.08),(95,0.16)): place(fx,pluck(m,1.0),19.8+dt,0.09)                          # save chime
mix=music+drums+fx
fade=np.ones(n); fo=int(1.2*sr); fade[-fo:]=np.linspace(1,0,fo); mix*=fade
mix/=np.abs(mix).max()/0.8
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
