from eng import *
from stick import draw_stick
c=Canvas("night")
for i in range(14):
    a=i*2*math.pi/14; c.poly([(560,480),(560+1800*math.cos(a),480+1800*math.sin(a)),(560+1800*math.cos(a+.2),480+1800*math.sin(a+.2))],(255,200,90,26))
draw_stick(c,460,1560,4.6,"rahul","headhold","shock",40)
X(c,"₹18,000",1290,250,250,GOLD,DK,16)
X(c,"GAYAB!",1290,540,250,CREAM,DK,16)
card(c,1200,850,1.5,-.12,(190,40,50)); X(c,"?",1620,850,280,GOLD,DK,14)
c.img.reduce(2).resize((1280,720),Image.LANCZOS).save("out/thumbnail.png")
