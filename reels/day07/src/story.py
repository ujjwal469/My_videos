# Day 7 (instant loan app: fee pehle kati, byaaj poore ₹5,000 par) — stickman v2.1 (person2, look2.py), mobile-repair-shop story,
# new bright background every 1.5-3 s, "aha" = ghost ₹1,000 note (never received) with a running BYAAJ meter; bars MILA ₹4,000 vs LAUTAYA ₹5,500.
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","characters"))
from look2 import *
import json
FPS=30
D=json.load(open("work/t.json"));CH=D["chunks"];LN=D["lines"];N=round(D["dur"]*FPS)
T=lambda k:CH[k]["w"][0][1]
eo=lambda t:1-(1-cl(t))**3
def bk(t):
    t=cl(t)
    if t<=0:return .01
    t-=1;return t*t*(2.9*t+1.9)+1
def speaking(t,who):return any(sp==who and a<=t<=b for sp,a,b in LN)
def R(c,x,y,s,k="smile",t=0,**kw):
    if speaking(t,"R") and k in("smile","explain","joy","think","serious"):k="talk"
    return person2(c,x,y,s,"R",k,t,**kw)
def P(c,x,y,s,k="smile",t=0,**kw):
    if speaking(t,"P") and k in("smile","explain","joy","think","serious"):k="explain"
    return person2(c,x,y,s,"P",k,t,**kw)
PUR=(.55,.3,.95);ORG=(1,.55,.15);TEAL=(.1,.75,.7);NOTE=(.62,.86,.62);NOTE_D=(.35,.65,.4)
# ---------- backgrounds ----------
def bgx(c,a,b,t,seed=1,shapes=True):
    grad(c,a,b)
    if shapes:
        rd=random.Random(seed)
        for i in range(7):
            x=rd.random()*W;y=200+rd.random()*1300;r=60+rd.random()*160
            circ(c,x+30*math.sin(t*.8+i),y+30*math.cos(t*.6+i),r);fill(c,(1,1,1),.07)
    glow(c,540,820,700,(1,1,1),.18)
def rays(c,x,y,k,a,t,n=14):
    c.save();c.translate(x,y);c.rotate(t*.25)
    for i in range(n):
        c.move_to(0,0);c.arc(0,0,1400,i*2*math.pi/n,i*2*math.pi/n+math.pi/n);c.close_path();col(c,k,a);c.fill()
    c.restore()
def floor(c,k,y=1360):
    c.rectangle(0,y,W,H-y);fill(c,k);c.rectangle(0,y,W,8);fill(c,(0,0,0),.12)
def metro(c,t,k1=(.75,.93,.95),k2=(.5,.8,.85),speed=1):
    grad(c,k1,k2)
    # windows with moving city
    for i in range(3):
        x=60+i*340;rr(c,x,330,300,330,26);fs(c,(.55,.8,1),INK,8)
        c.save();rr(c,x+8,338,284,314,20);c.clip()
        off=(t*260*speed)%400
        for j in range(-1,4):
            bx=x+j*130-off%130+(i*37)%130;hh=80+((j+i*3)%4)*45
            c.rectangle(bx,652-hh,90,hh);col(c,(.35,.5,.75),.7);c.fill()
            for q in range(3):c.rectangle(bx+15+q*25,652-hh+20,12,14);col(c,(1,.95,.6),.8);c.fill()
        c.restore()
    # handrail + straps
    c.rectangle(0,250,W,16);fill(c,(.75,.75,.8));c.rectangle(0,250,W,16);col(c,INK);c.set_line_width(4);c.stroke()
    for i in range(6):
        x=90+i*180;sw=8*math.sin(t*2+i)
        col(c,INK);c.set_line_width(6);c.move_to(x,266);c.line_to(x+sw,300);c.stroke();circ(c,x+sw,320,22);col(c,(.95,.7,.2));c.set_line_width(9);c.stroke()
    # poles + floor
    for x in(40,1040):c.rectangle(x-9,266,18,1100);fill(c,(.82,.82,.88));c.rectangle(x-9,266,18,1100);col(c,INK);c.set_line_width(4);c.stroke()
    floor(c,(.45,.5,.6))
