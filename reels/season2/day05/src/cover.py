# Reel 5 thumbnail: 3 options, content between y 260 and 1660, no badge / "#"
import cairo,story as s,sys
from look import *
from PIL import Image
def base(n):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);s.bg(c,*s.PAL[n],0,21);s.rays(c,540,1000,(1,1,1),.07,0);return S,c
# A: VIDEO CALL PE ARREST?! + phone officer + Rahul shocked + ₹2 LAKH GAYE stamp
S,c=base(0)
text(c,"VIDEO CALL PE",540,330,104,WHT,ow=12,o=INK,maxw=1000)
text(c,"ARREST?!",540,490,150,YEL,ow=16,o=INK,maxw=1000,rot=-.03)
s.vcall(c,740,980,.85,0,rot=.05)
s.actor(c,"r2",270,1640,860,0,0,pop=False)
s.stamp(c,740,1360,1,"₹2 LAKH GAYE",RED,-.08,66)
S.write_to_png("work/thA.png")
# B: DIGITAL ARREST = SCAM, vardi nakli reveal
S,c=base(9)
text(c,"DIGITAL ARREST",540,330,104,WHT,ow=12,o=INK,maxw=1000)
text(c,"ASLI YA NAKLI?",540,480,110,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.vcall(c,700,1000,.95,0,lab="SCAMMER",reveal=1,rot=.04)
s.actor(c,"p3",250,1640,760,0,0,pop=False)
S.write_to_png("work/thB.png")
# C: CBI KA CALL? ₹2,00,000 + SMS
S,c=base(1)
text(c,"\"MAIN CBI SE HOON\"",540,330,92,WHT,ow=12,o=INK,maxw=1000)
text(c,"₹2,00,000 GAYE!",540,480,110,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.sms(c,540,720,1,"₹2,00,000 DEBITED","A/c XX42 se bheje gaye")
s.actor(c,"r2",300,1640,700,0,0,pop=False);s.actor(c,"s1",800,1640,640,0,0,pop=False)
S.write_to_png("work/thC.png")
im=[Image.open(f"work/th{k}.png").convert("RGB").resize((360,640)) for k in "ABC"]
o=Image.new("RGB",(1080,640));[o.paste(x,(i*360,0)) for i,x in enumerate(im)];o.save("work/th3.png")
if len(sys.argv)>1:Image.open(f"work/th{sys.argv[1]}.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
