# 3 thumbnail options for Day 5; option A ("MINIMUM DUE KA JAAL?") chosen -> out/thumbnail.jpg. Important content between y=260 and y=1660.
import cairo,story as s
from look2 import *
from PIL import Image
def badge(c):
    c.save();c.translate(190,330);c.rotate(-.06);rr(c,-130,-54,260,108,30);fs(c,WHT,INK,10);text(c,"DAY 5",0,0,68,RED,shadow=0);c.restore()
def A(c):
    s.bgx(c,(.6,.35,1),(.3,.08,.6),0,21);s.rays(c,540,1100,(1,1,1),.06,0)
    text(c,"MINIMUM DUE",540,520,120,WHT,maxw=980);text(c,"KA JAAL?",540,680,150,YEL,ow=14,o=INK,maxw=980,rot=-.03)
    s.monster(c,700,1230,1.25,0,mouth=.9,lab="BYAAJ ₹2,000")
    for i,(x,y,r) in enumerate(((520,980,-.4),(610,940,.3),(700,960,-.1),(790,930,.5))):s.note(c,x,y,.55,r)
    person2(c,230,1640,.75,"P","shock",0,hl=(-120,-150),hr=(130,-130));badge(c)
def B(c):
    s.bgx(c,(1,.45,.3),(.85,.12,.3),0,22)
    text(c,"₹2,500 BHARE",540,520,120,WHT,maxw=980);text(c,"SIRF ₹500 GHATA?",540,680,104,YEL,ow=12,o=INK,maxw=980)
    s.pile(c,760,1420,1.1,1,"KARZ");person2(c,250,1640,.75,"P","shock",0,hl=(-120,-150),hr=(130,-130));badge(c)
def C(c):
    s.bgx(c,(.2,.8,.8),(.05,.45,.55),0,23)
    text(c,"KARZ KHATAM",540,520,120,WHT,maxw=980);text(c,"KYUN NAHI HOTA?",540,680,104,YEL,ow=12,o=RED,maxw=980)
    s.ccard(c,540,1050,1.4,-.08);person2(c,850,1640,.7,"R","worry",1,hl=(-110,-170),hr=(110,-170),flip=-1);badge(c)
ims=[]
for n,f in(("A",A),("B",B),("C",C)):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);f(c);S.write_to_png(f"work/c{n}.png");ims.append(Image.open(f"work/c{n}.png").convert("RGB"))
p=Image.new("RGB",(1620,960),"white")
for i,im in enumerate(ims):p.paste(im.resize((540,960)),(i*540,0))
p.save("out/cover_options.png");ims[0].save("out/thumbnail.jpg",quality=92)