def assume(c):
    rr(c,70,298,940,50,25);fill(c,(0,0,0),.4)
    text(c,"Maan lo: loan ₹5,000 | fee ₹1,000 pehle kati | byaaj 10% ek mahine ka, poore ₹5,000 par",540,323,22,WHT,shadow=0,maxw=900)
def daylab(c):
    rr(c,80,226,250,54,27);fs(c,INK,WHT,4);text(c,"DAY 7/90",205,253,30,YEL,shadow=0)
# ---------- props ----------
def note(c,x,y,s=1,rot=0,lab="₹500",a=1):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-110,-55,220,110,12);col(c,NOTE,a);c.fill_preserve();col(c,INK,a);c.set_line_width(6);c.stroke()
    rr(c,-92,-40,184,80,8);col(c,NOTE_D,.6*a);c.set_line_width(3);c.stroke()
    circ(c,0,0,28);col(c,(.82,.96,.8),a);c.fill()
    c.restore();text(c,lab,x,y,40,INK,shadow=0,rot=rot) if s>.6 else None
def ccard(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-170,-105,340,210,24);g=cairo.LinearGradient(-170,-105,170,105);g.add_color_stop_rgb(0,.2,.3,.85);g.add_color_stop_rgb(1,.55,.25,.9);c.set_source(g);c.fill_preserve();col(c,INK);c.set_line_width(7);c.stroke()
    rr(c,-130,-50,60,44,8);fs(c,(1,.85,.35),INK,4)
    text(c,"CREDIT CARD",-10,-72,26,WHT,al="l",shadow=0)
    text(c,"•••• 4821",-130,30,30,WHT,al="l",shadow=0)
    c.restore()
def laptop(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-170,-230,340,220,16);fs(c,(.25,.25,.32),INK,8);rr(c,-150,-212,300,184,8);g=cairo.LinearGradient(0,-212,0,-28);g.add_color_stop_rgb(0,.35,.8,1);g.add_color_stop_rgb(1,.6,.4,1);c.set_source(g);c.fill()
    c.move_to(-210,-6);c.line_to(210,-6);c.line_to(240,30);c.line_to(-240,30);c.close_path();fs(c,(.75,.76,.82),INK,8)
    c.restore()
def bill(c,x,y,s=1,hl=0,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-290,-290,580,580,20);fs(c,WHT,INK,8)
    rr(c,-290,-290,580,90,20);fill(c,(.2,.3,.85));text(c,"CREDIT CARD BILL",0,-245,42,WHT,shadow=0)
    text(c,"Total due",-250,-130,36,(.4,.4,.5),al="l",shadow=0);text(c,"₹50,000",250,-130,46,INK,al="r",shadow=0)
    if hl>0:
        rr(c,-270,-40,540,100,20);col(c,YEL,cl(hl));c.fill()
    text(c,"Minimum due",-250,10,36,(.4,.4,.5) if hl<=0 else INK,al="l",shadow=0);text(c,"₹2,500",250,10,48,RED,al="r",shadow=0)
    for i in range(3):rr(c,-250,120+i*50,500-i*100,16,8);fill(c,(.85,.86,.92))
    c.restore()
def monster(c,x,y,s,t,mouth=.3,lab="BYAAJ",shadow=False):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    w=1+.04*math.sin(t*6)
    c.move_to(-160*w,120)
    for i in range(9):c.line_to(-160*w+i*40*w,120+(18 if i%2 else 0))
    c.curve_to(170*w,40,180*w,-200,0,-210);c.curve_to(-180*w,-200,-170*w,40,-160*w,120);c.close_path()
    if shadow:fill(c,(0,0,0),.55);text(c,"?",0,-60,170,WHT,shadow=0);c.restore();return
    fs(c,PUR,INK,9)
    for d in(-1,1):
        c.move_to(d*60,-180);c.line_to(d*95,-265);c.line_to(d*110,-170);c.close_path();fs(c,(.45,.22,.8),INK,6)
        ell(c,d*55,-95,34,40);fs(c,WHT,INK,6);circ(c,d*55+8*math.sin(t*2),-88,15);fill(c,INK)
        c.move_to(d*20,-145);c.line_to(d*85,-130);col(c,INK);c.set_line_width(9);c.stroke()
    mo=12+70*cl(mouth)
    ell(c,0,10,95,mo);fs(c,(.35,.05,.15),INK,7)
    if mo>20:
        for i in range(-3,4):c.move_to(i*24-9,10-mo*.9);c.line_to(i*24+9,10-mo*.9);c.line_to(i*24,10-mo*.9+22);c.close_path();fill(c,WHT)
    c.restore();pill(c,x,y+s*175,lab,int(46*max(.6,s)),PUR)
