# Reel 3 thumbnail: 3 options, content between y 260 and 1660, no badge / "#"
import cairo,story as s,sys
from look import *
from PIL import Image
def base(n):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);s.bg(c,*s.PAL[n],0,21);s.rays(c,540,1000,(1,1,1),.07,0);return S,c
# A: rate vs bill + Priya shocked + chain
S,c=base(0)
text(c,"RATE ₹1,17,000",540,330,96,WHT,ow=12,o=INK,maxw=1000)
text(c,"BILL ₹1,32,000?!",540,470,110,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.chain(c,780,760,1.0,0.3)
s.actor(c,"p3",300,1640,950,0,0,pop=False);s.stamp(c,690,1200,1,"+₹15,000 KAHAN SE?",RED,-.06,50)
S.write_to_png("work/thA.png")
# B: gold + making + GST stack
S,c=base(10)
text(c,"GEHNE KA BILL",540,330,104,WHT,ow=12,o=INK)
text(c,"ZYADA KYUN?",540,470,120,YEL,ow=14,o=INK,rot=-.03)
for i,(a,b,k) in enumerate([("SONA","₹1,17,000",s.GOLD),("+ MAZDOORI","₹11,700",(.95,.55,.3)),("+ 3% GST","₹3,861",(.4,.65,1))]):
    rr(c,140,640+i*150,800,120,30);fs(c,k,INK,7);text(c,a,170,700+i*150,50,INK,al="l",shadow=0);text(c,b,910,700+i*150,52,INK,al="r",shadow=0)
s.actor(c,"r2",820,1640,520,0,0,pop=False);s.actor(c,"g2",300,1640,420,0,0,pop=False)
S.write_to_png("work/thB.png")
# C: question + chain + both characters
S,c=base(4)
text(c,"SONE KA BILL",540,340,120,WHT,ow=14,o=INK)
text(c,"CHHUPA KHARCHA?",540,500,110,YEL,ow=14,o=INK,rot=-.03)
s.chain(c,540,760,1.1,.3)
s.actor(c,"p3",280,1640,700,0,0,pop=False);s.actor(c,"r2",810,1640,700,0,0,pop=False)
S.write_to_png("work/thC.png")
im=[Image.open(f"work/th{k}.png").convert("RGB").resize((360,640)) for k in "ABC"]
o=Image.new("RGB",(1080,640));[o.paste(x,(i*360,0)) for i,x in enumerate(im)];o.save("work/th3.png")
if len(sys.argv)>1:Image.open(f"work/th{sys.argv[1]}.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
