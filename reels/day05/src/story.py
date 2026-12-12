# Day 5 (credit card minimum due) — stickman v2 (person2 from reels/characters/look2.py), one idea per frame,
# new bright background every 2-3 s, metro-ride story, notes-split "aha" (5 notes of ₹500: 4 to BYAAJ, 1 to KARZ).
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
    rr(c,70,226,940,54,27);fill(c,(0,0,0),.42)
    text(c,"Maan lo: bill ₹50,000 | minimum due 5% = ₹2,500 | byaaj 3.5%/mahina + GST",540,253,24,WHT,shadow=0,maxw=900)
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
# ---------------- shots ----------------
def s_hook(c,u,t):
    bgx(c,(1,.45,.3),(.85,.12,.3),t,1);rays(c,760,1000,(1,1,1),.06,t)
    text(c,"₹2,500 BHARE...",540,330,118,WHT,maxw=980)
    text(c,"KARZ GHATA",540,470,104,YEL,ow=12,o=INK,maxw=960)
    text(c,"SIRF ₹500?!",540,610,150,YEL,ow=14,o=RED,maxw=980,rot=-.03)
    pile(c,800,1240,.95,1,"KARZ ₹50,000")
    monster(c,780,860,.55+.02*math.sin(t*5),t,shadow=True)
    for i in range(5):
        q=((t*.9+i*.2)%1.0)
        note(c,lerp(260,700,q),lerp(980,880,q)-120*math.sin(q*math.pi),.55,rot=q*1.5-.5)
    P(c,250,1390,1.0,"shock",t,hl=(-140,-150),hr=(150,-130),bob=5*math.sin(t*25))
def s_ghata(c,u,t):
    bgx(c,(.3,.12,.45),(.12,.05,.25),t,2)
    pile(c,540,1150,1.25,1,"AB BHI ₹49,500",RED)
    q=eo(u*2);pill(c,540,420,"Sirf -₹500",int(lerp(40,90,q)),RED)
    text(c,"KYUN?!",540,600,140,YEL,ow=12,o=INK,maxw=960,rot=.04*math.sin(t*18)*cl(1-u))
    P(c,190,1400,.85,"worry",t,hl=(-110,-170),hr=(110,-170))
def s_laptop(c,u,t):
    metro(c,t)
    q=bk(u*3);laptop(c,760,900,1.05*q+.01)
    if q>.5:pricetag(c,760,520,.8*bk((u-.3)*4),"₹50,000",YEL,-.05);stamp(c,880,980,bk((u-.6)*4),"SALE",RED,.18)
    R(c,250,1390,.95,"think",t,hl=(-80,150),hr=(160,-90))
    assume(c)
def pricetag(c,x,y,s,txt,k=WHT,rot=0):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.move_to(-170,-70);c.line_to(170,-70);c.line_to(220,0);c.line_to(170,70);c.line_to(-170,70);c.close_path();fs(c,k,INK,8)
    circ(c,170,0,12);fs(c,WHT,INK,5);text(c,txt,-10,0,64,INK if k!=RED else WHT,shadow=0,maxw=320);c.restore()
def s_bill(c,u,t):
    bgx(c,(.35,.6,1),(.15,.3,.85),t,3)
    bill(c,640,820,.95,hl=cl((u-.5)*3),rot=-.04)
    P(c,190,1400,.85,"think",t,hl=(-80,150),hr=(150,-60))
    assume(c)
def s_intro(c,u,t):
    metro(c,t,(1,.88,.55),(1,.65,.4),1.6)
    w=math.sin(t*6)
    R(c,330,1390,1.0,"joy",t,hl=(-70,-280),hr=(110,-40+30*w),bob=4*w)
    P(c,760,1390,.97,"smile",t,hl=(70,-280),hr=(-90,130),flip=-1,bob=-4*w)
    k=eo(u*4);y=lerp(120,200,k)
    rr(c,170,y-48,740,96,48);fs(c,INK,WHT,6);text(c,"DAY 5 / 90",360,y,44,YEL,shadow=0);text(c,"MONEY SIMPLY TOLD",690,y,28,WHT,shadow=0,maxw=380)
    if t>T(6)-.2:
        q=eo((t-T(6)+.2)*3)
        if q>.05:ccard(c,540,lerp(1000,840,q),.9*q,.1*math.sin(t*3))