def pile(c,x,y,s,h=1,lab="KARZ ₹50,000",k=RED):
    c.save();c.translate(x,y);c.scale(s,s)
    n=int(round(9*h))
    for i in range(n):
        dx=10*math.sin(i*1.7);rr(c,-150+dx,-60-i*44,300,48,10);fs(c,(1,.96,.9) if i%2 else (.95,.9,.82),INK,6)
        rr(c,-120+dx,-46-i*44,140,8,4);fill(c,(.6,.6,.7))
    c.restore();pill(c,x,y+40*s,lab,int(44*max(.7,s)),k)
def calendar(c,x,y,s,lab,stamp=0):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-110,-120,220,240,18);fs(c,WHT,INK,7);rr(c,-110,-120,220,66,18);fill(c,RED);c.rectangle(-110,-70,220,16);fill(c,RED)
    text(c,lab,0,-88,34,WHT,shadow=0)
    if stamp>0:
        c.save();c.rotate(-.2);c.scale(.6+.4*bk(stamp),.6+.4*bk(stamp));rr(c,-90,-20,180,90,14);col(c,RED,.9);c.set_line_width(8);c.stroke();text(c,"3.5%",0,25,54,RED,shadow=0);c.restore()
    c.restore()
def phone(c,x,y,s,rot=0,screen=(.35,.75,1)):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-60,-115,120,230,20);fs(c,INK,WHT,6);rr(c,-48,-96,96,180,10);fill(c,screen);c.restore()
def shield(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(0,-150);c.curve_to(90,-120,130,-120,140,-110);c.curve_to(140,30,90,110,0,160);c.curve_to(-90,110,-140,30,-140,-110);c.curve_to(-130,-120,-90,-120,0,-150);c.close_path();fs(c,(.25,.8,.5),INK,8)
    c.move_to(-50,0);c.line_to(-10,45);c.line_to(60,-50);col(c,WHT);c.set_line_width(22);c.stroke();c.restore()
def stamp(c,x,y,s,txt,k=RED,rot=-.15):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);font(c,60);e=c.text_extents(txt);w=e.x_advance+60
    rr(c,-w/2,-55,w,110,16);col(c,k);c.set_line_width(10);c.stroke();text(c,txt,0,0,60,k,shadow=0);c.restore()
def heart(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,40);c.curve_to(-90,-20,-50,-90,0,-45);c.curve_to(50,-90,90,-20,0,40);c.close_path();fs(c,RED,INK,6);c.restore()
def wiggle(t,a=1):return a*math.sin(t*9)
# ---------------- Day 7 props ----------------
def pricetag(c,x,y,s,txt,k=WHT,rot=0):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.move_to(-170,-70);c.line_to(170,-70);c.line_to(220,0);c.line_to(170,70);c.line_to(-170,70);c.close_path();fs(c,k,INK,8)
    circ(c,170,0,12);fs(c,WHT,INK,5);text(c,txt,-10,0,64,INK if k!=RED else WHT,shadow=0,maxw=320);c.restore()
NOTE1K=(1,.72,.82);NOTE1K_D=(.85,.45,.6)
def note1k(c,x,y,s=1,rot=0,lab="₹1,000",a=1,ghost=False):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-120,-58,240,116,12)
    if ghost:
        col(c,WHT,.18*a);c.fill_preserve();c.set_dash([18,12]);col(c,WHT,.95*a);c.set_line_width(7);c.stroke();c.set_dash([])
    else:
        col(c,NOTE1K,a);c.fill_preserve();col(c,INK,a);c.set_line_width(6);c.stroke()
        rr(c,-100,-42,200,84,8);col(c,NOTE1K_D,.6*a);c.set_line_width(3);c.stroke();circ(c,0,0,30);col(c,(1,.88,.92),a);c.fill()
    c.restore()
    if s>.55:text(c,lab,x,y,int(44*s),WHT if ghost else INK,shadow=0,rot=rot)
