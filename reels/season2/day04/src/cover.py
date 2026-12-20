# Reel 4 thumbnail: 3 options, content between y 260 and 1660, no badge / "#"
import cairo,story as s,sys
from look import *
from PIL import Image
def base(n):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);s.bg(c,*s.PAL[n],0,21);s.rays(c,540,1000,(1,1,1),.07,0);return S,c
# A: No cost... phir bhi ₹4,000 zyada + laptop + Priya shocked
S,c=base(0)
text(c,"NO COST EMI...",540,330,104,WHT,ow=12,o=INK,maxw=1000)
text(c,"₹4,000 ZYADA?!",540,480,124,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.laptop(c,720,760,.85,.3)
s.ptag(c,760,1010,.9,"₹50,000",RED,.06,WHT)
s.actor(c,"p3",280,1640,900,0,0,pop=False)
s.stamp(c,700,1250,1,"BYAAJ CHHUPA?",RED,-.06,62)
S.write_to_png("work/thA.png")
# B: same laptop 46k vs 50k with both
S,c=base(10)
text(c,"SAME LAPTOP",540,330,116,WHT,ow=12,o=INK)
text(c,"₹46,000 vs ₹50,000",540,480,96,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.laptop(c,540,720,.8,.3)
s.actor(c,"r1",260,1640,700,0,0,pop=False);s.actor(c,"p3",820,1640,700,0,0,pop=False)
S.write_to_png("work/thB.png")
# C: question
S,c=base(4)
text(c,"NO COST EMI",540,340,124,WHT,ow=14,o=INK)
text(c,"SACH MEIN FREE?",540,500,108,YEL,ow=14,o=INK,rot=-.03)
s.laptop(c,540,800,1.1,.3)
s.actor(c,"g2",840,1640,460,0,0,pop=False)
S.write_to_png("work/thC.png")
im=[Image.open(f"work/th{k}.png").convert("RGB").resize((360,640)) for k in "ABC"]
o=Image.new("RGB",(1080,640));[o.paste(x,(i*360,0)) for i,x in enumerate(im)];o.save("work/th3.png")
if len(sys.argv)>1:Image.open(f"work/th{sys.argv[1]}.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
