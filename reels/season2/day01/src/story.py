# Reel 1 (15 Dec 2026) simple vs compound interest; engine from the QR sample: new format from the 15 Dec research — Gullu (gullak mascot) narrator + Priya (flat 2D),
# AI-drawn character poses (assets/*.png, transparent) animated in cairo: pop-in, breathing, talk bounce from the voice level,
# real-looking phone screens (call, QR scanner, PIN "Paying", debit SMS), new background every 2-4 s, captions by speaker.
import sys,os,json,math,random,wave
import numpy as np,cairo
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","day04","src"))
from look import *
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
FPS=30
D=json.load(open(os.path.join(HERE,"work/t.json")));CH=D["chunks"];LN=D["lines"];N=round(D["dur"]*FPS)
T=lambda k:CH[k]["w"][0][1]
eo=lambda t:1-(1-cl(t))**3
lerp=lambda a,b,t:a+(b-a)*t
def bk(t):
    t=cl(t)
    if t<=0:return .01
    t-=1;return t*t*(2.7*t+1.7)+1
# voice level per frame (for talk bounce)
w=wave.open(os.path.join(HERE,"work/vo.wav"));x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=48000//FPS;ENV=np.array([np.sqrt((x[i*hop:(i+1)*hop]**2).mean()+1e-9) if len(x[i*hop:(i+1)*hop]) else 0. for i in range(len(x)//hop+2)]);ENV=np.clip(ENV/ (ENV.max()*.6),0,1)
def env(t):i=int(t*FPS);return float(ENV[min(max(i,0),len(ENV)-1)])
def speaking(t,who):return any(sp==who and a<=t<=b for sp,a,b in LN)
# ---------- sprites ----------
_SP={}
def sprite(name,h):
    k=(name,h)
    if k not in _SP:
        im=Image.open(os.path.join(HERE,"assets",name+".png")).convert("RGBA");r=h/im.size[1];im=im.resize((max(1,int(im.size[0]*r)),h),Image.LANCZOS)
        a=np.array(im).astype(np.float32);al=a[...,3:4]/255;a[...,:3]*=al;b=a[...,[2,1,0,3]].astype(np.uint8)
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,im.size[0],h);st=s.get_stride();buf=s.get_data()
        arr=np.ndarray((h,st//4,4),np.uint8,buf);arr[:,:im.size[0]]=b;s.mark_dirty();_SP[k]=s
    return _SP[k]
def actor(c,name,x,y,h,t,t0,who=None,flip=1,rot=0,pop=True):
    """draw sprite with feet at (x,y): pop-in from t0, breathing, talk bounce when `who` speaks"""
    u=t-t0
    if u<0:return
    s=sprite(name,h);w_=s.get_width()
    sc=bk(u*3.2) if pop else 1
    if sc<=0.011:return
    br=1+.012*math.sin(t*3.1+x)
    tb=0
    if who and speaking(t,who):tb=.045*env(t)
    c.save();c.translate(x,y);c.rotate(rot+.015*math.sin(t*2.3+x*.01));c.scale(sc*flip*(1-tb*.5),sc*br*(1+tb))
    c.set_source_surface(s,-w_/2,-h);c.paint();c.restore()
    ell(c,x,y+6,w_*.33*sc,18*sc);fill(c,(0,0,0),.10)
# ---------- backgrounds ----------
def bg(c,a,b,t,seed=1,dots=True):
    grad(c,a,b)
    rd=random.Random(seed)
    if dots:
        for i in range(9):
            X=rd.random()*W;Y=250+rd.random()*1250;R=40+rd.random()*150
            circ(c,X+25*math.sin(t*.7+i),Y+25*math.cos(t*.5+i),R);fill(c,(1,1,1),.07)
    glow(c,540,800,650,(1,1,1),.16)
def rays(c,x,y,k,a,t,n=16):
    c.save();c.translate(x,y);c.rotate(t*.22)
    for i in range(n):
        c.move_to(0,0);c.arc(0,0,1500,i*2*math.pi/n,i*2*math.pi/n+math.pi/n);c.close_path();col(c,k,a);c.fill()
    c.restore()
def room(c,t,k1=(1,.93,.8),k2=(1,.84,.66)):
    grad(c,k1,k2)
    # window + plant + floor
    rr(c,640,330,330,360,20);fs(c,(.75,.9,1),(.55,.4,.3),12);c.rectangle(800,330,10,360);fill(c,(.55,.4,.3));c.rectangle(640,505,330,10);fill(c,(.55,.4,.3))
    c.rectangle(0,1330,W,H-1330);fill(c,(.82,.62,.45));c.rectangle(0,1330,W,10);fill(c,(0,0,0),.12)
    for i in range(6):c.rectangle(0,1330+i*95,W,3);fill(c,(0,0,0),.05)
# ---------- props ----------
def tag(c,x,y,s,txt,k=YEL,rot=-.08,fg=INK):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.move_to(-150,-60);c.line_to(150,-60);c.line_to(200,0);c.line_to(150,60);c.line_to(-150,60);c.close_path();fs(c,k,INK,7)
    circ(c,160,0,11);fs(c,WHT,INK,4);text(c,txt,-5,0,52,fg,shadow=0,maxw=280);c.restore()
def stamp(c,x,y,s,txt,k=RED,rot=-.15,size=64):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);font(c,size);e=c.text_extents(txt);w_=e.x_advance+70
    rr(c,-w_/2,-size*.95,w_,size*1.9,18);col(c,WHT,.9);c.fill_preserve();col(c,k);c.set_line_width(10);c.stroke();text(c,txt,0,0,size,k,shadow=0);c.restore()
def phone(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-200,-400,400,800,56);fs(c,(.1,.1,.14),(.05,.05,.08),6)
    rr(c,-182,-382,364,764,42);fill(c,(.97,.97,1));rr(c,-50,-372,100,20,10);fill(c,(.1,.1,.14));c.restore()
def screen(c,x,y,s,rot,draw):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-182,-382,364,764,42);c.clip();draw(c);c.restore()
def arrow(c,x0,y0,x1,y1,k=RED,w_=22,a=1):
    col(c,k,a);c.set_line_width(w_);c.set_line_cap(1);c.move_to(x0,y0);c.line_to(x1,y1);c.stroke()
    ang=math.atan2(y1-y0,x1-x0);L=48
    c.move_to(x1+math.cos(ang)*14,y1+math.sin(ang)*14);c.line_to(x1-L*math.cos(ang-.5),y1-L*math.sin(ang-.5));c.line_to(x1-L*math.cos(ang+.5),y1-L*math.sin(ang+.5));c.close_path();c.fill()
