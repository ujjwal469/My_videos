from folk2d.draw import *
from folk2d.human import draw_human, hpose, walk
from folk2d.money import mtext, IVORYM, GOLDM
from cast import *
c = Canvas(bg=(30,52,84)); c.vgrad((34,60,96),(20,38,64))
ppl=[("Rahul (25)",RAHUL),("Rahul (60)",RAHUL_OLD),("Aman (35)",AMAN),("Aman (60)",AMAN_OLD),("Priya",PRIYA)]
for i,(n,L) in enumerate(ppl):
    x=200+i*380
    draw_human(c,x-60,820,1.15,L,hpose(0,i,expr="smile"),view="front")
    draw_human(c,x+90,820,1.0,L,hpose(0,i,**walk(6)),view="side")
    mtext(c,n,x+10,900,44,IVORYM,(20,12,10),4)
c.final().save("work/character_sheet.png")