def s_minimum(c,u,t):
    bgx(c,(1,.82,.25),(1,.55,.15),t,4);rays(c,540,850,(1,1,1),.08,t)
    text(c,"MINIMUM DUE",540,330,120,WHT,ow=12,o=INK,maxw=980)
    q=bk((t-T(8))*3) if t>T(8) else 0
    if q>0:pill(c,540,470,"= late fee se bachne ki rakam",46,INK)
    shield(c,560,860,.9*bk(u*3)+.01)
    if t>T(8)+.4:
        f=eo((t-T(8)-.4)*2);x=lerp(1100,800,f);stamp(c,x,780,.8,"LATE FEE",RED,.2)
        if f>.95:
            for i in range(5):a=i*1.25+t;col(c,YEL);c.set_line_width(8);c.move_to(720+40*math.cos(a),780+40*math.sin(a));c.line_to(720+80*math.cos(a),780+80*math.sin(a));c.stroke()
    R(c,180,1400,.85,"explain",t,hl=(170,-150),hr=(80,140))
def s_chhoti(c,u,t):
    bgx(c,(.25,.85,.55),(.05,.55,.4),t,5);assume(c)
    text(c,"SABSE CHHOTI RAKAM",540,360,80,WHT,maxw=980)
    g=eo(u*1.6)
    text(c,"Pura bill",110,520,46,WHT,al="l");rr(c,110,560,860,100,30);fill(c,(1,1,1),.15);rr(c,110,560,max(60,860*g),100,30);fill(c,RED);text(c,"₹50,000",110+max(60,860*g)-30,610,48,WHT,al="r",shadow=0)
    text(c,"Minimum due",110,760,46,WHT,al="l");rr(c,110,800,860,100,30);fill(c,(1,1,1),.15);rr(c,110,800,max(60,860*.05*g)+70,100,30);fill(c,YEL)
    pill(c,410,850,"₹2,500 (5%)",44,INK)
    R(c,300,1400,.8,"explain",t,hl=(-90,140),hr=(150,-160))
def s_baaki(c,u,t):
    bgx(c,(.4,.5,1),(.2,.2,.75),t,6);assume(c)
    pile(c,700,1180,1.0,1,"BAAKI UDHAAR ₹47,500",RED)
    q=bk((u-.9)*3)
    if q>.02:
        c.save();c.translate(700,560);c.scale(q,q);circ(c,0,0,110);fs(c,WHT,INK,8)
        a=t*4;col(c,RED);c.set_line_width(10);c.move_to(0,0);c.line_to(70*math.cos(a),70*math.sin(a));c.stroke();c.restore()
        pill(c,700,720,"byaaj chalu",40,INK)
    R(c,190,1400,.85,"explain",t,hl=(170,-110),hr=(80,140))
def s_keemat(c,u,t):
    bgx(c,(1,.45,.7),(.8,.2,.55),t,7);assume(c)
    text(c,"BYAAJ =",540,360,110,WHT,maxw=960);text(c,"UDHAAR KI KEEMAT",540,490,84,YEL,ow=10,o=INK,maxw=980)
    note(c,620,900,1.3,-.06,"UDHAAR");pricetag(c,760,700,.7*bk((u-.4)*3),"KEEMAT",YEL,-.15)
    P(c,230,1400,.85,"think",t,hl=(-80,150),hr=(120,-120))
def s_mahina(c,u,t):
    bgx(c,(1,.6,.2),(.95,.3,.15),t,8);assume(c)
    text(c,"HAR MAHINE 3.5%",540,360,100,WHT,ow=10,o=INK,maxw=980)
    ms=["JAN","FEB","MAR","APR"]
    for i in range(4):
        q=cl(u*1.6-i*.35);x=200+i*230
        calendar(c,x,lerp(1100,760,eo(q)),.9*bk(q*2.5)+.01,ms[i],stamp=cl((q-.3)*3))
    R(c,820,1400,.8,"explain",t,hl=(-150,-150),hr=(80,140),flip=-1)
