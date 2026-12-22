# Reel 5 (23 Dec 2026): Digital arrest scam. Engine copied from reels/season2/day04/src/story.py; poses reused from day01/src/assets.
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
        im=Image.open(os.path.join(HERE,"..","..","day01","src","assets",name+".png")).convert("RGBA");r=h/im.size[1];im=im.resize((max(1,int(im.size[0]*r)),h),Image.LANCZOS)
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
# ---------- Reel 3 props ----------
def tick(c,x,y,s,k=GRN):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);circ(c,0,0,48);fs(c,k,INK,6)
    col(c,WHT);c.set_line_width(13);c.set_line_cap(1);c.set_line_join(1);c.move_to(-22,2);c.line_to(-6,20);c.line_to(24,-18);c.stroke();c.restore()
def cross(c,x,y,s,k=RED):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);circ(c,0,0,48);fs(c,k,INK,6)
    col(c,WHT);c.set_line_width(13);c.set_line_cap(1)
    for a,b in((-18,-18),(18,-18)):c.move_to(a,b);c.line_to(-a,-b);c.stroke()
    c.restore()
def bank(c,x,y,s,lab="BANK"):
    """bank building, bottom-centre (x,y)"""
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-260,-330);c.line_to(0,-450);c.line_to(260,-330);c.close_path();fs(c,(.95,.93,.88),INK,8)
    text(c,lab,0,-370,46,INK,shadow=0,maxw=300)
    rr(c,-250,-330,500,40,8);fs(c,(.9,.88,.82),INK,6)
    for i in range(4):rr(c,-200+i*133-22,-290,44,250,10);fs(c,WHT,INK,6)
    rr(c,-280,-40,560,40,8);fs(c,(.9,.88,.82),INK,6)
    c.restore()
def paper(c,x,y,s,title,lines_,rot=0,k=WHT):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-200,-250,400,500,24);fs(c,k,INK,7);c.rectangle(-200,-250,400,90);fill(c,(.2,.35,.7));rr(c,-200,-250,400,500,24);col(c,INK);c.set_line_width(7);c.stroke()
    text(c,title,0,-205,38,WHT,shadow=0,maxw=370)
    for i,l in enumerate(lines_):text(c,l,0,-90+i*80,40,INK,shadow=0,maxw=360)
    c.restore()
# ---------- Reel 4 props ----------
def star(c,x,y,r):
    if r<1:return
    c.move_to(x,y-r*2);c.line_to(x+r*.5,y-r*.5);c.line_to(x+r*2,y);c.line_to(x+r*.5,y+r*.5);c.line_to(x,y+r*2);c.line_to(x-r*.5,y+r*.5);c.line_to(x-r*2,y);c.line_to(x-r*.5,y-r*.5);c.close_path();fill(c,WHT,.95)
def laptop(c,x,y,s,t=0,lab=""):
    """laptop, centre of screen at (x,y)"""
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-200,-140,400,260,20);fs(c,(.2,.22,.3),INK,8);rr(c,-180,-120,360,220,10);grad2=(.45,.7,1)
    fill(c,grad2);text(c,"SALE",0,-20,64,WHT,shadow=0)
    text(c,"LAPTOP",0,50,34,(1,1,1),shadow=0)
    c.move_to(-250,120);c.line_to(250,120);c.line_to(280,160);c.line_to(-280,160);c.close_path();fs(c,(.7,.72,.8),INK,7)
    sp=.5+.5*math.sin(t*6)
    for dx,dy in((-230,-150),(230,-120)):star(c,dx,dy,12*sp)
    if lab:pill(c,0,240,lab,50,BLU)
    c.restore()
def ptag(c,x,y,s,txt,k=YEL,rot=-.08,fg=INK,strike=0):
    if s<.02:return
    tag(c,x,y,s,txt,k,rot,fg)
    if strike>0:
        c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);col(c,RED);c.set_line_width(14);c.set_line_cap(1);c.move_to(-140,0);c.line_to(-140+280*min(1,strike),0);c.stroke();c.restore()
def box(c,x,y,s,a,b,k=WHT,w_=800,bs=56,fg=INK):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(min(s,1.05),min(s,1.05));rr(c,-w_/2,-60,w_,120,30);fs(c,k,INK,7)
    if b:text(c,a,-w_/2+30,0,bs-4,fg,al="l",shadow=0);text(c,b,w_/2-30,0,bs,fg,al="r",shadow=0)
    else:text(c,a,0,0,bs,fg,shadow=0,maxw=w_-40)
    c.restore()