def bag(c,x,y,s,lab="₹1 LAKH",k=(.93,.85,.68)):
    """money bag, bottom-centre at (x,y)"""
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-60,-250);c.curve_to(-40,-215,40,-215,60,-250);c.line_to(35,-200);c.curve_to(160,-160,190,-20,130,0);c.line_to(-130,0);c.curve_to(-190,-20,-160,-160,-35,-200);c.close_path();fs(c,k,INK,8)
    rr(c,-55,-215,110,26,13);fs(c,(.75,.55,.35),INK,6)
    text(c,"₹",0,-120,90,(.55,.4,.25),shadow=0)
    if lab:rr(c,-150,10,300,70,35);fs(c,WHT,INK,6);text(c,lab,0,45,40,INK,shadow=0,maxw=270)
    c.restore()
def coin(c,x,y,r,lab="",k=(1,.8,.2)):
    if r<1:return
    circ(c,x,y,r);fs(c,k,(.6,.42,.05),max(2,r*.12));circ(c,x,y,r*.72);col(c,(1,1,1),.25);c.set_line_width(max(1,r*.06));c.stroke()
    if lab:text(c,lab,x,y,max(10,r*.55),(.45,.3,.02),shadow=0)
def bar(c,x,yb,w_,h,k,top="",bot="",a=1):
    if h<1:return
    rr(c,x-w_/2,yb-h,w_,h,16);col(c,k,a);c.fill_preserve();col(c,INK,a);c.set_line_width(6);c.stroke()
    if top:text(c,top,x,yb-h-45,50,WHT,ow=8,o=INK,maxw=w_+120)
    if bot:text(c,bot,x,yb+45,38,WHT,shadow=0)
def cal(c,x,y,s,txt,flip=0):
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-150,-150,300,300,26);fs(c,WHT,INK,8);c.rectangle(-150,-150,300,80);fill(c,RED);rr(c,-150,-150,300,300,26);col(c,INK);c.set_line_width(8);c.stroke()
    for d in(-1,1):rr(c,d*80-12,-180,24,60,12);fs(c,(.7,.7,.75),INK,5)
    text(c,txt,0,45,96,INK,shadow=0,maxw=260)
    if flip>0:
        c.save();c.rectangle(-150,-70,300,220*(1-flip));fill(c,(.95,.95,.97));c.restore()
    c.restore()
