import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,DUR=1080,1920,30,22.0
NAVY=(16,42,67); PANEL=(24,58,90); TEAL=(24,169,153); OFF=(244,247,248); AMBER=(242,184,75); MUTED=(159,179,200); RED=(232,106,92)
MB="/mnt/user-data/uploads/c5723350-Manrope-Bold.ttf"; MX="/mnt/user-data/uploads/622f109d-Manrope-ExtraBold.ttf"
IS="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; IM="/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F={}
def f(p,s):
    k=(p,s)
    if k not in F: F[k]=ImageFont.truetype(p,s)
    return F[k]
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def ctext(d,y,txt,font,fill):
    w=d.textlength(txt,font=font); d.text(((W-w)/2,y),txt,font=font,fill=fill)
def sig(d):
    d.text((80,110),"Dinesh Nayak",font=f(MB,40),fill=OFF); d.text((80,160),"Marketing That Makes Business Sense.",font=f(IM,30),fill=MUTED)
def card(d,y,label,val,col,e):
    x0=80+60*(1-e); y=y+30*(1-e)
    d.rounded_rectangle((x0,y,1000,y+130),radius=24,fill=PANEL)
    d.text((x0+36,y+40),label,font=f(IS,44),fill=OFF)
    w=d.textlength(val,font=f(MX,60)); d.text((964-w,y+30),val,font=f(MX,60),fill=col)
chans=[("Google Search",150,"KEEP",TEAL,12.6),("Instagram ads",250,"FIX",AMBER,13.9),("Influencer posts",480,"PAUSE",RED,15.2)]
def frame(t):
    im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im); sig(d)
    if t<7.8:
        e=ease(t/0.5); d.text((80,260-30*(1-e)),"What is one",font=f(MX,92),fill=OFF); d.text((80,365-30*(1-e)),"customer worth?",font=f(MX,92),fill=OFF)
        if t>0.6:
            e=ease((t-0.6)/0.5); d.text((80,500+20*(1-e)),"Know this before you",font=f(MB,60),fill=AMBER); d.text((80,570+20*(1-e)),"spend on ads.",font=f(MB,60),fill=AMBER)
        d.text((80,680),"Example numbers",font=f(IM,34),fill=MUTED)
        if t>2.0: card(d,780,"First-order profit","₹250",OFF,ease((t-2.0)/0.45))
        if t>3.5: card(d,940,"+ Repeat-order profit","₹350",OFF,ease((t-3.5)/0.45))
        if t>5.0:
            e=ease((t-5.0)/0.5); d.line((80,1110,1000,1110),fill=MUTED,width=3)
            d.text((80,1150+30*(1-e)),"One customer is worth",font=f(IS,52),fill=OFF)
            sz=int(110+50*e); d.text((80,1230),"₹600",font=f(MX,sz),fill=AMBER)
            if t>5.8: d.text((80,1430),"in their first year",font=f(IM,40),fill=MUTED)
    elif t<11.5:
        e=ease((t-7.8)/0.5)
        d.text((80,420+30*(1-e)),"You can't spend",font=f(MB,80),fill=OFF); d.text((80,520+30*(1-e)),"all ₹600 on ads.",font=f(MB,80),fill=OFF)
        if t>8.5: d.text((80,660),"Rent, salaries and profit come first.",font=f(IM,42),fill=MUTED)
        if t>9.3:
            e=ease((t-9.3)/0.4); d.text((80,820+20*(1-e)),"Spend up to one-third:",font=f(IS,56),fill=OFF)
        if t>10.0:
            e=ease((t-10.0)/0.4); sz=int(140+100*e); ctext(d,1000,"₹200",f(MX,sz),AMBER)
            if t>10.5: ctext(d,1290,"the most you'll pay",f(IS,50),OFF); ctext(d,1360,"to win one customer",f(IS,50),OFF)
    elif t<17.5:
        e=ease((t-11.5)/0.5)
        d.text((80,300+30*(1-e)),"Now check each",font=f(MB,80),fill=OFF); d.text((80,400+30*(1-e)),"channel against it.",font=f(MB,80),fill=OFF)
        d.text((80,530),"Cost to win one new customer (example)",font=f(IM,36),fill=MUTED)
        X0,X1=80,1000; sc=(X1-X0)/520; cx=X0+200*sc
        if t>12.2:
            for yy in range(650,1560,28): d.line((cx,yy,cx,yy+14),fill=OFF,width=4)
            d.text((cx-70,1570),"Ceiling ₹200",font=f(IS,38),fill=OFF)
        for i,(name,c,tag,col,ts) in enumerate(chans):
            y=680+i*280
            if t<ts: continue
            e=ease((t-ts)/0.6)
            d.text((80,y),name,font=f(IS,46),fill=OFF)
            bw=max(20,c*sc*e); d.rounded_rectangle((X0,y+70,X0+bw,y+160),radius=18,fill=col)
            d.text((max(X0+bw+18,cx+22) if bw<700 else X0+bw-180,y+88),f"₹{c}",font=f(MX,50),fill=OFF if bw<700 else NAVY)
            if t>ts+0.5:
                w=d.textlength(tag,font=f(MX,40)); d.rounded_rectangle((1000-w-40,y-6,1000,y+56),radius=31,outline=col,width=4); d.text((1000-w-20,y+2),tag,font=f(MX,40),fill=col)
    else:
        e=ease((t-17.5)/0.5)
        for k,l in enumerate(["Find this number","before you plan","next year's budget."]): d.text((80,560+k*100+30*(1-e)),l,font=f(MB,80),fill=AMBER if k==0 else OFF)
        if t>18.4:
            d.rounded_rectangle((80,930,1000,1280),radius=28,fill=PANEL)
            for k,l in enumerate(["Profit per customer (1 year)","÷ 3 = your ceiling","Above it? Fix or pause."]): d.text((120,970+k*95),l,font=f(IS,48),fill=AMBER if k==2 else OFF)
        if t>19.8:
            d.rounded_rectangle((80,1380,640,1490),radius=55,fill=TEAL); d.text((130,1406),"Save this for later",font=f(MB,50),fill=NAVY)
    if t<0.25 or t>DUR-0.4:
        a=min(t/0.25,1) if t<0.25 else max(0,(DUR-t)/0.4); im=Image.blend(Image.new("RGB",(W,H),NAVY),im,a)
    return im
if len(sys.argv)>1:
    for s in sys.argv[1:]: frame(float(s)).save(f"still_{s}.png")
else:
    p=subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","video.mp4"],stdin=subprocess.PIPE)
    for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait()