def head(c,txt,k=YEL,size=88,y=310):text(c,txt,540,y,size,k,ow=12,o=INK,maxw=1000)
# ---------- Reel 5 props ----------
KHK=(.78,.66,.42);NAVY=(.12,.17,.35);SKIN=(.93,.72,.55)
def officer(c,x,y,s,t=0):
    """fake 'officer' on the video call: head+cap+khaki shirt, centre of face at (x,y)"""
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-170,330);c.curve_to(-170,150,-110,110,0,110);c.curve_to(110,110,170,150,170,330);c.close_path();fs(c,KHK,INK,7)
    c.move_to(-40,110);c.line_to(0,170);c.line_to(40,110);c.close_path();fill(c,(.95,.95,.9))
    for d in(-1,1):rr(c,d*95-30,140,60,22,6);fs(c,(.25,.3,.5),INK,4)
    circ(c,-70,215,14);fs(c,(1,.8,.2),INK,3);rr(c,40,200,90,26,5);fs(c,(.2,.2,.25),INK,3)
    ell(c,0,0,105,125);fs(c,SKIN,INK,7)
    for d in(-1,1):circ(c,d*40,-5,11);fill(c,INK);c.move_to(d*62,-38);c.line_to(d*18,-30);col(c,INK);c.set_line_width(9);c.stroke()
    c.move_to(-48,48);c.curve_to(-20,30,20,30,48,48);c.curve_to(20,58,-20,58,-48,48);fill(c,(.15,.1,.08))
    c.move_to(-28,82);c.line_to(28,82);col(c,INK);c.set_line_width(7);c.stroke()
    c.move_to(-125,-70);c.curve_to(-120,-175,120,-175,125,-70);c.close_path();fs(c,NAVY,INK,7)
    rr(c,-135,-85,270,34,12);fs(c,(.08,.1,.22),INK,6);circ(c,0,-120,24);fs(c,(1,.8,.2),INK,4)
    c.restore()
def vcall(c,x,y,s,t,lab="CBI OFFICER",reveal=0,rot=0,stampt=None):
    """phone on a video call with the fake officer; reveal 0..1 cross-fades to the hooded scammer"""
    if s<.02:return
    phone(c,x,y,s,rot)
    def scr(c):
        grad(c,(.25,.3,.42),(.1,.12,.2),0,-380,0,380)
        c.rectangle(-182,-382,364,90);fill(c,(0,0,0),.35)
        circ(c,-140,-338,10);fill(c,RED,.5+.5*math.sin(t*8));text(c,"LIVE",-95,-338,26,WHT,shadow=0)
        if reveal<1:
            c.push_group();officer(c,0,-20,.95,t);c.pop_group_to_source();c.paint_with_alpha(1-reveal)
        if reveal>0:
            sp=sprite("s1",560);c.save();c.set_source_surface(sp,-sp.get_width()/2,-300);c.paint_with_alpha(reveal);c.restore()
        if lab:rr(c,-160,230,320,60,18);fill(c,(0,0,0),.55);text(c,lab,0,260,34,WHT,shadow=0,maxw=300)
        circ(c,0,330,36);fill(c,RED);c.save();c.translate(0,330);c.rotate(2.36);rr(c,-20,-8,40,16,8);fill(c,WHT);c.restore()
    screen(c,x,y,s,rot,scr)
def parcel(c,x,y,s,lab="DRUGS"):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-170,-60);c.line_to(0,-130);c.line_to(170,-60);c.line_to(0,10);c.close_path();fs(c,(.9,.72,.45),INK,7)
    c.move_to(-170,-60);c.line_to(0,10);c.line_to(0,200);c.line_to(-170,120);c.close_path();fs(c,(.82,.6,.35),INK,7)
    c.move_to(170,-60);c.line_to(0,10);c.line_to(0,200);c.line_to(170,120);c.close_path();fs(c,(.75,.53,.3),INK,7)
    rr(c,-150,10,130,60,8);fs(c,WHT,INK,4);text(c,"TO: RAHUL",-85,40,22,INK,shadow=0,maxw=120)
    c.restore()
    if lab:stamp(c,x+40,y+60*s,min(1,s),lab,RED,-.15,58)
