import subprocess, math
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
def ctext(d,y,txt,font,fill,a=1.0):
    w=d.textlength(txt,font=font); d.text(((W-w)/2,y),txt,font=font,fill=fill)
costs=[("GST",91,2.5),("Platform fee",120,4.0),("Delivery & packaging",90,5.5),("Returns",30,7.0),("Product cost",150,8.5),("The ad that got the order",100,10.0)]
BX,BY,BW,BH=80,700,920,120
def frame(t):
    im=Image.new("RGB",(W,H),NAVY); d=ImageDraw.Draw(im)
    # signature
    d.text((80,110),"Dinesh Nayak",font=f(MB,40),fill=OFF); d.text((80,160),"Marketing That Makes Business Sense.",font=f(IM,30),fill=MUTED)
    if t<14.5:
        # headline
        e=ease(t/0.5)
        d.text((80,250-30*(1-e)),"One ₹599 order.",font=f(MX,96),fill=OFF)
        if t>0.6:
            e2=ease((t-0.6)/0.5); d.text((80,380+20*(1-e2)),"How much does the",font=f(MB,72),fill=AMBER); d.text((80,465+20*(1-e2)),"seller actually keep?",font=f(MB,72),fill=AMBER)
        d.text((80,600),"Example numbers",font=f(IM,34),fill=MUTED)
        # remaining amount
        removed=0; rows=[]
        for i,(name,amt,ts) in enumerate(costs):
            if t>=ts: removed+=amt*ease((t-ts)/0.6); rows.append((i,name,amt,ts))
        left=599-removed
        d.rounded_rectangle((BX,BY,BX+BW,BY+BH),radius=24,fill=PANEL)
        bw=max(40,BW*left/599)
        col=TEAL if left>120 else (AMBER if left>40 else RED)
        d.rounded_rectangle((BX,BY,BX+bw,BY+BH),radius=24,fill=col)
        lab=f"₹{round(left)} left"; d.text((BX+30 if bw>380 else BX+bw+20,BY+30),lab,font=f(MX,54),fill=NAVY if bw>380 else OFF)
        # deduction list
        for k,(i,name,amt,ts) in enumerate(rows):
            e=ease((t-ts)/0.45); y=900+k*125+40*(1-e)
            x0=80+60*(1-e)
            d.rounded_rectangle((x0,y,1000,y+100),radius=20,fill=PANEL)
            d.text((x0+30,y+26),name,font=f(IS,42),fill=OFF)
            s=f"−₹{amt}"; w=d.textlength(s,font=f(MX,48)); d.text((970-w,y+22),s,font=f(MX,48),fill=RED)
        if 11.5<=t<14.5:
            # overlay big 18
            e=ease((t-11.5)/0.5)
            ov=Image.new("RGBA",(W,H),(16,42,67,int(245*e))); im.paste(Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB"))
            d=ImageDraw.Draw(im)
            d.text((80,110),"Dinesh Nayak",font=f(MB,40),fill=OFF); d.text((80,160),"Marketing That Makes Business Sense.",font=f(IM,30),fill=MUTED)
            ctext(d,520,"What's left?",f(MB,80),OFF)
            if t>12.1:
                e3=ease((t-12.1)/0.4); sz=int(120+140*e3)
                ctext(d,800-sz*0.3,"₹18",f(MX,sz),AMBER)
            if t>12.9: ctext(d,1160,"That's 3% of the price.",f(IS,56),OFF)
            if t>13.5: ctext(d,1260,"One extra return, and it's a loss.",f(IM,44),MUTED)
    elif t<17.5:
        e=ease((t-14.5)/0.5)
        d.text((80,560+30*(1-e)),"Revenue says",font=f(MB,80),fill=OFF)
        d.text((80,660+30*(1-e)),"it sold.",font=f(MB,80),fill=OFF)
        if t>15.4:
            e=ease((t-15.4)/0.5)
            d.text((80,860+30*(1-e)),"Profit per order says",font=f(MB,80),fill=AMBER)
            d.text((80,960+30*(1-e)),"if it made money.",font=f(MB,80),fill=AMBER)
    else:
        e=ease((t-17.5)/0.5)
        d.text((80,520+30*(1-e)),"Before your next ad,",font=f(MB,78),fill=OFF)
        d.text((80,620+30*(1-e)),"do this math for",font=f(MB,78),fill=OFF)
        d.text((80,720+30*(1-e)),"your own product.",font=f(MB,78),fill=OFF)
        if t>18.6:
            e=ease((t-18.6)/0.4)
            d.rounded_rectangle((80,920,1000,1340),radius=28,fill=PANEL)
            lines=["Price","− GST − platform fee","− delivery − returns","− product cost − ad cost","= profit per order"]
            for k,l in enumerate(lines): d.text((120,950+k*75),l,font=f(IS,46),fill=AMBER if k==4 else OFF)
        if t>19.8:
            d.rounded_rectangle((80,1420,640,1530),radius=55,fill=TEAL); d.text((130,1446),"Save this for later",font=f(MB,50),fill=NAVY)
    # fade in/out
    if t<0.25 or t>DUR-0.4:
        a=min(t/0.25,1) if t<0.25 else max(0,(DUR-t)/0.4)
        im=Image.blend(Image.new("RGB",(W,H),NAVY),im,a)
    return im
if __name__=="__main__":
    import sys
    if len(sys.argv)>1:
        for s in sys.argv[1:]: frame(float(s)).save(f"/home/claude/reel599/still_{s}.png")
    else:
        p=subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","/home/claude/reel599/video.mp4"],stdin=subprocess.PIPE)
        for i in range(int(DUR*FPS)): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); p.wait()
