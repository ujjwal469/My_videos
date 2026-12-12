# Stickman v2 (owner: stay stickman, make it better) — Rahul & Priya with real clothes, ears, hair, nose, jeans and shoes.
# Same API as look.py person(): person2(c,x,y,s,who,k,t,hl,hr,fl,fr,flip,rot,bob,look)
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","day04","src"))
from look import *
lerp=lambda a,b,t:a+(b-a)*t
DENIM=(.2,.3,.55);DENIM_D=(.14,.2,.4);SHIRT=(.55,.72,.98);SHIRT_D=(.38,.55,.88);TEE=(1,1,1);KURTI=(.98,.55,.7);KURTI_D=(.88,.4,.56)
CAP=(.14,.24,.5);CAP_B=(.1,.18,.4);SAND=(.6,.4,.25)
def face2(c,k,t,look=(0,0),who="R"):
    lx,ly=look
    for s in(-1,1):ell(c,s*50,26,16,9);fill(c,BLUSH,.3)
    for s in(-1,1):
        ex=s*32
        if k in("joy","laugh"):
            c.set_line_width(8);c.set_line_cap(1);col(c,INK);c.new_sub_path();c.arc(ex,0,14,math.pi*1.1,math.pi*1.9);c.stroke();continue
        if k!="shock" and (t+(0.7 if who=="P" else 0))%3.4<.12:
            # blink (v2.1, Day 5): closed lids for ~4 frames every 3.4 s
            c.set_line_width(7);c.set_line_cap(1);col(c,INK);c.new_sub_path();c.arc(ex,-6,14,math.pi*.15,math.pi*.85);c.stroke();continue
        big=1.22 if k=="shock" else 1
        ell(c,ex,-4,14*big,18*big);fs(c,WHT,INK,5)
        circ(c,ex+lx*5,-1+ly*5,8.5*big);fill(c,(.25,.15,.1));circ(c,ex+lx*5,-1+ly*5,4.5*big);fill(c,INK);circ(c,ex+lx*5+3,-5+ly*5,3);fill(c,WHT)
    c.set_line_width(8 if who=="R" else 6.5);c.set_line_cap(1);col(c,(.15,.1,.08))
    for s in(-1,1):
        if k=="shock":c.move_to(s*16,-42);c.curve_to(s*24,-54,s*40,-54,s*48,-44)
        elif k in("worry","sad"):c.move_to(s*14,-40);c.line_to(s*46,-30)
        elif k=="think":
            dy=-9 if s>0 else 0;c.move_to(s*16,-34+dy);c.line_to(s*46,-38+dy)
        elif k=="serious":c.move_to(s*14,-33);c.line_to(s*46,-36)
        else:c.move_to(s*16,-35);c.curve_to(s*24,-44,s*38,-44,s*46,-37)
        c.stroke()
    # nose
    col(c,(.55,.35,.28));c.set_line_width(5);c.move_to(-2,6);c.curve_to(-8,18,-4,22,6,20);c.stroke()
    lip=(.7,.25,.3) if who=="P" else (.55,.18,.2)
    if k in("talk","explain"):
        o=.3+.7*abs(math.sin(t*13));ell(c,0,40,16,5+12*o);fs(c,lip,INK,5)
        if o>.5:c.rectangle(-9,40-(5+12*o)+3,18,5);fill(c,WHT)
    elif k in("joy","laugh"):
        c.move_to(-26,32);c.curve_to(-18,62,18,62,26,32);c.close_path();fs(c,lip,INK,5)
        c.move_to(-19,34);c.line_to(19,34);c.line_to(16,41);c.line_to(-16,41);c.close_path();fill(c,WHT)
    elif k=="shock":ell(c,0,44,13,18);fs(c,lip,INK,5)
    elif k in("worry","sad"):c.move_to(-18,46);c.curve_to(-8,36,8,36,18,46);col(c,INK);c.set_line_width(7);c.stroke()
    elif k in("think","serious"):c.move_to(-14,40);c.line_to(16,38);col(c,INK);c.set_line_width(7);c.stroke()
    else:c.move_to(-20,34);c.curve_to(-10,46,10,46,20,34);col(c,INK);c.set_line_width(7);c.stroke()
