import cairo,story as s
from look import *
S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S)
s.bg(c,(1,.45,.3),(.82,.12,.3),0,21);s.rays(c,540,1000,(1,1,1),.07,0)
text(c,"SOFA BECHA...",540,430,130,WHT,maxw=980);text(c,"₹5,000 GAYE?!",540,600,150,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
c.save();c.translate(800,980);c.rotate(.08);s.qr(c,0,0,300,7);c.restore();s.cross(c,800,980,1.3)
s.actor(c,"p3",330,1620,900,0,0,pop=False);s.actor(c,"g2",860,1620,420,0,0,pop=False)
rr(c,70,270,330,70,35);fs(c,INK,YEL,4);text(c,"MONEY TRAP #1",235,305,34,YEL,shadow=0);rr(c,420,270,230,70,35);fs(c,WHT,INK,4);text(c,"DAY 1/75",535,305,36,RED,shadow=0)
S.write_to_png("work/thumb.png")
from PIL import Image;Image.open("work/thumb.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