def popin(t,t0,sp=3.2):return 0 if t<t0 else bk((t-t0)*sp)
# backgrounds: a fresh palette for every shot (owner: background changes every 2-3 s)
PAL=[((1,.55,.3),(.85,.2,.35)),((.35,.6,1),(.18,.25,.75)),((.25,.8,.75),(.05,.45,.55)),((.55,.4,1),(.3,.15,.7)),((1,.8,.3),(1,.5,.25)),
((1,.5,.7),(.75,.2,.5)),((.3,.8,.5),(.08,.5,.35)),((.4,.75,1),(.1,.4,.8)),((1,.65,.35),(.85,.35,.2)),((.7,.45,1),(.45,.15,.8)),
((.2,.7,.9),(.05,.35,.6)),((1,.6,.45),(.8,.25,.3)),((.35,.85,.6),(.1,.55,.45)),((.95,.75,.3),(.8,.45,.15)),((.5,.55,1),(.25,.25,.75)),
((.25,.75,.7),(.1,.45,.5)),((.75,.45,1),(.45,.2,.75)),((1,.55,.55),(.75,.2,.35))]
def B(c,t,n,r=False):
    bg(c,*PAL[n%len(PAL)],t,n+3)
    if r:rays(c,540,900,(1,1,1),.06,t)
# ---------- shots ----------
def s_hook(c,u,t):   # same 1 lakh, same byaaj
    B(c,t,0,True)
    q1=popin(t,0.05);q2=popin(t,1.1)
    if q1>.02:text(c,"SAME ₹1 LAKH",540,330,int(96*min(1,q1))+1,WHT,ow=12,o=INK,maxw=980)
    if q2>.02:text(c,"SAME 10% BYAAJ",540,460,int(86*min(1,q2))+1,YEL,ow=12,o=INK,maxw=980,rot=-.02)
    actor(c,"r3",290,1400,820,t,0.0,who="R")
    actor(c,"p6",790,1400,820,t,0.25,who="P")
    pill(c,290,1300,"RAHUL",40,(.15,.35,.8));pill(c,790,1300,"PRIYA",40,(.75,.15,.45))
def s_q(c,u,t):      # then why did Priya's grow more?
    B(c,t,1,True)
    text(c,"PRIYA KE PAISE",540,330,84,WHT,ow=10,o=INK,maxw=980)
    q=popin(t,T(2)-.05);text(c,"ZYADA KAISE?",540,460,int(100*min(1,q))+1,YEL,ow=12,o=INK,rot=.03*math.sin(t*8)) if q>.02 else None
    bag(c,300,1000,popin(t,T(1)+.05)*1.0,"RAHUL")
    g=1+.35*eo((t-T(1)-.4)*1.2) if t>T(1)+.4 else 1
    bag(c,760,1000,popin(t,T(1)+.25)*g,"PRIYA")
    for i in range(3):
        k=popin(t,T(2)+.15*i);text(c,"?",600+i*150,640+(i%2)*50,int(110*min(1,k))+1,WHT,ow=10,o=INK) if k>.02 else None
    actor(c,"g2",540,1400,330,t,T(1)+.6,who="G")
def s_si(c,u,t):     # Rahul got simple interest
    B(c,t,2)
    pill(c,540,360,"SIMPLE INTEREST",int(70*min(1,popin(t,T(3)+.5)))+1,(.15,.35,.8))
    actor(c,"r1",330,1400,860,t,T(3)-.05,who="R")
    actor(c,"g1",830,1400,480,t,T(3)+.2,who="G")
def s_si2(c,u,t):    # byaaj only on 1 lakh
    B(c,t,3,True)
    text(c,"BYAAJ SIRF ASAL PAR",540,340,80,WHT,ow=10,o=INK,maxw=980)
    bag(c,540,1050,popin(t,T(4))*1.5,"₹1,00,000")
    q=popin(t,T(4)+1.1)
    if q>.02:
        arrow(c,540,520,540,640,YEL)
        c.save();c.translate(540,500);c.scale(q,q);pill(c,0,0,"10% = ₹10,000",56,RED);c.restore()
    actor(c,"g1",880,1400,360,t,T(4),who="G")
def s_fix(c,u,t):    # every year just 10,000 fixed
    B(c,t,4)
    text(c,"HAR SAAL",540,330,90,WHT,ow=10,o=INK)
    actor(c,"r1",220,1400,700,t,T(5)-.05,who="R")
    for i in range(5):
        q=popin(t,T(5)+.15+i*.28)
        if q>.02:
            x=470+i*120;h=200*min(q,1.15)
            bar(c,x,1150,95,h,(.35,.6,1));text(c,f"S{i+1}",x,1195,34,WHT,shadow=0)
            text(c,"10K",x,1150-h-35,34,WHT,ow=6,o=INK)
    s=popin(t,T(5)+1.8);stamp(c,710,620,s,"FIX ₹10,000",(.15,.35,.8),-.1,64)
