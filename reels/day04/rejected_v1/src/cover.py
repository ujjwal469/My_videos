# 3 thumbnail options; option B chosen (see REELS_DONE.md). Important content kept between y=260 and y=1660.
import cairo,sys
from story import *
from PIL import Image
def badge(c):
    c.save();c.translate(190,330);c.rotate(-.06);rr(c,-130,-54,260,108,30);fs(c,WHT,INK,10);text(c,"DAY 4",0,0,68,RED,ow=0);c.restore()
def optA(c):
    bg(c,(.2,.2,.42),(.08,.06,.2),(1,.8,.4),0)
    text(c,"EMI SAME",540,520,170,WHT,INK,36,rot=-.03,maxw=940);text(c,"+58 EMI?",540,720,190,YEL,INK,40,rot=-.03,maxw=960)
    rahul(c,420,1500,1.25,(150,-130),(60,120),f="shock",t=.5,old=True)
    slip(c,780,1080,.9,.1,"EMI","₹39,757",(1,.95,.8));badge(c)
def optB(c):
    bg(c,(.9,.16,.2),(.45,.03,.14),(1,.7,.45),0)
    g=cairo.RadialGradient(540,1150,40,540,1150,600);g.add_color_stop_rgba(0,1,.85,.35,.6);g.add_color_stop_rgba(1,1,.85,.35,0);c.set_source(g);c.paint()
    text(c,"EMI SAME",540,500,150,WHT,INK,30,rot=-.03,maxw=900)
    text(c,"₹22 LAKH",540,700,230,YEL,INK,44,rot=-.03,maxw=980)
    text(c,"ZYADA?",540,890,160,WHT,RED,32,rot=-.03)
    hx,hy=560,1330
    for i in range(6):note(c,hx-300+i*130,1030+18*(i%2),i*.7-.4,.7)
    c.move_to(hx-230,hy-60);c.line_to(hx,hy-250);c.line_to(hx+230,hy-60);c.close_path();fs(c,(.95,.45,.3),w=11)
    rr(c,hx+110,hy-240,60,110,6);fs(c,(.7,.3,.25),w=9)
    rr(c,hx-190,hy-70,380,300,12);fs(c,(1,.93,.78),w=11);rr(c,hx-40,hy+80,80,150,10);fs(c,(.6,.36,.22),w=8)
    rr(c,hx-160,hy-30,90,80,8);fs(c,(.55,.8,1),w=7);rr(c,hx+70,hy-30,90,80,8);fs(c,(.55,.8,1),w=7)
    rahul(c,160,1580,.8,(-60,-150),(60,-150),f="shock",t=.5);priya(c,930,1580,.8,(-60,120),(60,120),f="think",t=.5,flip=-1)
    badge(c)
def optC(c):
    bg(c,(.15,.55,.5),(.05,.3,.3),YEL,0)
    text(c,"EMI WAHI",540,520,170,WHT,INK,36,rot=-.03);text(c,"LOAN LAMBA?",540,720,150,YEL,INK,34,rot=-.03,maxw=960)
    rr(c,80,940,920,130,65);fs(c,RED,w=12);text(c,"LOAN 25 SE 30 SAAL?",540,1005,64,WHT,INK,10,maxw=840)
    rahul(c,540,1600,1.1,(-110,-150),(110,-150),f="shock",t=.5);badge(c)
for nm,f in(("A",optA),("B",optB),("C",optC)):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);f(c);S.write_to_png(f"work/c{nm}.png")
ims=[Image.open(f"work/c{n}.png").convert("RGB") for n in "ABC"]
p=Image.new("RGB",(1620,960),"white")
for i,im in enumerate(ims):p.paste(im.resize((540,960)),(i*540,0))
p.save("out/cover_options.png");ims[1].save("out/thumbnail.jpg",quality=92)