def appphone(c,x,y,s,state=0,rot=0,u=0):
    # state 0: LOAN APPROVED ₹5,000 ; 1: credited ₹4,000 ; 2: fee line highlighted
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-190,-290,380,580,40);fs(c,INK,WHT,8);rr(c,-170,-262,340,520,24);fill(c,(.96,.97,1))
    rr(c,-170,-262,340,90,24);fill(c,(.2,.75,.45));c.rectangle(-170,-200,340,28);fill(c,(.2,.75,.45))
    text(c,"QUICK LOAN",0,-222,30,WHT,shadow=0,maxw=230)
    if state==0:
        text(c,"APPROVED!",0,-110,38,(.2,.6,.35),shadow=0);text(c,"₹5,000",0,-30,72,INK,shadow=0,maxw=240)
        rr(c,-100,60,200,70,35);fill(c,(.2,.75,.45));text(c,"GET MONEY",0,95,28,WHT,shadow=0)
    else:
        text(c,"Loan",-150,-120,30,(.4,.4,.5),al="l",shadow=0);text(c,"₹5,000",150,-120,34,INK,al="r",shadow=0)
        if state==2:rr(c,-162,-84,324,60,14);col(c,YEL,cl(u*3));c.fill()
        text(c,"Fee",-150,-54,30,(.4,.4,.5) if state<2 else INK,al="l",shadow=0);text(c,"-₹1,000",150,-54,34,RED,al="r",shadow=0)
        c.rectangle(-150,-14,300,4);fill(c,(.8,.8,.85))
        text(c,"Mila",-150,30,30,(.4,.4,.5),al="l",shadow=0);text(c,"₹4,000",150,30,38,(.15,.6,.35),al="r",shadow=0)
        text(c,"Lautana",-150,110,30,(.4,.4,.5),al="l",shadow=0);text(c,"₹5,500",150,110,34,RED,al="r",shadow=0)
    c.restore()
def shop(c,t,k1=(.55,.85,1),k2=(.3,.6,.95)):
    grad(c,k1,k2)
    # sign
    rr(c,180,380,720,110,24);fs(c,(1,.85,.3),INK,8);text(c,"MOBILE REPAIR",540,435,62,INK,shadow=0)
    for i in range(6):
        b=.5+.5*math.sin(t*6+i);circ(c,220+i*128,505,10);fill(c,(1,1,.6) if b>.5 else (1,.6,.3))
    # shelves with phones
    for r in range(2):
        y=640+r*230;c.rectangle(60,y,960,18);fill(c,(.55,.35,.2));c.rectangle(60,y,960,18);col(c,INK);c.set_line_width(4);c.stroke()
        for i in range(7):
            x=120+i*135;h=110;rr(c,x-34,y-h-4,68,h,12);fs(c,(.15,.15,.22),INK,4)
            rr(c,x-26,y-h+6,52,h-22,6);fill(c,[(.4,.8,1),(1,.6,.7),(.6,1,.6),(1,.85,.4)][(i+r)%4])
    # counter
    c.rectangle(0,1180,W,260);fill(c,(.85,.55,.3));c.rectangle(0,1180,W,24);fill(c,(.65,.4,.2))
    floor(c,(.45,.4,.5),1440)
def cracked(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-70,-130,140,260,22);fs(c,INK,WHT,6);rr(c,-56,-112,112,214,12);fill(c,(.3,.4,.55))
    col(c,WHT);c.set_line_width(4)
    for a,b in(((-40,-80),(10,-10)),((10,-10),(50,-60)),((10,-10),(-20,60)),((-20,60),(30,95)),((10,-10),(55,30))):c.move_to(*a);c.line_to(*b)
    c.stroke();c.restore()
def scissors(c,x,y,s,o):
    c.save();c.translate(x,y);c.scale(s,s)
    for d in(-1,1):
        c.save();c.rotate(d*o*.4);c.move_to(0,0);c.line_to(170,d*10);c.line_to(170,d*-6);c.close_path();fs(c,(.85,.87,.92),INK,5)
        circ(c,-55,d*35,32);col(c,RED);c.set_line_width(14);c.stroke();c.restore()
    c.restore()