def person2(c,x,y,s,who,k="smile",t=0,hl=(-80,150),hr=(80,150),fl=(-36,0),fr=(36,0),flip=1,rot=0,bob=0,look=(0,0)):
    c.save();ell(c,x,y+8,90*s,16*s);fill(c,(0,0,0),.18);c.restore()
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s);c.set_line_cap(1);c.set_line_join(1)
    hip=(0,-205+bob);sh=(0,-385+bob)
    legs=[];arms=[]
    for q,sg in((fl,1),(fr,-1)):a=(hip[0]+sg*-20,hip[1]);kn,e=ik(a,q,106,sg);legs.append((a,kn,e))
    for q,sg in((hl,1),(hr,-1)):a=(sh[0]-sg*50,sh[1]+22);kn,e=ik(a,(a[0]+q[0],a[1]+q[1]),98,sg);arms.append((a,kn,e))
    def seg(p,q,w,k,ow=0):
        if ow:col(c,WHT);c.set_line_width(w+ow);c.move_to(*p);c.line_to(*q);c.stroke()
        col(c,k);c.set_line_width(w);c.move_to(*p);c.line_to(*q);c.stroke()
    # ponytail behind head (Priya)
    hy=-492+bob
    if who=="P":
        sw=8*math.sin(t*3)
        c.move_to(-40,hy-40);c.curve_to(-110+sw,hy+10,-100+sw,hy+120,-70+sw,hy+170);c.curve_to(-60+sw,hy+120,-50,hy+40,-20,hy-30);c.close_path();fs(c,HAIR,INK,7)
    # legs: jeans with white sticker edge, shoes
    for a,b,e in legs:
        for w,kk in((46,WHT),(36,INK),(26,DENIM)):
            col(c,kk);c.set_line_width(w);c.move_to(*a);c.line_to(*b);c.line_to(*e);c.stroke()
    for a,b,e in legs:
        d=1 if e[0]>=0 else -1
        if who=="R":rr(c,e[0]-26+d*10,e[1]-20,56,26,12);fs(c,WHT,INK,6);c.rectangle(e[0]-26+d*10,e[1]+2,56,5);fill(c,(.8,.8,.85))
        else:ell(c,e[0]+d*10,e[1]-4,26,10);fs(c,SAND,INK,5);ell(c,e[0]+d*6,e[1]-10,14,8);fs(c,SKIN,INK,4)
    # torso
    if who=="R":
        c.move_to(-60,sh[1]);c.curve_to(-66,sh[1]+70,-60,hip[1]-30,-58,hip[1]+16);c.line_to(58,hip[1]+16);c.curve_to(60,hip[1]-30,66,sh[1]+70,60,sh[1]);c.curve_to(30,sh[1]-20,-30,sh[1]-20,-60,sh[1]);c.close_path()
        col(c,WHT);c.set_line_width(14);c.stroke_preserve();fs(c,SHIRT,INK,7)
        c.move_to(-26,sh[1]-10);c.line_to(26,sh[1]-10);c.line_to(20,hip[1]+16);c.line_to(-20,hip[1]+16);c.close_path();fs(c,TEE,INK,5)
        for d in(-1,1):c.move_to(d*26,sh[1]-10);c.line_to(d*44,sh[1]+30);c.line_to(d*18,sh[1]+16);c.close_path();fs(c,SHIRT_D,INK,5)
        rr(c,-60,hip[1]+6,120,14,6);fill(c,(.35,.22,.15))
        rr(c,24,sh[1]+50,26,24,4);col(c,INK,.5);c.set_line_width(4);c.stroke()
    else:
        c.move_to(-58,sh[1]);c.curve_to(-64,sh[1]+80,-72,hip[1]+20,-80,hip[1]+70);c.line_to(80,hip[1]+70);c.curve_to(72,hip[1]+20,64,sh[1]+80,58,sh[1]);c.curve_to(30,sh[1]-20,-30,sh[1]-20,-58,sh[1]);c.close_path()
        col(c,WHT);c.set_line_width(14);c.stroke_preserve();fs(c,KURTI,INK,7)
        c.move_to(-22,sh[1]-10);c.line_to(0,sh[1]+30);c.line_to(22,sh[1]-10);col(c,INK);c.set_line_width(5);c.stroke()
        for i in range(5):circ(c,0,sh[1]+44+i*16,3.5);fill(c,KURTI_D)
        for d in(-1,1):c.move_to(d*76,hip[1]+66);c.line_to(d*60,hip[1]+10);col(c,KURTI_D);c.set_line_width(4);c.stroke()
    # arms: sleeve (upper) + forearm + hand
    slv=SHIRT if who=="R" else KURTI
    for a,b,e in arms:
        mid=(lerp(a[0],b[0],.85 if who=="R" else .6),lerp(a[1],b[1],.85 if who=="R" else .6))
        for w,kk in((40,WHT),(30,INK)):col(c,kk);c.set_line_width(w);c.move_to(*a);c.line_to(*b);c.line_to(*e);c.stroke()
        col(c,SKIN);c.set_line_width(20);c.move_to(*b);c.line_to(*e);c.stroke();c.move_to(*mid);c.line_to(*b);c.stroke()
        col(c,slv);c.set_line_width(22);c.move_to(*a);c.line_to(*mid);c.stroke()
        circ(c,e[0],e[1],17);fs(c,SKIN,INK,5)
    # neck + head
    rr(c,-14,sh[1]-40,28,40,8);fill(c,SKIN)
    circ(c,0,hy,104);fill(c,WHT)
    for d in(-1,1):ell(c,d*92,hy+10,16,22);fs(c,SKIN,INK,6)
    circ(c,0,hy,92);fs(c,SKIN,INK,8)
    if who=="R":
        for d in(-1,1):c.move_to(d*90,hy-30);c.curve_to(d*94,hy,d*86,hy+10,d*80,hy+16);c.line_to(d*74,hy-30);c.close_path();fill(c,HAIR)
    else:
        c.move_to(-96,hy+6);c.curve_to(-108,hy-120,108,hy-120,96,hy+6);c.curve_to(80,hy-50,30,hy-80,0,hy-66);c.curve_to(-30,hy-80,-80,hy-50,-96,hy+6);c.close_path();fs(c,HAIR,INK,7)
        for d in(-1,1):circ(c,d*92,hy+36,5);fs(c,YEL,INK,3)
    c.save();c.translate(0,hy+10);face2(c,k,t,look,who);c.restore()
    if who=="R":
        c.move_to(-96,hy-26);c.curve_to(-92,hy-136,92,hy-136,96,hy-26);c.close_path();fs(c,CAP,INK,8)
        c.move_to(-60,hy-110);c.curve_to(-20,hy-128,20,hy-128,60,hy-110);col(c,(1,1,1),.18);c.set_line_width(6);c.stroke()
        c.move_to(36,hy-40);c.curve_to(104,hy-48,156,hy-34,166,hy-20);c.curve_to(116,hy-22,66,hy-24,36,hy-22);c.close_path();fs(c,CAP_B,INK,7)
        circ(c,0,hy-124,9);fs(c,CAP_B,INK,4)
    else:
        c.save();c.translate(-58,hy-70)
        for d in(-1,1):c.move_to(0,0);c.line_to(d*30,-20);c.line_to(d*30,20);c.close_path();fs(c,PINK,INK,5)
        circ(c,0,0,9);fs(c,PINK,INK,4);c.restore()
    c.restore()
    return [(x+flip*s*e[0],y+s*e[1]) for a,b,e in arms]
def headshot(c,x,y,s,who,k,t=.3,look=(0,0)):
    c.save();c.translate(x,y);c.scale(s,s);c.translate(0,492)
    # crop: draw only head+shoulders by clipping
    c.restore()