def clock(c,x,y,r,t,lab=""):
    if r<2:return
    circ(c,x,y,r);fs(c,WHT,INK,8)
    for i in range(12):a=i*math.pi/6;c.move_to(x+math.cos(a)*r*.8,y+math.sin(a)*r*.8);c.line_to(x+math.cos(a)*r*.9,y+math.sin(a)*r*.9);col(c,INK);c.set_line_width(5);c.stroke()
    for L,sp,w_ in((.5,.6,10),(.75,5,7)):a=t*sp-math.pi/2;c.move_to(x,y);c.line_to(x+math.cos(a)*r*L,y+math.sin(a)*r*L);col(c,INK);c.set_line_width(w_);c.set_line_cap(1);c.stroke()
    if lab:pill(c,x,y+r+55,lab,42,RED)
def sms(c,x,y,s,l1,l2,k=RED):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(min(s,1.05),min(s,1.05))
    rr(c,-400,-130,800,260,36);fs(c,WHT,INK,8);circ(c,-320,-50,40);fill(c,(.2,.35,.7));text(c,"BANK",-320,-50,22,WHT,shadow=0)
    text(c,"SMS",-230,-75,30,(.4,.4,.5),al="l",shadow=0)
    text(c,l1,-250,-15,52,k,al="l",shadow=0,maxw=620);text(c,l2,-250,65,36,INK,al="l",shadow=0,maxw=620)
    c.restore()
def step(c,y,s,n,txt,k,sub=""):
    if s<.02:return
    c.save();c.translate(540,y);c.scale(min(s,1.05),min(s,1.05))
    rr(c,-430,-75,860,150,40);fs(c,k,INK,8);circ(c,-350,0,52);fs(c,WHT,INK,6);text(c,str(n),-350,0,60,INK,shadow=0)
    text(c,txt,40,-12 if sub else 0,62,WHT,ow=7,o=INK,maxw=620)
    if sub:text(c,sub,40,45,32,WHT,shadow=0,maxw=620)
    c.restore()
# ---------- shots ----------
def s_hook(c,u,t):      # 0: Rahul ne koi crime nahi kiya... phir bhi video call par arrest!
    ph=0 if t<T(1)-.05 else 1
    B(c,t,[0,1][ph],True)
    text(c,"VIDEO CALL PE" if ph==0 else "KOI CRIME NAHI...",540,290,96,WHT,ow=12,o=INK,maxw=1000)
    text(c,"ARREST?!" if ph==0 else "PHIR BHI ARREST?!",540,420,120 if ph==0 else 96,YEL,ow=14,o=INK,maxw=1000,rot=-.03+.02*math.sin(t*6))
    vcall(c,740,880,.78,t,rot=.05)
    actor(c,"r2",260,1400,720,t,0.0,who="R",pop=False)
    if ph:stamp(c,740,1160,popin(t,T(2)),"ARRESTED?",RED,-.1,60)
def s_call(c,u,t):      # Main CBI se bol raha hoon
    ph=0 if t<T(5)-.05 else 1
    B(c,t,[2,3][ph],True)
    if ph==0:
        text(c,"ANJAAN VIDEO CALL",540,300,84,WHT,ow=12,o=INK,maxw=1000)
        vcall(c,540,850,popin(t,T(3)-.05)*.95,t)
        q=popin(t,T(3)+.6)
        if q>.02:c.save();c.translate(840,500);c.scale(min(q,1.05),min(q,1.05));c.rotate(.1);pill(c,0,0,"\"CBI\"",56,RED);c.restore()
    else:
        text(c,"\"PARCEL MEIN DRUGS!\"",540,300,84,YEL,ow=12,o=INK,maxw=1000)
        parcel(c,540,760,popin(t,T(5)-.05)*1.3,"")
        q=popin(t,T(5)+.5)
        if q>.02:stamp(c,560,1020,q,"DRUGS",RED,-.12,80)
        actor(c,"s1",900,1400,420,t,T(5)-.05,who="S")
def s_rahul(c,u,t):     # Par maine to koi parcel bheja hi nahi!
    B(c,t,4,True)
    actor(c,"r2",330,1400,900,t,T(6)-.05,who="R")
    parcel(c,790,700,popin(t,T(6)+.2)*.9,"")
    cross(c,790,700,popin(t,T(7))*2.2)
    head(c,"MAINE NAHI BHEJA!",WHT,96)