def meter(c,x,y,s,val,lab="BYAAJ METER",run=True,t=0):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-200,-110,400,220,30);fs(c,(.15,.15,.25),YEL,8)
    text(c,lab,0,-62,32,YEL,shadow=0)
    rr(c,-160,-25,320,100,16);fill(c,(.05,.2,.08));text(c,val,0,25,64,(.4,1,.5),shadow=0,maxw=300)
    if run and int(t*4)%2:circ(c,165,-62,12);fill(c,RED)
    c.restore()
def xmark(c,x,y,s):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);col(c,WHT);c.set_line_width(70);c.set_line_cap(1)
    c.move_to(-110,-110);c.line_to(110,110);c.move_to(110,-110);c.line_to(-110,110);c.stroke()
    col(c,RED);c.set_line_width(48);c.move_to(-110,-110);c.line_to(110,110);c.move_to(110,-110);c.line_to(-110,110);c.stroke();c.restore()
def stack(c,x,y,n,s=.6,ghost_last=False,dy=-38):
    for i in range(n):note1k(c,x+6*math.sin(i*1.7),y+i*dy,s,.04*math.sin(i*2.3),lab="" ,ghost=(ghost_last and i==n-1))
# ---------------- shots ----------------
def s_hook(c,u,t):
    bgx(c,(1,.42,.3),(.8,.1,.3),t,1);rays(c,700,1000,(1,1,1),.07,t)
    text(c,"₹5,000 KA LOAN...",540,420,104,WHT,maxw=980)
    text(c,"HAATH MEIN",540,560,92,YEL,ow=12,o=INK,maxw=960)
    text(c,"SIRF ₹4,000?!",540,700,140,YEL,ow=14,o=RED,maxw=980,rot=-.03)
    q=(t*.8)%1.0
    note1k(c,lerp(820,990,eo(q)),lerp(1180,1120,q),.55,q*1.2,a=1-q*.5)
    appphone(c,740,1070,.85+.02*math.sin(t*5),0,.08)
    R(c,250,1400,1.0,"shock",t,hl=(-140,-150),hr=(150,-130),bob=5*math.sin(t*25))
    daylab(c)
def s_haath(c,u,t):
    bgx(c,(.3,.12,.5),(.12,.05,.28),t,2);daylab(c)
    text(c,"GINO...",540,430,90,WHT,maxw=960)
    n=min(4,int(u*3.4)+1)
    for i in range(5):
        x=165+i*187;y=820
        if i<n:note1k(c,x,y,.74,(i-2)*.06,lab="₹1,000")
        elif i==4 and u>1.0:note1k(c,x,y,.74,.1,ghost=True,lab="?")
    if n==4:pill(c,460,1010,f"= ₹4,000",64,GRN)
    if u>1.0:text(c,"₹1,000 KAHAN?",540,600,84,YEL,ow=10,o=INK,maxw=960,rot=.03*math.sin(t*16))
    R(c,820,1400,.85,"worry",t,hl=(-110,-170),hr=(110,-170),flip=-1)
def s_lautana(c,u,t):
    shop(c,t);daylab(c)
    cracked(c,540,1110,.7)
    R(c,250,1430,.95,"sad",t,hl=(120,-60),hr=(80,140))
    P(c,830,1430,.95,"think",t,hl=(-120,-80),hr=(90,140),flip=-1)
    q=bk(u*3);pill(c,780,700,"LAUTANA KITNA?",int(58*q)+1,PUR) if q>.1 else None
def s_5500(c,u,t):
    bgx(c,(1,.6,.2),(.95,.3,.15),t,3);daylab(c)
    text(c,"AGLE MAHINE",540,430,96,WHT,ow=10,o=INK,maxw=960)
    cs=1.2*bk(u*3)+.01;calendar(c,300,820,cs,"30 DIN")
    if cs>.6:text(c,"30",300,850,int(110*cs),INK,shadow=0)
    stamp(c,720,800,bk((u-.4)*3)*1.4,"₹5,500",RED,.12)
    R(c,820,1400,.8,"sad",t,hl=(-90,140),hr=(90,140),flip=-1)
