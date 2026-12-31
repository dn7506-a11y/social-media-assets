from PIL import Image, ImageDraw, ImageFont
S=2; W,H=1080,1350
NAVY=(16,42,67); PANEL=(24,58,90); TEAL=(24,169,153); OFF=(244,247,248); AMBER=(242,184,75); MUTED=(159,179,200)
MB="/mnt/user-data/uploads/c5723350-Manrope-Bold.ttf"; MX="/mnt/user-data/uploads/622f109d-Manrope-ExtraBold.ttf"
IS="/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; IM="/usr/share/fonts/opentype/inter/Inter-Medium.otf"
f=lambda p,s: ImageFont.truetype(p,s*S)
im=Image.new("RGB",(W*S,H*S),NAVY); d=ImageDraw.Draw(im)
T=lambda x,y,t,fo,c: d.text((x*S,y*S),t,font=fo,fill=c)
T(70,70,"THE 2027 MARKETING CALENDAR",f(IS,28),AMBER)
T(70,115,"6 dates every Indian",f(MX,58),OFF)
T(70,185,"business owner should know",f(MX,58),OFF)
rows=[("1 JAN","WhatsApp: SIM in the phone","New accounts must be SIM-bound. Check team devices."),
("JAN","Google core update","Focus on freshness. Update key pages."),
("FEB","Call-only ads stop","Move to search ads with call assets."),
("FEB","DSA moves to AI Max","Test before the auto-upgrade."),
("13 MAY","DPDP consent rules apply","Fix forms, banners and consent records."),
("2027","Ads inside AI answers","Google AI Mode and ChatGPT ads are live in India.")]
y=300
for i,(a,b,c) in enumerate(rows):
    d.rounded_rectangle([70*S,y*S,1010*S,(y+138)*S],radius=22*S,fill=PANEL)
    d.rounded_rectangle([70*S,y*S,82*S,(y+138)*S],radius=6*S,fill=TEAL if i!=4 else AMBER)
    T(108,y+46,a,f(MX,34),TEAL if i!=4 else AMBER)
    T(300,y+32,b,f(MB,32),OFF)
    T(300,y+82,c,f(IM,24),MUTED)
    y+=156
T(70,1250,"Dinesh Nayak",f(MB,32),TEAL)
t="Dates as announced by 31 Dec 2026"; w=d.textlength(t,font=f(IM,22))/S; T(1010-w,1258,t,f(IM,22),MUTED)
im.resize((W,H),Image.LANCZOS).save("ny-2027-calendar.png")

# cover 1920x1080
W2,H2=1920,1080
im=Image.new("RGB",(W2*S,H2*S),NAVY); d=ImageDraw.Draw(im)
T=lambda x,y,t,fo,c: d.text((x*S,y*S),t,font=fo,fill=c)
T(140,220,"THE 2027 MARKETING CALENDAR",f(IS,40),AMBER)
T(140,290,"6 dates every Indian",f(MX,84),OFF)
T(140,395,"business owner should know",f(MX,84),OFF)
T(140,540,"What changes, who it affects, and what to do before it lands.",f(IM,38),MUTED)
chips=["1 JAN","JAN","FEB","FEB","13 MAY","2027"]; x=140
for c in chips:
    w=d.textlength(c,font=f(MX,36))/S+56
    d.rounded_rectangle([x*S,660*S,(x+w)*S,740*S],radius=40*S,fill=PANEL)
    T(x+28,677,c,f(MX,36),AMBER if c=="13 MAY" else TEAL); x+=w+22
T(140,930,"Dinesh Nayak",f(MB,40),TEAL); T(140,982,"Marketing That Makes Business Sense.",f(IM,30),MUTED)
im.resize((W2,H2),Image.LANCZOS).save("article-cover-2027.png")