def s_secret(c,u,t):    # Kisi ko batana mat. Aap digital arrest mein ho!
    ph=0 if t<T(9)-.05 else 1
    B(c,t,[5,6][ph],True)
    vcall(c,360,880,.72,t,rot=-.05)
    if ph==0:
        head(c,"\"KISI KO BATANA MAT!\"",YEL,84)
        q=popin(t,T(8)+.1)
        if q>.02:
            c.save();c.translate(810,700);c.scale(min(q,1.05),min(q,1.05));circ(c,0,0,140);fs(c,WHT,INK,8)
            text(c,"🤐" if False else "SHHH!",0,0,64,RED,shadow=0);c.restore()
        actor(c,"r2",820,1400,420,t,T(8)+.3,who="R")
    else:
        head(c,"\"DIGITAL ARREST!\"",YEL,96)
        clock(c,820,620,popin(t,T(9)+.4)*130,t*3,"2 GHANTE")
        stamp(c,560,1150,popin(t,T(9)+.1),"DIGITAL ARREST",RED,-.08,64)
def s_money(c,u,t):     # Jaanch ke liye, saare paise is account mein bhejo!
    ph=0 if t<T(11)-.05 else 1
    B(c,t,[7,8][ph],True)
    head(c,"\"JAANCH KE LIYE\"" if ph==0 else "\"SAARE PAISE BHEJO!\"",YEL if ph else WHT,90)
    phone(c,540,860,.85)
    def scr(c):
        c.rectangle(-182,-382,364,764);fill(c,(.95,.97,1));c.rectangle(-182,-382,364,110);fill(c,(.35,.3,.8))
        text(c,"SEND MONEY",0,-325,34,WHT,shadow=0)
        text(c,"To: \"Jaanch Account\"",0,-200,28,INK,shadow=0,maxw=330)
        text(c,"₹2,00,000",0,-60,70,INK,shadow=0)
        q=popin(t,T(11)+.6)
        if q>.02:rr(c,-140,120,280,90,45);fill(c,GRN);text(c,"PAY",0,165,44,WHT,shadow=0)
    screen(c,540,860,.85,0,scr)
    if ph:
        for i in range(5):
            a=t-(T(11)+.2+i*.2)
            if a<0:continue
            p=eo(min(1,a*1.5));coin(c,lerp(150,470,p),lerp(1250,900,p)-120*math.sin(p*math.pi),50,"₹")
    actor(c,"s1",900,1400,330,t,T(10)-.05,who="S")
def s_gone(c,u,t):      # 2 lakh bhej diye... aur call kat gaya
    ph=0 if t<T(13)-.05 else 1
    B(c,t,[9,10][ph],True)
    if ph==0:
        head(c,"₹2,00,000 GAYE",YEL,104)
        sms(c,540,700,popin(t,T(12)+.1),"₹2,00,000 DEBITED","A/c XX42 se bheje gaye")
        actor(c,"r2",540,1400,600,t,T(12)-.05,who="R")
    else:
        head(c,"CALL KAT GAYA!",WHT,104)
        phone(c,540,800,.8,.04)
        def scr(c):
            c.rectangle(-182,-382,364,764);fill(c,(.15,.15,.2));text(c,"CALL ENDED",0,-60,46,RED,shadow=0);text(c,"00:00",0,10,36,WHT,shadow=0)
        screen(c,540,800,.8,.04,scr)
        stamp(c,540,1130,popin(t,T(13)+.5),"NUMBER BAND",RED,-.06,60)
def s_drama(c,u,t):     # Ye poora drama tha: darao, akela karo, paise lo
    ph=0 if t<T(15)-.05 else (1 if t<T(16)-.05 else (2 if t<T(17)-.05 else 3))
    B(c,t,[11,12,13,14][ph],True)
    head(c,"YE POORA DRAMA THA!",YEL,92)
    if t<T(15)-.05:
        vcall(c,540,800,popin(t,T(14)-.05)*.62,t,rot=-.04);stamp(c,540,1080,popin(t,T(14)+.5),"NAKLI CALL",RED,-.08,60)
    step(c,560,popin(t,T(15)-.05),1,"DARAO",RED,"\"aap arrest mein ho\"")
    step(c,760,popin(t,T(16)-.05),2,"AKELA KARO",(.55,.35,.9),"\"kisi ko batana mat\"")
    step(c,960,popin(t,T(17)-.05),3,"PAISE LO",(.15,.6,.4),"\"jaanch ke liye bhejo\"")
    actor(c,"g4" if ph<3 else "g2",880,1400,340,t,T(14)-.05,who="G")