def s_fee(c,u,t):
    bgx(c,(.25,.75,1),(.1,.4,.85),t,4);daylab(c)
    text(c,"₹1,000 PEHLE HI KATA!",540,430,82,YEL,ow=10,o=INK,maxw=980)
    stack(c,400,1010,4,.75)
    o=abs(math.sin(t*9))*cl(1.2-u*1.3)
    q=eo(cl(u*1.6-.25));note1k(c,lerp(400,780,q),lerp(1010-4*38,700,q),.75,q*.6)
    scissors(c,lerp(160,560,eo(u*1.5)),lerp(860,870,eo(u)),.9,o)
    if q>.95:pill(c,780,830,"FEE",44,RED)
    P(c,860,1410,.8,"explain",t,hl=(-150,-160),hr=(90,140),flip=-1)
def s_processing(c,u,t):
    bgx(c,(1,.82,.25),(1,.55,.15),t,5);rays(c,540,850,(1,1,1),.08,t);daylab(c)
    text(c,"PROCESSING FEE",540,420,104,WHT,ow=12,o=INK,maxw=980)
    if t>T(9)-.1:pill(c,540,560,"= loan dene ki fees",50,INK)
    appphone(c,640,1000,.95,2,-.04,u)
    P(c,200,1410,.8,"explain",t,hl=(170,-150),hr=(80,140))
def s_byaaj(c,u,t):
    bgx(c,(1,.45,.7),(.75,.2,.55),t,6);daylab(c)
    text(c,"BYAAJ =",540,420,104,WHT,maxw=960);text(c,"UDHAAR KA KIRAYA",540,550,84,YEL,ow=10,o=INK,maxw=980)
    # note living in a small rented house
    c.save();c.translate(600,930);sc=bk(u*2.5)+.01;c.scale(sc,sc)
    c.move_to(-200,-20);c.line_to(0,-190);c.line_to(200,-20);c.close_path();fs(c,RED,INK,8)
    rr(c,-170,-20,340,240,10);fs(c,(1,.95,.85),INK,8);c.restore()
    if sc>.6:note1k(c,600,1030,.7*sc,0,lab="UDHAAR")
    pricetag(c,820,760,.6*bk((u-.6)*3),"KIRAYA",YEL,-.15)
    R(c,200,1410,.8,"think",t,hl=(-80,150),hr=(160,-90))
def s_4000q(c,u,t):
    bgx(c,(.2,.8,.6),(.05,.5,.45),t,7);daylab(c);assume(c)
    text(c,"₹4,000 PAR?",540,450,120,WHT,ow=12,o=INK,maxw=980)
    stack(c,420,1060,4,.8)
    meter(c,760,780,.8*bk(u*3)+.01,"BYAAJ ?",run=False)
    R(c,840,1410,.8,"think",t,hl=(-160,-120),hr=(80,140),flip=-1)
def s_nahi(c,u,t):
    bgx(c,(.95,.25,.45),(.6,.05,.3),t,8);daylab(c)
    xmark(c,540,700,bk(u*3)*1.0)
    text(c,"NAHI!",540,450,150,YEL,ow=14,o=INK,maxw=980,rot=.05*math.sin(t*20)*cl(1-u))
    P(c,540,1430,.95,"serious",t,hl=(-150,-200),hr=(150,-60))
def s_poore(c,u,t):
    bgx(c,(.6,.35,1),(.3,.1,.65),t,9);daylab(c);assume(c)
    text(c,"BYAAJ POORE ₹5,000 PAR",540,440,76,YEL,ow=10,o=INK,maxw=980)
    for i in range(5):
        q=bk(cl(u*3-i*.2));note1k(c,165+i*187,800,.74*q+.01,(i-2)*.06,lab="₹1,000",ghost=(i==4))
    meter(c,540,1090,.9*bk((u-.5)*3)+.01,f"₹{min(500,int(cl(u-.6)*900)//10*10)}",t=t)
    P(c,880,1420,.7,"explain",t,hl=(-150,-160),hr=(90,140),flip=-1)
def s_ghost(c,u,t):
    bgx(c,(.1,.12,.35),(.03,.03,.15),t,10);daylab(c)
    glow(c,540,780,420,(.7,.8,1),.25)
    text(c,"JO MILE HI NAHI...",540,430,90,WHT,maxw=980)
    f=1+.04*math.sin(t*5);note1k(c,540,760+12*math.sin(t*3),1.4*f,math.sin(t*2)*.05,lab="₹1,000",ghost=True)
    if u>.6:pill(c,540,620,"MILA HI NAHI",40,(.4,.4,.55))
    if t>T(17)-.1:
        q=eo((t-T(17)+.1)*3);meter(c,540,1050,.85*q+.01,"BYAAJ CHALU!",t=t)
        text(c,"UN PAR BHI BYAAJ!",540,540,72,YEL,ow=10,o=RED,maxw=980) if q>.5 else None
    R(c,170,1420,.8,"shock",t,hl=(-120,-150),hr=(130,-130),bob=4*math.sin(t*25))
