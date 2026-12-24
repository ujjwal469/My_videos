# Reel 7 thumbnail: 3 options, content between y 260 and 1660, no badge / "#"
import cairo,story as s,sys
from look import *
from PIL import Image
def base(n):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);s.bg(c,*s.PAL[n],0,21);s.rays(c,540,1000,(1,1,1),.07,0);return S,c
# A: SAME CARD... 50 DIN vs 20 DIN?! + card + Priya happy / Rahul shocked
S,c=base(0)
text(c,"SAME CARD...",540,330,110,WHT,ow=12,o=INK,maxw=1000)
text(c,"50 DIN vs 20 DIN?!",540,490,118,YEL,ow=16,o=INK,maxw=1000,rot=-.03)
s.ccard(c,540,740,1.0,.05)
s.actor(c,"p5",240,1640,560,0,0,pop=False);s.actor(c,"r2",850,1640,560,0,0,pop=False)
s.dtag(c,240,990,1,"PRIYA","~50 DIN",GRN);s.dtag(c,850,990,1,"RAHUL","20 DIN",RED)
S.write_to_png("work/thA.png")
# B: CARD KE FREE DIN / KAUN TAY KARTA? + calendar
S,c=base(9)
text(c,"CARD KE FREE DIN",540,330,100,WHT,ow=12,o=INK,maxw=1000)
text(c,"30 DIN KAM KYUN?",540,480,110,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.cal(c,540,820,1.3,"15 TAREEKH")
s.actor(c,"r2",230,1640,700,0,0,pop=False)
s.stamp(c,640,1180,1,"BILL DATE KA KHEL",RED,-.08,60)
S.write_to_png("work/thB.png")
# C: 14 DEC vs 16 NOV
S,c=base(1)
text(c,"KHAREEDO 14 DEC: 20 DIN",540,330,80,WHT,ow=12,o=INK,maxw=1000)
text(c,"KHAREEDO 16 NOV: 48 DIN",540,460,80,YEL,ow=12,o=INK,maxw=1000)
s.ccard(c,540,800,1.0,-.05)
s.actor(c,"p1",540,1640,640,0,0,pop=False)
S.write_to_png("work/thC.png")
im=[Image.open(f"work/th{k}.png").convert("RGB").resize((360,640)) for k in "ABC"]
o=Image.new("RGB",(1080,640));[o.paste(x,(i*360,0)) for i,x in enumerate(im)];o.save("work/th3.png")
if len(sys.argv)>1:Image.open(f"work/th{sys.argv[1]}.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
