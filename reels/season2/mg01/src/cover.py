# MG1 thumbnail: 3 options, content between y 260 and 1660, no badge / "#", no characters
import cairo,story as s,sys
from look import *
from PIL import Image
def base(n,acc):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);s.MB(c,0,n,acc);return S,c
K=(0,0,0)
S,c=base(0,s.MINT)   # A
text(c,"1 JAN 2027 SE",540,330,100,s.GOLD,ow=10,o=K,shadow=0)
text(c,"FRAUD KA PAISA",540,470,112,WHT,ow=12,o=K,shadow=0,maxw=1000)
text(c,"WAPAS!",540,630,170,s.MINT,ow=14,o=K,shadow=0,rot=-.03)
s.upi(c,540,1130,.8,0,"REFUND","+₹17,000",s.MINT,"Bank se wapas")
s.stamp(c,760,1480,1,"SIRF 5 DIN",s.CORAL,-.1,64)
S.write_to_png("work/thA.png")
S,c=base(1,s.CORAL)  # B
text(c,"FRAUD HUA?",540,330,120,WHT,ow=12,o=K,shadow=0)
text(c,"₹25,000 TAK WAPAS",540,480,96,s.GOLD,ow=12,o=K,shadow=0,maxw=1000)
s.ring(c,540,950,280,.7,s.CORAL,36);text(c,"5",540,920,300,s.CORAL,ow=14,o=K,shadow=0);text(c,"DIN",540,1120,90,WHT,shadow=0)
text(c,"RBI KA NAYA RULE",540,1450,70,WHT,ow=8,o=K,shadow=0)
S.write_to_png("work/thB.png")
S,c=base(4,s.MINT)   # C
text(c,"₹20,000 GAYE...",540,330,110,s.CORAL,ow=12,o=K,shadow=0)
text(c,"₹17,000 WAPAS?",540,480,110,s.MINT,ow=12,o=K,shadow=0)
c.save();c.translate(540,900);rr(c,-420,-150,840,300,40);fs(c,s.GOLD,K,8);text(c,"RBI: 85% WAPAS",0,-10,100,K,shadow=0,maxw=780);c.restore()
text(c,"1 JAN 2027 SE",540,1250,90,WHT,ow=10,o=K,shadow=0)
S.write_to_png("work/thC.png")
im=[Image.open(f"work/th{k}.png").convert("RGB").resize((360,640)) for k in "ABC"]
o=Image.new("RGB",(1080,640));[o.paste(x,(i*360,0)) for i,x in enumerate(im)];o.save("work/th3.png")
if len(sys.argv)>1:Image.open(f"work/th{sys.argv[1]}.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