def s_compare(c,u,t):
    bgx(c,(.25,.85,.55),(.05,.55,.4),t,11);daylab(c);assume(c)
    text(c,"EK MAHINE KA HISAAB",540,430,78,WHT,maxw=980)
    g=eo(u*1.8)
    text(c,"MILA",110,560,46,WHT,al="l");rr(c,110,600,860,110,30);fill(c,(1,1,1),.18)
    w1=max(80,860*4/5.5*g);rr(c,110,600,w1,110,30);fill(c,(.1,.55,.3));text(c,"₹4,000",110+w1-24,655,50,WHT,al="r",shadow=0)
    text(c,"LAUTAYA",110,780,46,WHT,al="l");rr(c,110,820,860,110,30);fill(c,(1,1,1),.18)
    w2=max(80,860*g);rr(c,110,820,w2,110,30);fill(c,RED);text(c,"₹5,500",110+w2-24,875,50,WHT,al="r",shadow=0)
    if t>T(20)-.2:
        q=bk((t-T(20)+.2)*3);x0=110+860*4/5.5
        col(c,YEL);c.set_line_width(10);c.move_to(x0,960);c.line_to(x0,990);c.line_to(970,990);c.line_to(970,960);c.stroke()
        if q>.05:
            pill(c,540,1070,"₹1,500 EXTRA",int(62*q)+1,INK)
        if t>T(20)+.6:text(c,"= ₹1,000 fee + ₹500 byaaj",450,1170,44,WHT,maxw=680)
    P(c,930,1440,.5,"explain",t,hl=(-120,-140),hr=(90,120),flip=-1)
def s_seekh(c,u,t):
    ph=0 if t<T(23) else 1
    bgx(c,*[((.2,.8,.75),(.05,.5,.55)),((1,.6,.25),(.9,.3,.2))][ph],t,14+ph);daylab(c)
    rr(c,90,380,900,130,40);fs(c,YEL,INK,8);text(c,"AAJ KI SEEKH",540,445,70,INK,shadow=0)
    rr(c,70,550,940,210,30);fill(c,(1,1,1),.95)
    text(c,"Loan ki asli keemat haath mein",540,615,48,INK,shadow=0,maxw=880);text(c,"aaye paise se naapi jaati hai",540,695,48,RED,shadow=0,maxw=880)
    # scale: weighing what came in hand
    c.save();c.translate(450,950);a=.14+.03*math.sin(t*3)
    c.rectangle(-12,0,24,300);fill(c,(.5,.4,.3));c.rotate(a);c.rectangle(-300,-10,600,20);fs(c,(.6,.45,.3),INK,5)
    for d,lab,k in((-1,"MILA ₹4,000",GRN),(1,"LAUTAYA ₹5,500",RED)):
        rr(c,d*250-125,-80,250,70,20);fs(c,k,INK,5);text(c,lab,d*250,-45,30,WHT,shadow=0,maxw=220)
    c.restore()
    P(c,930,1430,.6,"explain",t,hl=(-110,-150),hr=(90,120),flip=-1)
def s_yaad(c,u,t):
    bgx(c,(1,.45,.7),(.75,.15,.45),t,16);daylab(c)
    q=bk(u*3)
    c.save();c.translate(540,800);c.scale(q*.98+.02,q*.98+.02);c.rotate(-.02)
    rr(c,-450,-330,900,660,40);fs(c,WHT,INK,10)
    rr(c,-450,-330,900,130,40);fill(c,INK);c.rectangle(-450,-240,900,40);fill(c,INK);text(c,"YAAD RAKHO",0,-262,62,YEL,shadow=0,maxw=820)
    text(c,"Mila: ₹4,000",0,-110,64,(.1,.55,.3),shadow=0);text(c,"Lautaya: ₹5,500",0,0,64,RED,shadow=0)
    c.rectangle(-330,62,660,8);fill(c,INK)
    text(c,"Asli keemat = ₹1,500",0,160,70,INK,shadow=0,maxw=820)
    c.restore()
