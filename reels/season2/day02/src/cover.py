# Reel 2 thumbnail: 3 options, content between y 260 and 1660, no badge / "#"
import cairo,story as s,sys
from look import *
from PIL import Image
def base(n):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);s.bg(c,*s.PAL[n],0,21);s.rays(c,540,1000,(1,1,1),.07,0);return S,c
# A: hook words + Rahul shocked + score 650
S,c=base(0)
text(c,"SALARY ZYADA...",540,340,104,WHT,ow=12,o=INK,maxw=1000)
text(c,"LOAN NAHI?!",540,490,140,YEL,ow=16,o=INK,maxw=1000,rot=-.03)
s.gauge(c,760,930,.95,650,"RAHUL",(1,.5,.1))
s.actor(c,"r2",280,1640,900,0,0,pop=False);s.stamp(c,760,1260,1,"LOAN: NAHI",RED,-.08,62)
S.write_to_png("work/thA.png")
# B: score contrast
S,c=base(1)
text(c,"CREDIT SCORE",540,330,110,WHT,ow=12,o=INK,maxw=1000)
text(c,"KA KHEL?",540,470,120,YEL,ow=14,o=INK)
s.gauge(c,300,900,.8,800,"PRIYA",GRN);s.gauge(c,790,900,.8,650,"RAHUL",(1,.5,.1))
s.actor(c,"p5",300,1640,520,0,0,pop=False);s.actor(c,"r2",790,1640,520,0,0,pop=False)
S.write_to_png("work/thB.png")
# C: question + both characters + stamps
S,c=base(4)
text(c,"LOAN KYUN",540,340,130,WHT,ow=14,o=INK)
text(c,"NAHI MILA?",540,500,130,YEL,ow=14,o=INK,rot=-.03)
s.actor(c,"r2",290,1640,880,0,0,pop=False);s.actor(c,"p5",800,1640,880,0,0,pop=False)
s.stamp(c,290,700,1,"650",RED,.08,70);s.stamp(c,800,700,1,"800",GRN,-.08,70)
S.write_to_png("work/thC.png")
im=[Image.open(f"work/th{k}.png").convert("RGB").resize((360,640)) for k in "ABC"]
o=Image.new("RGB",(1080,640));[o.paste(x,(i*360,0)) for i,x in enumerate(im)];o.save("work/th3.png")
if len(sys.argv)>1:Image.open(f"work/th{sys.argv[1]}.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