def s_mask(c,u,t):      # Priya: Matlab vardi nakli thi, bas darr asli tha!
    ph=0 if t<T(19)-.05 else 1
    B(c,t,[15,16][ph],True)
    rv=cl((t-T(18)-.9)*1.5)
    vcall(c,720,820,.85,t,lab="CBI OFFICER" if rv<.5 else "SCAMMER",reveal=rv,rot=.04)
    if rv>.3:stamp(c,720,560,popin(t,T(18)+1.3),"VARDI NAKLI",RED,-.1,58)
    actor(c,"p3" if ph==0 else "p5",250,1400,720,t,T(18)-.1,who="P")
    head(c,"VARDI NAKLI..." if ph==0 else "BAS DARR ASLI!",WHT if ph==0 else YEL,98)
def s_seekh(c,u,t):     # Aaj ki seekh + card
    ph=0 if t<T(21)-.05 else (1 if t<T(22)-.05 else 2)
    B(c,t,[17,0,6][ph])
    rr(c,90,250,900,120,40);fs(c,YEL,INK,8);text(c,"AAJ KI SEEKH",540,310,72,INK,shadow=0)
    q=popin(t,T(21)-.05)
    if q>.02:
        c.save();c.translate(540,470);c.scale(min(q,1.05),min(q,1.05));pill(c,0,0,"POLICE / CBI / ED",56,(.2,.3,.6));c.restore()
    q=popin(t,T(21)+.3)
    if q>.02:box(c,540,630,q,"VIDEO CALL PAR ARREST = NAHI",None,RED,900,52,WHT)
    rows=[("1. Darao","\"aap arrest mein ho\"",T(22)-.05),("2. Akela karo","\"kisi ko mat batao\"",T(22)+.5),("3. Paise lo","\"jaanch ke liye bhejo\"",T(22)+1.05)]
    for i,(a,b,t0) in enumerate(rows):
        q=popin(t,t0)
        if q>.02:box(c,540,790+i*135,q,a,b,WHT,900,44)
    q=popin(t,T(23)+.2)
    if q>.02:box(c,470,1200,q,"Source: I4C (Grih Mantralaya) advisory",None,WHT,760,32,(.4,.4,.5))
    if ph==0:vcall(c,540,860,popin(t,T(20))*.7,t)
    if ph==1:
        vcall(c,470,1000,.62,t,rot=-.04);cross(c,700,760,popin(t,T(21)+.6)*2.0)
    actor(c,"g3",960,1400,230,t,T(20)-.05,who="G")
def s_share(c,u,t):
    ph=0 if t<T(25)-.05 else 1
    B(c,t,[3,9][ph])
    phone(c,330,880,.62,-.08)
    def scr(c):
        c.rectangle(-182,-382,364,764);fill(c,(.95,.97,1));text(c,"Share",0,-300,40,INK,shadow=0)
        for i in range(3):circ(c,-110+i*110,-160,42);fill(c,[(.3,.8,.45),(1,.5,.6),(.3,.6,1)][i])
        text(c,"VIDEO CALL",0,40,40,RED,shadow=0);text(c,"PE ARREST?",0,95,40,RED,shadow=0)
    screen(c,330,880,.62,-.08,scr)
    q=eo(u*1.4);x,y=lerp(380,620,q),lerp(860,660,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.4,1.4);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,INK,7);c.restore()
    actor(c,"g3",800,1400,480,t,T(24)-.05,who="G")
    if ph:text(c,"HAR ANJAAN CALL UTHATE HO?",540,330,70,YEL,ow=10,o=INK,maxw=1000)
SH=[(0,s_hook),(T(3),s_call),(T(6),s_rahul),(T(8),s_secret),(T(10),s_money),(T(12),s_gone),(T(14),s_drama),(T(18)-.1,s_mask),(T(20),s_seekh),(T(24),s_share)]
SPK={"G":(1,.78,.2),"P":(1,.6,.85),"R":(.55,.9,1),"S":(1,.5,.45)}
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
    z=1+.02*min(u,3)+.006*max(0,u-3)+.04*(1-eo(u*5))*(i>0)
    c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);SH[i][1](c,u,t);c.restore()
    caps(c,t)
    if i>0 and u<.05:col(c,WHT,.3*(1-u/.05));c.paint()
    return S
def raw(f):S=surf(f);S.flush();return bytes(S.get_data())
