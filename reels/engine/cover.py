import cairo
from story import *
S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);t=.28
bg(c,(.42,.16,.78),(.16,.05,.36),WHT,0)
g=cairo.RadialGradient(540,1080,50,540,1080,650);g.add_color_stop_rgba(0,1,.75,.3,.55);g.add_color_stop_rgba(1,1,.75,.3,0);c.set_source(g);c.paint()
text(c,"EMI KE",540,455,150,WHT,INK,34,rot=-.03)
text(c,"3 BHOOT",540,625,225,YEL,INK,44,rot=-.03,maxw=930)
ghost(c,225,1010,1.15,R_,.14,"b",1,1.1,look=1)
ghost(c,850,1030,1.15,P_,.14,"g",1,1,look=-1)
for x,y,r,s in((390,860,-.5,1.2),(680,850,.5,1.2),(120,800,.4,1),(970,740,-.3,1)):note(c,x,y,r,s)
h=man(c,540,1440,1.18,(-105,-30),(95,-20),(-60,0),(60,0),"shock",.5)
phone(c,h[1][0]+10,h[1][1]-10,.85,.2)
ghost(c,215,1330,.62,Y_,.14,"f",1,look=1)
rr(c,130,1420,820,160,40);fs(c,RED,WHT,12)
text(c,"₹3,780 kha gaye!",540,1500,92,WHT,INK,18,maxw=760)
c.save();c.translate(900,365);c.rotate(.08);rr(c,-125,-52,250,104,30);fs(c,WHT,INK,10);text(c,"DAY 1",0,0,66,RED,ow=0);c.restore()
S.write_to_png("work/c.png")
from PIL import Image
im=Image.open("work/c.png").convert("RGB");im.save("out/Day01_Thumbnail.jpg",quality=94)
p=Image.new("RGB",(1080,960),"white");p.paste(im.resize((540,960)),(0,0));p.paste(im.crop((0,240,1080,1680)).resize((270,360)),(675,60));p.paste(im.crop((0,420,1080,1500)).resize((270,270)),(675,520));p.save("work/p.png")
