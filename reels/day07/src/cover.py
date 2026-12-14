# 3 thumbnail options for Day 7; option A ("₹5,000 MAANGE, ₹4,000 MILE?") chosen -> out/thumbnail.jpg. Important content between y=260 and y=1660.
import cairo,story as s
from look2 import *
from PIL import Image
def badge(c):
    c.save();c.translate(190,330);c.rotate(-.06);rr(c,-130,-54,260,108,30);fs(c,WHT,INK,10);text(c,"DAY 7",0,0,68,RED,shadow=0);c.restore()
def A(c):
    s.bgx(c,(1,.42,.3),(.8,.1,.3),0,31);s.rays(c,700,1150,(1,1,1),.07,0)
    text(c,"₹5,000 MAANGE",540,520,118,WHT,maxw=980);text(c,"₹4,000 MILE?",540,690,150,YEL,ow=14,o=INK,maxw=980,rot=-.03)
    s.note1k(c,930,1020,.75,.5);s.appphone(c,720,1200,1.0,1,.06)
    person2(c,230,1640,.78,"R","shock",0,hl=(-120,-150),hr=(130,-130));badge(c)
def B(c):
    s.bgx(c,(.1,.12,.35),(.03,.03,.15),0,32);glow(c,540,1000,500,(.7,.8,1),.25)
    text(c,"JO MILA HI NAHI",540,520,104,WHT,maxw=980);text(c,"US PAR BHI BYAAJ?",540,680,100,YEL,ow=12,o=RED,maxw=980)
    s.note1k(c,600,980,1.5,-.05,ghost=True);s.meter(c,640,1320,1.0,"₹500",lab="BYAAJ METER",run=False)
    person2(c,200,1640,.72,"R","shock",0,hl=(-120,-150),hr=(130,-130));badge(c)
def C(c):
    s.bgx(c,(.25,.85,.55),(.05,.55,.4),0,33)
    text(c,"LOAN APP KA",540,520,110,WHT,maxw=980);text(c,"ASLI KHARCHA?",540,680,120,YEL,ow=12,o=INK,maxw=980)
    rr(c,110,900,860*4/5.5,130,36);fill(c,(.1,.55,.3));text(c,"MILA ₹4,000",400,965,56,WHT,shadow=0)
    rr(c,110,1080,860,130,36);fill(c,RED);text(c,"LAUTAYA ₹5,500",540,1145,60,WHT,shadow=0)
    person2(c,850,1660,.62,"P","explain",0.2,hl=(-110,-150),hr=(90,120),flip=-1);badge(c)
ims=[]
for n,f in(("A",A),("B",B),("C",C)):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);f(c);S.write_to_png(f"work/c{n}.png");ims.append(Image.open(f"work/c{n}.png").convert("RGB"))
p=Image.new("RGB",(1620,960),"white")
for i,im in enumerate(ims):p.paste(im.resize((540,960)),(i*540,0))
p.save("out/cover_options.png");ims[0].save("out/thumbnail.jpg",quality=92)