def s_ci(c,u,t):     # Priya got compound interest
    B(c,t,5)
    pill(c,540,360,"COMPOUND INTEREST",int(66*min(1,popin(t,T(6)+.5)))+1,(.75,.15,.45))
    actor(c,"p6",330,1400,860,t,T(6)-.05,who="P")
    actor(c,"g1",830,1400,480,t,T(6)+.2,who="G")
def s_ci2(c,u,t):    # byaaj par bhi byaaj -> coin makes baby coins
    B(c,t,6,True)
    text(c,"BYAAJ PAR BHI BYAAJ",540,340,80,YEL,ow=10,o=INK,maxw=980)
    q0=popin(t,T(7)-.05);coin(c,540,800,150*min(q0,1.1),"₹")
    q1=popin(t,T(7)+.7)
    if q1>.02:
        arrow(c,620,880,740,980,WHT,14);coin(c,800,1040,80*min(q1,1.1),"₹")
    q2=popin(t,T(7)+1.3)
    if q2>.02:
        arrow(c,840,1110,880,1170,WHT,10);coin(c,915,1225,45*min(q2,1.1),"₹")
    actor(c,"g3",230,1400,420,t,T(7),who="G")
def s_y1(c,u,t):     # each year's interest joins the money
    B(c,t,7)
    text(c,"EXAMPLE: PRIYA",540,320,70,WHT,ow=8,o=INK)
    rows=[("SAAL 1","₹1,00,000","+ ₹10,000"),("SAAL 2","₹1,10,000","+ ₹11,000"),("SAAL 3","₹1,21,000","+ ₹12,100")]
    for i,(a,b_,c_) in enumerate(rows):
        q=popin(t,T(8)+.1+i*1.0)
        if q<.02:continue
        y=520+i*190;c.save();c.translate(540,y);c.scale(min(q,1.05),min(q,1.05))
        rr(c,-470,-75,940,150,30);fs(c,WHT,INK,6)
        text(c,a,-340,0,40,(.4,.4,.5),shadow=0);text(c,b_,-20,0,50,INK,shadow=0);text(c,c_,300,0,48,GRN,shadow=0)
        c.restore()
    actor(c,"p6",540,1400,400,t,T(8),who="P")
def s_y2(c,u,t):     # and on that too, interest
    B(c,t,8,True)
    text(c,"BYAAJ BADHTA GAYA",540,330,84,WHT,ow=10,o=INK,maxw=980)
    vals=[10000,11000,12100,13310,14641]
    for i,v in enumerate(vals):
        q=popin(t,T(9)+i*.22)
        if q<.02:continue
        x=180+i*180;h=v/14641*430*min(q,1.1)
        bar(c,x,1130,130,h,(.95,.35,.6));text(c,f"S{i+1}",x,1175,34,WHT,shadow=0)
        text(c,f"{v/1000:.1f}K".replace(".0K","K"),x,1130-h-35,36,WHT,ow=6,o=INK)
    arrow(c,170,1000,880,560,YEL,16,min(1,popin(t,T(9)+1.2)))
def s_pr(c,u,t):     # Priya: my interest started earning too!
    B(c,t,9,True)
    actor(c,"p5",540,1400,900,t,T(10)-.05,who="P")
    for i in range(7):
        a=t*1.3+i*.9;r=290+30*math.sin(t*2+i);q=popin(t,T(10)+.1+i*.12)
        coin(c,540+r*math.cos(a),820+r*.8*math.sin(a),38*min(q,1.1),"₹")
    q=popin(t,T(11)-.05);text(c,"BYAAJ BHI KAMAATA HAI!",540,340,int(72*min(q,1))+1,YEL,ow=10,o=INK,maxw=980) if q>.02 else None
def s_10(c,u,t):     # 10 years later
    B(c,t,10)
    k=min(10,1+int(max(0,t-T(12))*9));cal(c,540,760,1.4*min(1,popin(t,T(12)-.05)),f"{k} SAAL",(t*9)%1 if k<10 else 0)
    text(c,"10 SAAL BAAD...",540,330,90,WHT,ow=10,o=INK)
