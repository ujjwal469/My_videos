# 3 thumbnail options; option B ("₹3,500 KAHAN GAYE?") chosen is saved as out/thumbnail.jpg. Important content between y=260 and y=1660.
import cairo,story as s
from look import *
from PIL import Image
def badge(c):
    c.save();c.translate(190,330);c.rotate(-.06);rr(c,-130,-54,260,108,30);fs(c,WHT,INK,10);text(c,"DAY 4",0,0,68,RED,shadow=0);c.restore()
def A(c):
    s.bgx(c,(1,.35,.45),(.75,.1,.35),0,1)
    text(c,"PAISA BADHA",540,520,130,WHT,maxw=960);text(c,"PHIR BHI GHAATA?",540,680,112,YEL,ow=12,o=RED,maxw=980)
    s.passbook(c,300,1150,.8,"₹1,02,500",True,-.08);s.cart(c,760,1300,.7,6,tag="₹1,06,000",tagk=RED,tags=.8)
    s.R(c,170,1640,.6,"shock",.4,hl=(-90,-130),hr=(90,-130));badge(c)
def B(c):
    s.bgx(c,(.12,.15,.4),(.04,.05,.18),0,11)
    text(c,"₹3,500",540,560,230,RED,ow=16,o=WHT,maxw=960);text(c,"KAHAN GAYE?",540,760,120,WHT,maxw=960)
    s.cart(c,600,1350,.9,6,fade=(4,.15));s.R(c,170,1640,.65,"shock",.4,hl=(-90,-130),hr=(90,-130));badge(c)
def C(c):
    s.bgx(c,(.2,.8,.75),(.05,.5,.55),0,13)
    text(c,"SAVINGS MEIN",540,520,110,WHT,maxw=960);text(c,"CHUPA GHAATA?",540,680,120,YEL,ow=12,o=INK,maxw=980)
    s.passbook(c,540,1200,1.0,"₹1,02,500",False,.05);badge(c)
ims=[]
for n,f in(("A",A),("B",B),("C",C)):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);f(c);S.write_to_png(f"work/c{n}.png");ims.append(Image.open(f"work/c{n}.png").convert("RGB"))
p=Image.new("RGB",(1620,960),"white")
for i,im in enumerate(ims):p.paste(im.resize((540,960)),(i*540,0))
p.save("out/cover_options.png");ims[1].save("out/thumbnail.jpg",quality=92)
