from PIL import Image, ImageDraw, ImageFont
import numpy as np, subprocess, math, wave
W,H=1080,1350; FPS=30; DUR=10.0; N=int(FPS*DUR)
NAVY=(16,42,67); PANEL=(24,58,90); PANEL2=(31,72,108); TEAL=(24,169,153); OFF=(244,247,248); AMBER=(242,184,75); MUTED=(159,179,200)
MB="/mnt/user-data/uploads/c5723350-Manrope-Bold.ttf"; MX="/mnt/user-data/uploads/622f109d-Manrope-ExtraBold.ttf"
IS="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; IM="/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F=lambda p,s: ImageFont.truetype(p,s)
rows=[("1 JAN","WhatsApp: SIM in the phone","New accounts must be SIM-bound. Check team devices."),
("JAN","Google core update","Focus on freshness. Update key pages."),
("FEB","Call-only ads stop","Move to search ads with call assets."),
("FEB","DSA moves to AI Max","Test before the auto-upgrade."),
("13 MAY","DPDP consent rules apply","Fix forms, banners and consent records."),
("2027","Ads inside AI answers","Google AI Mode and ChatGPT ads are live in India.")]
# background
bg=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(bg)
d.text((70,70),"THE 2027 MARKETING CALENDAR",font=F(IS,28),fill=AMBER)
d.text((70,115),"6 dates every Indian",font=F(MX,58),fill=OFF)
d.text((70,185),"business owner should know",font=F(MX,58),fill=OFF)
for y in range(300,300+6*156,156):  # faint empty slots
    d.rounded_rectangle([70,y,1010,y+138],radius=22,outline=(30,62,92),width=2)
def rowimg(i,hl):
    a,b,c=rows[i]; im=Image.new("RGBA",(941,139),(0,0,0,0)); dd=ImageDraw.Draw(im)
    acc=AMBER if i==4 else TEAL
    dd.rounded_rectangle([0,0,940,138],radius=22,fill=PANEL2 if hl else PANEL, outline=acc if hl else None, width=3 if hl else 0)
    dd.rounded_rectangle([0,0,12,138],radius=6,fill=acc)
    dd.text((38,46),a,font=F(MX,34),fill=acc); dd.text((230,32),b,font=F(MB,32),fill=OFF); dd.text((230,82),c,font=F(IM,24),fill=MUTED)
    return im
R=[rowimg(i,False) for i in range(6)]; RH=[rowimg(i,True) for i in range(6)]
foot=Image.new("RGBA",(W,100),(0,0,0,0)); fd=ImageDraw.Draw(foot)
fd.text((70,0),"Dinesh Nayak",font=F(MB,32),fill=TEAL)
t="Dates as announced by 31 Dec 2026"; fd.text((1010-fd.textlength(t,font=F(IM,22)),8),t,font=F(IM,22),fill=MUTED)
T0=1.3; STEP=1.0; clicks=[T0+i*STEP for i in range(6)]
def cursor(dr,x,y,s=1.0):
    p=[(0,0),(0,44),(11,33),(19,52),(27,48),(19,30),(34,30)]
    p=[(x+px*s,y+py*s) for px,py in p]
    dr.polygon(p,fill=OFF,outline=NAVY)
ease=lambda u: 1-(1-max(0,min(1,u)))**3
p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","frames.mp4"],stdin=subprocess.PIPE)
gifdir=[]
for f in range(N):
    t=f/FPS; fr=bg.copy().convert("RGBA")
    for i,tc in enumerate(clicks):
        if t<tc: continue
        u=ease((t-tc)/0.35); y=300+i*156+int((1-u)*40)
        im=RH[i] if t-tc<0.45 else R[i]
        if u<1:
            im=im.copy(); al=im.split()[3].point(lambda v:int(v*u)); im.putalpha(al)
        fr.alpha_composite(im,(70,y))
    # ripple + cursor
    dr=ImageDraw.Draw(fr)
    for i,tc in enumerate(clicks):
        if 0<=t-tc<0.5:
            k=(t-tc)/0.5; cx,cy=960,300+i*156+69; r=20+70*k
            ov=Image.new("RGBA",(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
            col=AMBER if i==4 else TEAL
            od.ellipse([cx-r,cy-r,cx+r,cy+r],outline=col+(int(255*(1-k)),),width=6)
            fr.alpha_composite(ov); dr=ImageDraw.Draw(fr)
    # cursor path: target each next click position
    if t<clicks[-1]+0.8:
        nxt=next((i for i,tc in enumerate(clicks) if t<tc), None)
        if nxt is None: cx,cy=960,300+5*156+69; s=1.0
        else:
            tc=clicks[nxt]; tx,ty=960,300+nxt*156+69
            if nxt==0: sx,sy,ts=760,1240,0.4
            else: sx,sy,ts=960,300+(nxt-1)*156+69,clicks[nxt-1]+0.25
            u=ease((t-ts)/max(0.01,tc-0.1-ts)); cx,cy=sx+(tx-sx)*u,sy+(ty-sy)*u
            s=0.85 if tc-t<0.08 else 1.0
        last=[tc for tc in clicks if t>=tc]
        if last and t-last[-1]<0.08: s=0.85
        if t>=0.3: cursor(dr,cx,cy,s)
    if t>clicks[-1]+0.6:
        u=ease((t-clicks[-1]-0.6)/0.5); ft=foot.copy(); ft.putalpha(ft.split()[3].point(lambda v:int(v*u))); fr.alpha_composite(ft,(0,1250))
    rgb=fr.convert("RGB"); p.stdin.write(rgb.tobytes())
    if f%2==0: gifdir.append(rgb.resize((720,900),Image.LANCZOS))
p.stdin.close(); p.wait()
gifdir[0].save("ny-2027-calendar.gif",save_all=True,append_images=gifdir[1:]+[gifdir[-1]]*30,duration=67,loop=0,optimize=True)
# audio: clicks + soft pad (original)
sr=44100; n=int(sr*DUR); a=np.zeros(n)
tt=np.arange(n)/sr
for k,f0 in enumerate([220.0,277.18,329.63]):
    a+=0.035*np.sin(2*np.pi*f0*tt)*(0.6+0.4*np.sin(2*np.pi*0.15*tt+k))
a*=np.minimum(1,tt/1.0)*np.minimum(1,(DUR-tt)/1.5)
for tc in clicks:
    i0=int(tc*sr); L=int(0.06*sr); x=np.arange(L)/sr
    c=(np.sin(2*np.pi*2200*x)*0.6+np.random.default_rng(1).normal(0,0.4,L))*np.exp(-x*90)
    lo=np.sin(2*np.pi*900*x)*np.exp(-x*50)*0.5
    a[i0:i0+L]+=0.5*(c+lo)
i0=int((clicks[-1]+0.6)*sr); x=np.arange(int(1.2*sr))/sr
a[i0:i0+len(x)]+=0.12*(np.sin(2*np.pi*659.25*x)+np.sin(2*np.pi*880*x))*np.exp(-x*3)
a=a/np.max(np.abs(a))*0.8
with wave.open("clicks.wav","wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","frames.mp4","-i","clicks.wav","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","ny-2027-calendar.mp4"],check=True)
for s,tt2 in [(2.0,"f2"),(5.5,"f5"),(9.5,"f9")]:
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",str(s),"-i","ny-2027-calendar.mp4","-frames:v","1",f"{tt2}.png"])
