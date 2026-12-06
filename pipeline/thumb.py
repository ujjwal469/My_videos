from folk2d.draw import *
from folk2d.human import draw_human, hpose
from folk2d.money import *
from cast import RAHUL_OLD, AMAN_OLD
c = Canvas(); c.vgrad((30,58,98),(12,24,44))
c.glow(520, 620, 520, (255, 200, 90), 0.55, 0)
draw_human(c, 430, 1130, 1.2, RAHUL_OLD, hpose(0, 1, expr="smile"), view="front", par=0)
draw_human(c, 1560, 1130, 1.15, AMAN_OLD, hpose(0, 2, expr="shock"), view="front", par=0)
coin_jar(c, 760, 860, 1.3, 40, 40, 0, par=0)
coin_jar(c, 1250, 860, 1.0, 10, 40, 0, par=0)
mtext(c, "SAME SIP", 960, 150, 150, (250,244,230), (10,16,30), 12, par=0)
mtext(c, "₹1.1 CR", 620, 380, 170, (255,196,60), (10,16,30), 12, par=0)
mtext(c, "vs", 1010, 400, 90, (250,244,230), (10,16,30), 8, par=0)
mtext(c, "₹34 L", 1400, 380, 150, (230,90,70), (10,16,30), 12, par=0)
mtext(c, "?", 1780, 560, 300, (255,196,60), (10,16,30), 14, par=0)
c.final().resize((1280,720), Image.LANCZOS).save("out/thumbnail.png")