def s_end(c,u,t):    # Rahul 2 lakh, Priya ~2.6 lakh
    B(c,t,11 if t<T(14)-.05 else (12 if t<T(15)-.05 else 13),True)
    text(c,"10 SAAL BAAD",540,300,70,WHT,ow=8,o=INK)
    gr=eo((t-T(13))*1.4) if t>T(13) else 0
    bar(c,360,1080,210,400*gr,(.35,.6,1),"₹2,00,000" if gr>.95 else "","")
    gp=eo((t-T(14))*1.0) if t>T(14) else 0
    bar(c,720,1080,210,519*gp,(.95,.35,.6),"₹2,59,374" if gp>.97 else "","")
    text(c,"RAHUL",360,1125,38,WHT,shadow=0) if gr>0 else None;text(c,"PRIYA",720,1125,38,WHT,shadow=0) if gp>0 else None
    q=popin(t,T(15)+.6)
    if q>.02:stamp(c,540,1290,q,"+₹59,374 ZYADA",GRN,-.04,50)
    if t>T(15)-.05:
        actor(c,"r2",150,1400,430,t,T(15)-.05,who="R");actor(c,"p5",930,1400,430,t,T(15)+.1,who="P")
    else:actor(c,"g1",900,1400,330,t,T(12),who="G")
    text(c,"(10% saalana, saal mein ek baar compound)",540,1185,26,WHT,shadow=0)
def s_seekh(c,u,t):
    ph=0 if t<T(18)-.05 else 1
    B(c,t,14+ph)
    rr(c,90,300,900,120,40);fs(c,YEL,INK,8);text(c,"AAJ KI SEEKH",540,360,68,INK,shadow=0)
    q=popin(t,T(17)-.05)
    if q>.02:
        c.save();c.translate(540,560);c.scale(min(q,1.05),min(q,1.05));rr(c,-450,-80,900,160,30);fill(c,WHT,.95)
        text(c,"SIMPLE: byaaj sirf asal par",0,0,50,(.15,.35,.8),shadow=0,maxw=860);c.restore()
    q=popin(t,T(18)-.05)
    if q>.02:
        c.save();c.translate(540,760);c.scale(min(q,1.05),min(q,1.05));rr(c,-450,-80,900,160,30);fill(c,WHT,.95)
        text(c,"COMPOUND: byaaj par bhi byaaj",0,0,50,(.75,.15,.45),shadow=0,maxw=860);c.restore()
        coin(c,420,1000,70*min(q,1.1),"₹");coin(c,560,1060,42*min(popin(t,T(18)+.4),1.1),"₹");coin(c,650,1100,26*min(popin(t,T(18)+.7),1.1),"₹")
    actor(c,"g1",540,1400,330,t,T(16)-.05,who="G") if False else actor(c,"g1",850,1400,360,t,T(16)-.05,who="G")
def s_share(c,u,t):
    ph=0 if t<T(21)-.05 else 1
    B(c,t,16+ph)
    phone(c,330,880,.62,-.08)
    def scr(c):
        c.rectangle(-182,-382,364,764);fill(c,(.95,.97,1));text(c,"Share",0,-300,40,INK,shadow=0)
        for i in range(3):circ(c,-110+i*110,-160,42);fill(c,[(.3,.8,.45),(1,.5,.6),(.3,.6,1)][i])
    screen(c,330,880,.62,-.08,scr)
    q=eo(u*1.4);x,y=lerp(380,620,q),lerp(860,660,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.4,1.4);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,INK,7);c.restore()
    actor(c,"g3",800,1400,480,t,T(20)-.05,who="G")
    if ph:text(c,"SIMPLE vs COMPOUND",540,360,72,YEL,ow=10,o=INK,maxw=980)
SH=[(0,s_hook),(T(1),s_q),(T(3),s_si),(T(4),s_si2),(T(5),s_fix),(T(6),s_ci),(T(7),s_ci2),(T(8),s_y1),(T(9),s_y2),(T(10),s_pr),(T(12),s_10),(T(13),s_end),(T(16),s_seekh),(T(20),s_share)]
SPK={"G":(1,.78,.2),"P":(1,.6,.85),"R":(.55,.9,1)}
def caps(c,t):
    k=max([i for i,ch in enumerate(CH) if ch["w"][0][1]-.04<=t] or [0]);ch=CH[k];ws_=ch["w"]
    if t>ws_[-1][2]+.45 or t<ws_[0][1]-.25:return
    hi=SPK.get(ch["sp"],YEL)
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
    z=1+.02*min(u,3)+.04*(1-eo(u*5))*(i>0)
    c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);SH[i][1](c,u,t);c.restore()
    caps(c,t)
    if i>0 and u<.05:col(c,WHT,.3*(1-u/.05));c.paint()
    return S
def raw(f):S=surf(f);S.flush();return bytes(S.get_data())