def s_intro(c,u,t):
    shop(c,t,(1,.88,.55),(1,.65,.4))
    w=math.sin(t*6)
    R(c,330,1430,1.0,"joy",t,hl=(-70,-280),hr=(110,-40+30*w),bob=4*w)
    P(c,760,1430,.97,"smile",t,hl=(70,-280),hr=(-90,130),flip=-1,bob=-4*w)
    k=eo(u*4);y=lerp(160,250,k)
    rr(c,150,y-48,780,96,48);fs(c,INK,WHT,6);text(c,"DAY 7 / 90",345,y,44,YEL,shadow=0);text(c,"MONEY SIMPLY TOLD",690,y,28,WHT,shadow=0,maxw=380)
def s_share(c,u,t):
    bgx(c,(.6,.35,1),(.35,.1,.75),t,17);daylab(c)
    phone(c,380,880,2.2,-.1)
    q=eo(u*1.3);x,y=lerp(400,820,q),lerp(880,600,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.6,1.6);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,INK,7);c.restore()
    text(c,"DOST KO BHEJO",540,430,100,YEL,maxw=960)
    R(c,830,1420,.85,"laugh" if t<T(28) else "joy",t,hl=(-90,-160),hr=(90,-160),flip=-1)
def s_end(c,u,t):
    bgx(c,(1,.75,.3),(1,.45,.35),t,18);floor(c,(.8,.35,.25));daylab(c)
    w=math.sin(t*9)
    R(c,320,1400,.95,"joy",t,hl=(-110,-90+40*w),hr=(110,-90-40*w),bob=-10*abs(w))
    P(c,760,1400,.95,"joy",t,hl=(-110,-90-40*w),hr=(110,-90+40*w),bob=-10*abs(w),flip=-1)
    text(c,"MILA ₹4,000",540,430,96,WHT,maxw=960);text(c,"LAUTAYA ₹5,500",540,560,96,YEL,ow=10,o=RED,maxw=960)
L8END=LN[8][2]
SH=[(0,s_hook),(T(1),s_haath),(T(3),s_lautana),(T(4),s_5500),(T(6),s_fee),(T(8),s_processing),(T(10),s_byaaj),(T(12),s_4000q),(T(13),s_nahi),(T(14),s_poore),
    (T(15),s_ghost),(T(18),s_compare),(T(21),s_seekh),(L8END+.05,s_yaad),(T(26),s_intro),(T(27),s_share),(T(29)+.6,s_end)]
def caps(c,t):
    k=max([i for i,ch in enumerate(CH) if ch["w"][0][1]-.04<=t] or [0]);ch=CH[k];ws_=ch["w"]
    if t>ws_[-1][2]+.45 or t<ws_[0][1]-.25:return
    hi=YEL if ch["sp"]=="R" else (1,.6,.85)
    size=70;font(c,size);sp=22;ws=[c.text_extents(w[0]).x_advance for w in ws_];tot=sum(ws)+sp*(len(ws)-1)
    lines=[list(range(len(ws_)))]
    if tot>900:
        best=min(range(1,len(ws_)),key=lambda j:abs(sum(ws[:j])-sum(ws[j:])));lines=[lines[0][:best],lines[0][best:]]
    y0=1500-(len(lines)-1)*46
    for li,Lw in enumerate(lines):
        tw=sum(ws[j] for j in Lw)+sp*(len(Lw)-1);x=540-tw/2
        for j in Lw:
            act=ws_[j][1]-.03<=t and (j==len(ws_)-1 or t<ws_[j+1][1]-.03)
            text(c,ws_[j][0],x+ws[j]/2,y0+li*92,size,hi if act else WHT,shadow=0,ow=18);x+=ws[j]+sp
def surf(f):
    t=f/FPS;i=max(j for j,(a,_) in enumerate(SH) if a-.034<=t or j==0);a=SH[i][0]
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);u=max(0,t-a)
    z=1+.025*min(u,3)+.05*(1-eo(u*5))*(i>0)
    c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);SH[i][1](c,u,t);c.restore()
    caps(c,t)
    if i>0 and u<.05:col(c,WHT,.3*(1-u/.05));c.paint()
    return S
def raw(f):S=surf(f);S.flush();return bytes(S.get_data())
