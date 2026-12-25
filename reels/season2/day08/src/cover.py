# Reel 8 thumbnail: 3 options, content between y 260 and 1660, no badge / "#"
import cairo,story as s,sys
from look import *
from PIL import Image
def base(n):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);s.bg(c,*s.PAL[n],0,21);s.rays(c,540,1000,(1,1,1),.07,0);return S,c
# A: BYAAJ ₹60,000... MILE ₹54,000?! + FD slip + shocked Priya + "₹6,000 KISNE KATE?"
S,c=base(0)
text(c,"BYAAJ ₹60,000...",540,330,104,WHT,ow=12,o=INK,maxw=1000)
text(c,"MILE ₹54,000?!",540,490,118,YEL,ow=16,o=INK,maxw=1000,rot=-.03)
s.fdslip(c,330,860,1.0,"PRIYA KI FD","₹60,000",-.05)
s.actor(c,"p3",810,1640,800,0,0,pop=False)
s.stamp(c,390,1230,1,"₹6,000 KISNE KATE?",RED,-.08,50)
S.write_to_png("work/thA.png")
# B: FD PAR TDS / EXTRA TAX? + bars
S,c=base(9)
text(c,"FD PAR TDS",540,330,120,WHT,ow=12,o=INK,maxw=1000)
text(c,"EXTRA TAX HAI?",540,480,110,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.fdslip(c,540,820,1.1,"KATA: 10%","-₹6,000",.04,(.75,.2,.3))
s.actor(c,"p4",230,1640,640,0,0,pop=False);s.actor(c,"g2",850,1640,420,0,0,pop=False)
S.write_to_png("work/thB.png")
# C: RAHUL ₹0 vs PRIYA ₹6,000
S,c=base(1)
text(c,"SAME BANK, SAME FD",540,330,90,WHT,ow=12,o=INK,maxw=1000)
text(c,"PRIYA KA ₹6,000 KATA!",540,470,88,YEL,ow=12,o=INK,maxw=1000)
s.actor(c,"p3",270,1640,700,0,0,pop=False);s.actor(c,"r3",810,1640,700,0,0,pop=False)
s.stamp(c,270,800,1,"-₹6,000",RED,-.1,70);s.stamp(c,810,800,1,"₹0 KATA",GRN,.08,70)
S.write_to_png("work/thC.png")
im=[Image.open(f"work/th{k}.png").convert("RGB").resize((360,640)) for k in "ABC"]
o=Image.new("RGB",(1080,640));[o.paste(x,(i*360,0)) for i,x in enumerate(im)];o.save("work/th3.png")
if len(sys.argv)>1:Image.open(f"work/th{sys.argv[1]}.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
