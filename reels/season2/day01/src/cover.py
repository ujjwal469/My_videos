import cairo,story as s
from look import *
S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S)
s.bg(c,(.35,.6,1),(.18,.25,.75),0,21);s.rays(c,540,1000,(1,1,1),.07,0)
text(c,"SAME ₹1 LAKH...",540,330,110,WHT,ow=12,o=INK,maxw=980)
text(c,"PRIYA KE ZYADA?!",540,480,120,YEL,ow=14,o=INK,maxw=1000,rot=-.03)
s.bar(c,420,1250,200,330,(.35,.6,1),"₹2,00,000","");s.bar(c,680,1250,200,430,(.95,.35,.6),"₹2,59,374","")
s.pill(c,540,640,"SIMPLE vs COMPOUND INTEREST",48,RED)
s.actor(c,"r2",170,1650,760,0,0,pop=False);s.actor(c,"p5",920,1650,760,0,0,pop=False)
S.write_to_png("work/thumb.png")
from PIL import Image;Image.open("work/thumb.png").convert("RGB").save("out/thumbnail.jpg",quality=92)