def s_harmahine(c,u,t):
    bgx(c,(.95,.25,.45),(.6,.05,.3),t,9);rays(c,540,800,(1,1,1),.07,t)
    text(c,"HAR MAHINE?!",540,360,130,YEL,ow=12,o=INK,maxw=980,rot=.05*math.sin(t*20)*cl(1-u))
    P(c,540,1420,1.35,"shock",t,hl=(-150,-200),hr=(150,-200),bob=6*math.sin(t*28))
def s_saal(c,u,t):
    bgx(c,(.12,.15,.45),(.05,.05,.2),t,10);assume(c)
    text(c,"12 MAHINE x 3.5%",540,370,80,WHT,maxw=960)
    n=min(12,int(u*7)+1)
    for i in range(12):
        x=170+(i%6)*148;y=560+(i//6)*170
        if i<n:rr(c,x-60,y-60,120,120,20);fs(c,ORG if i<n-1 else YEL,INK,6);text(c,"3.5%",x,y,36,INK,shadow=0)
        else:rr(c,x-60,y-60,120,120,20);col(c,WHT,.25);c.set_line_width(5);c.stroke()
    v=min(42.0,n*3.5);s=f"= {v:.0f}% SAAL" if v==int(v) else f"= {v:.1f}% SAAL"
    text(c,s,460,1000,110 if n==12 else 90,YEL if n==12 else WHT,ow=10 if n==12 else 0,o=RED,maxw=760)
    P(c,870,1420,.72,"shock",t,hl=(-120,70),hr=(120,70),flip=-1)
def notes5(c,u,t,phase):
    # phase 0: 5 notes in a fan; 1: 4 fly to monster; 2: last to pile
    pos=[]
    for i in range(5):
        hx=540+(i-2)*175;hy=640-abs(i-2)*30;rot=(i-2)*.1
        if phase>=1 and i<4:
            q=eo(cl(u*1.6-i*.18));hx=lerp(hx,300,q);hy=lerp(hy,1060,q);rot=lerp(rot,2,q);sc=lerp(.72,.15,q)
        elif phase>=2 and i==4:
            q=eo(cl(u*1.4));hx=lerp(hx,800,q);hy=lerp(hy,960,q);sc=lerp(.72,.5,q)
        else:sc=.72
        if phase>=1 and i<4 and cl(u*1.6-i*.18)>=1:continue
        if phase==3 and i<4:continue
        if phase==3:hx,hy,sc=800,960,.5
        pos.append((hx,hy,sc,rot))
    for hx,hy,sc,rot in pos:note(c,hx,hy,sc,rot)
def s_split0(c,u,t):
    bgx(c,(.2,.8,.8),(.05,.5,.6),t,11);assume(c)
    text(c,"TERE ₹2,500 =",540,380,100,WHT,maxw=980);text(c,"5 x ₹500",540,500,70,YEL,maxw=960)
    for i in range(5):
        q=bk(cl(u*3-i*.25));note(c,540+(i-2)*175,800-abs(i-2)*30,q*.72+.01,(i-2)*.1)
    R(c,180,1400,.85,"explain",t,hl=(170,-160),hr=(80,140))
def s_split1(c,u,t):
    bgx(c,(.6,.35,1),(.35,.12,.7),t,12);assume(c)
    eaten=min(4,int(cl(u*1.6-.0)*4.5+.0)) if u>0 else 0
    n=sum(1 for i in range(4) if cl(u*1.6-i*.18)>=1)
    text(c,f"BYAAJ: ₹{n*500:,}" if n else "BYAAJ...",540,380,110,YEL,ow=10,o=INK,maxw=980)
    monster(c,300,1090,.95,t,mouth=.4+.6*abs(math.sin(t*7)))
    c.save();c.translate(0,160);notes5(c,u,t,1);c.restore()
    pile(c,830,1260,.6,1,"KARZ",RED)
def s_karz(c,u,t):
    bgx(c,(1,.4,.4),(.75,.1,.25),t,13);assume(c)
    monster(c,250,1100,.75,t,mouth=.15,lab="BYAAJ ₹2,000")
    q=eo(cl(u*1.3));note(c,lerp(540,800,q),lerp(700,980,q),lerp(1,.6,q),lerp(0,.3,q))
    h=1-.12*eo(cl(u*1.3-.6))
    pile(c,800,1300,.8,h,"KARZ: SIRF -₹500",INK)
    P(c,540,1420,.7,"sad",t,hl=(-90,140),hr=(90,140))
    # 80/20 bar
    g=eo(cl(u*1.5-.3));rr(c,90,420,900,90,45);fill(c,(1,1,1),.2)
    rr(c,90,420,max(90,720*g),90,45);fill(c,PUR);text(c,"₹2,000 BYAAJ",90+max(90,720*g)/2,465,40,WHT,shadow=0,maxw=max(60,700*g))
    if g>.9:rr(c,820,420,170,90,45);fill(c,GRN);text(c,"₹500",905,465,40,WHT,shadow=0)
def s_seekh(c,u,t):
    ph=0 if t<T(20)+1.3 else (1 if t<T(21) else 2)
    bgx(c,*[((.2,.8,.75),(.05,.5,.55)),((1,.6,.25),(.9,.3,.2)),((1,.45,.65),(.75,.15,.45))][ph],t,14+ph)
    rr(c,90,300,900,130,40);fs(c,YEL,INK,8);text(c,"AAJ KI SEEKH",540,365,70,INK,shadow=0)
    rr(c,70,470,940,200,30);fill(c,(1,1,1),.94)
    text(c,"Minimum due karz khatam",540,535,52,INK,shadow=0,maxw=880);text(c,"nahi karta, bas zinda rakhta hai",540,610,46,RED,shadow=0,maxw=880)
    monster(c,540,1110,.95+.04*math.sin(t*6),t,mouth=.25+.3*abs(math.sin(t*3)),lab="KARZ + BYAAJ")
    if t>T(21):
        hb=1+.15*abs(math.sin((t-T(21))*6));heart(c,540,830,hb)
        for i in range(3):
            q=((t-T(21))*1.2+i*.33)%1;note(c,lerp(880,600,q),lerp(760,1000,q),.35,q,lab="")
def s_share(c,u,t):
    bgx(c,(.6,.35,1),(.35,.1,.75),t,15)
    phone(c,380,880,2.2,-.1)
    q=eo(u*1.3);x,y=lerp(400,820,q),lerp(880,560,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.6,1.6);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,INK,7);c.restore()
    text(c,"DOST KO BHEJO",540,380,100,YEL,maxw=960)
    P(c,830,1400,.85,"laugh" if t<T(22) else "joy",t,hl=(-90,-160),hr=(90,-160),flip=-1)
def s_end(c,u,t):
    bgx(c,(1,.75,.3),(1,.45,.35),t,16);floor(c,(.8,.35,.25))
    w=math.sin(t*9)
    R(c,320,1390,.95,"joy",t,hl=(-110,-90+40*w),hr=(110,-90-40*w),bob=-10*abs(w))
    P(c,760,1390,.95,"joy",t,hl=(-110,-90-40*w),hr=(110,-90+40*w),bob=-10*abs(w),flip=-1)
    text(c,"MINIMUM DUE ≠",540,380,96,WHT,maxw=960);text(c,"PURA BILL",540,500,110,YEL,ow=10,o=RED,maxw=960)
SH=[(0,s_hook),(T(1),s_ghata),(T(2),s_laptop),(T(3),s_bill),(T(4),s_intro),(T(7),s_minimum),(T(9),s_chhoti),(T(10),s_baaki),(T(11),s_keemat),(T(12),s_mahina),
    (T(13),s_harmahine),(T(14),s_saal),(T(15),s_split0),(T(16),s_split1),(T(17),s_karz),(T(19),s_seekh),(T(22),s_share),(T(24),s_end)]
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
