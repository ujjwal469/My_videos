import cairo
from story import *
S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);t=.28
bg(c,(.85,.12,.2),(.42,.03,.12),(1,.75,.5),0)
g=cairo.RadialGradient(540,1000,50,540,1000,650);g.add_color_stop_rgba(0,1,.85,.4,.55);g.add_color_stop_rgba(1,1,.85,.4,0);c.set_source(g);c.paint()
text(c,"₹30,000",540,475,210,YEL,INK,44,rot=-.03,maxw=900)
text(c,"REFUND LOCK?",540,650,140,WHT,INK,34,rot=-.03,maxw=940)
safe(c,640,1080,1.05,glow=.5,amt=None,shut=0)
padlock(c,640,1120,.95,1)
cal(c,840,780,.5,r=.14)
rahul(c,190,1440,.95,(-80,-120),(80,-120),(-60,0),(60,0),f="shock",t=.5);priya(c,965,1440,.78,(-60,120),(60,120),f="smile",t=.5,flip=-1)
rr(c,130,1440,820,150,40);fs(c,INK,WHT,12)
text(c,"31 Dec ke baad?",540,1515,86,YEL,INK,0,maxw=760)
c.save();c.translate(170,290);c.rotate(-.06);rr(c,-125,-52,250,104,30);fs(c,WHT,INK,10);text(c,"DAY 3",0,0,66,RED,ow=0);c.restore()
S.write_to_png("work/c.png")
from PIL import Image
im=Image.open("work/c.png").convert("RGB");im.save("out/thumbnail.jpg",quality=92)
p=Image.new("RGB",(1080,960),"white");p.paste(im.resize((540,960)),(0,0));p.paste(im.crop((0,240,1080,1680)).resize((270,360)),(675,60));p.paste(im.crop((0,420,1080,1500)).resize((270,270)),(675,520));p.save("out/cover_preview.png")
