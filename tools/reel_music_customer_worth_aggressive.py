# Original aggressive 22 s track (mass-action energy), D minor, 140 BPM. No melody from any existing work.
import numpy as np, wave, sys
sr=44100; dur=22.0; n=int(sr*dur); rng=np.random.default_rng(1401)
def note(m): return 440.0*2**((m-69)/12)
def env(L,a=0.003,dec=6.0): tt=np.arange(L)/sr; return np.minimum(tt/a,1)*np.exp(-tt*dec)
def place(buf,sig,start,g=1.0):
    i=int(round(start*sr)); j=min(n,i+len(sig))
    if 0<=i<n: buf[i:j]+=g*sig[:j-i]
beat=60/140; bar=4*beat
L_=lambda s:int(s*sr)
def kick(g=1):
    L=L_(0.35); tt=np.arange(L)/sr; s=np.sin(2*np.pi*np.cumsum(42+160*np.exp(-tt*28))/sr)*np.exp(-tt*9)
    return np.tanh(3*s)*g
def tom(f0):
    L=L_(0.4); tt=np.arange(L)/sr; return np.tanh(2*np.sin(2*np.pi*np.cumsum(f0*(1+0.6*np.exp(-tt*20)))/sr))*np.exp(-tt*8)
def snare():
    L=L_(0.25); tt=np.arange(L)/sr; return (0.7*rng.standard_normal(L)*np.exp(-tt*16)+0.5*np.sin(2*np.pi*190*tt)*np.exp(-tt*25))
def clap():
    L=L_(0.2); tt=np.arange(L)/sr; e=sum(np.exp(-np.clip(tt-d,0,None)*60)*(tt>=d) for d in (0,0.01,0.022)); return rng.standard_normal(L)*e
def hat(): L=L_(0.05); return rng.standard_normal(L)*env(L,0.0005,70)
def stab(m,Ld=0.32):
    L=L_(Ld); tt=np.arange(L)/sr; f=note(m)
    saw=sum(np.sin(2*np.pi*k*f*tt)/k for k in range(1,14))+sum(np.sin(2*np.pi*k*f*1.006*tt)/k for k in range(1,14))
    return np.tanh(2.2*saw)*env(L,0.004,5)
def sub(m,Ld):
    L=L_(Ld); tt=np.arange(L)/sr; s=np.sin(2*np.pi*note(m)*tt); return np.tanh(2.5*s)*np.minimum(tt/0.01,1)*np.exp(-tt*2.5)
def boom(s,g):
    L=L_(1.6); tt=np.arange(L)/sr; place(fx,np.tanh(2*np.sin(2*np.pi*np.cumsum(32+120*np.exp(-tt*8))/sr))*np.exp(-tt*2.2),s,g)
    place(fx,rng.standard_normal(L_(0.5))*env(L_(0.5),0.001,9),s,g*0.35)
def riser(s,d,g):
    L=L_(d); tt=np.arange(L)/sr; place(fx,rng.standard_normal(L)*(tt/d)**2.5+0.3*np.sin(2*np.pi*np.cumsum(200+1800*(tt/d)**2)/sr)*(tt/d)**2,s,g)
drums=np.zeros(n); bass=np.zeros(n); fx=np.zeros(n)
# riff in D minor: root-heavy stabs, own pattern
riff=[(0,38),(0.75,38),(1.5,41),(2,38),(2.75,43),(3.5,36)]
sections=[(0.0,2.0,'intro'),(2.0,7.8,'drive'),(7.8,11.5,'break'),(11.5,17.5,'drive'),(17.5,21.2,'outro')]
for s0,s1,kind in sections:
    t=s0
    while t<s1-1e-6:
        k=round((t-s0)/beat)
        if kind=='intro':
            place(drums,tom(70+10*(k%4)),t,0.5); place(drums,tom(55),t+beat/2,0.35)
        elif kind in('drive','outro'):
            place(drums,kick(),t,0.55)
            if k%2==1: place(drums,snare(),t,0.35); place(drums,clap(),t,0.25)
            place(drums,hat(),t+beat/2,0.08); place(drums,kick(0.6),t+0.75*beat,0.3 if k%4==3 else 0)
            for q in range(4): place(drums,tom(90+15*((k+q)%3)),t+q*beat/4,0.10)
        elif kind=='break' and k%2==0:
            place(drums,tom(60),t,0.45)
        t+=beat
    if kind in ('drive','outro'):
        b=s0
        while b<s1-1e-6:
            for dt,m in riff:
                if b+dt*beat<s1: place(bass,stab(m+12),b+dt*beat,0.13); place(bass,sub(m,0.3),b+dt*beat,0.28)
            b+=bar
    if kind=='break':
        place(bass,sub(38,3.7),s0,0.35); place(bass,stab(50,1.2),s0,0.10); place(bass,stab(53,1.2),s0+1.7,0.10)
boom(0.0,0.5); riser(0.8,1.2,0.18)
for s in (2.0,3.5): place(fx,stab(62,0.5),s,0.18); place(fx,kick(),s,0.4)
boom(5.0,0.7); riser(8.6,1.4,0.18); boom(10.0,0.85)
for s,m in ((12.6,57),(13.9,60),(15.2,50)): place(fx,stab(m,0.6),s,0.2); place(fx,tom(50),s,0.5)
riser(16.3,1.2,0.16); boom(17.5,0.6); boom(19.8,0.45)
mix=drums+bass+fx
mix=np.tanh(1.3*mix/np.abs(mix).max()*1.6)
fade=np.ones(n); fo=L_(1.0); fade[-fo:]=np.linspace(1,0,fo); mix*=fade; fade2=np.minimum(1,np.arange(n)/L_(0.05)); mix*=fade2
mix/=np.abs(mix).max()/0.85
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
