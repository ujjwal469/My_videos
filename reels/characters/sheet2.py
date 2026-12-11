import cairo
from look2 import *
W2,H2=2220,1480
S=cairo.ImageSurface(cairo.FORMAT_RGB24,W2,H2);c=cairo.Context(S)
g=cairo.LinearGradient(0,0,0,H2);g.add_color_stop_rgb(0,.96,.95,1);g.add_color_stop_rgb(1,.86,.9,.98);c.set_source(g);c.paint()
def tile(x,y,who,k,lab,t=.32,look=(0,0)):
    rr(c,x,y,278,330,30);fill(c,WHT)
    c.save();rr(c,x,y,278,330,30);c.clip()
    person2(c,x+139,y+190+492*1.05,1.05,who,k,t,hl=(-60,140),hr=(60,140),look=look)
    c.restore();rr(c,x,y,278,330,30);col(c,INK);c.set_line_width(5);c.stroke()
    text(c,lab,x+139,y+362,30,INK,shadow=0)
text(c,"MONEY SIMPLY TOLD  •  Stickman v2 (kal ke Reel se)",W2/2,60,46,INK,shadow=0)
for row,(who,name,ks) in enumerate((("R","RAHUL",[("smile","Muskaan"),("talk","Baat karte"),("shock","Hairaan"),("worry","Pareshaan"),("think","Sochte hue"),("laugh","Haste hue")]),
                                     ("P","PRIYA",[("smile","Muskaan"),("explain","Samjhate"),("laugh","Hasti hui"),("serious","Serious"),("think","Sochti hui"),("shock","Hairaan")]))):
    y0=130+row*690
    rr(c,30,y0,380,640,36);fill(c,WHT);col(c,INK);c.set_line_width(5);rr(c,30,y0,380,640,36);c.stroke()
    person2(c,220,y0+615,.84,who,"smile",.3,hl=(-70,150),hr=(70,150))
    text(c,name,220,y0+40,44,BLU if who=="R" else PINK,shadow=0,ow=0)
    for i,(k,lab) in enumerate(ks):
        tile(450+(i%3)*330,y0+(i//3)*320-10 if False else y0+(i//3)*0,who,k,lab) if False else None
    for i,(k,lab) in enumerate(ks):tile(450+i*282 if False else 440+(i%6)*292,y0+150,who,k,lab)
S.write_to_png("stickman_v2_sheet.png");print("ok")
