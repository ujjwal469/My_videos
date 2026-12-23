# Reel 6 thumbnail: 3 options, content between y 260 and 1660, no badge / "#"
import cairo,story as s,sys
from look import *
from PIL import Image
def base(n):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);s.bg(c,*s.PAL[n],0,21);s.rays(c,540,1000,(1,1,1),.07,0);return S,c
# A: BADA KAMRA... ₹50,000 KATE?! + bill + shocked Rahul + stamp
S,c=base(0)
text(c,"BADA KAMRA LIYA...",540,330,96,WHT,ow=12,o=INK,maxw=1000)
text(c,"₹50,000 KATE?!",540,490,140,YEL,ow=16,o=INK,maxw=1000,rot=-.03)
s.hbill(c,720,900,1.05,s.B0,rot=.05)
s.actor(c,"r2",250,1640,860,0,0,pop=False)
s.stamp(c,720,1260,1,"INSURANCE: -₹50,000",RED,-.08,54)
S.write_to_png("work/thA.png")
# B: ROOM RENT LIMIT / POORA BILL DOOBA + bill + anchor + Priya
S,c=base(9)
text(c,"ROOM RENT LIMIT",540,330,104,WHT,ow=12,o=INK,maxw=1000)
text(c,"POORA BILL KATA?",540,480,110,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.hbill(c,700,820,.9,s.B0,title="CLAIM",rot=.06)
col(c,INK);c.set_line_width(8);c.move_to(700,980);c.line_to(700,1080);c.stroke();s.anchor(c,700,1220,.8)
s.actor(c,"p3",230,1640,760,0,0,pop=False)
S.write_to_png("work/thB.png")
# C: KAMRA ₹10,000... CLAIM ₹50,000 KAM?
S,c=base(1)
text(c,"KAMRA ₹10,000",540,330,104,WHT,ow=12,o=INK,maxw=1000)
text(c,"CLAIM ₹50,000 KAM?",540,480,100,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.bed(c,330,800,1.0,"₹5,000",GRN);text(c,"LIMIT",330,580,50,WHT,ow=6,o=INK)
s.bed(c,770,820,1.15,"₹10,000",RED);text(c,"RAHUL",770,570,50,YEL,ow=6,o=INK)
s.actor(c,"r2",540,1640,560,0,0,pop=False)
S.write_to_png("work/thC.png")
im=[Image.open(f"work/th{k}.png").convert("RGB").resize((360,640)) for k in "ABC"]
o=Image.new("RGB",(1080,640));[o.paste(x,(i*360,0)) for i,x in enumerate(im)];o.save("work/th3.png")
if len(sys.argv)>1:Image.open(f"work/th{sys.argv[1]}.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
