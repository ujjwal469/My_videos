# Reel 2 (17 Dec 2026): credit score / CIBIL. Engine copied from reels/season2/day01/src/story.py; poses reused from day01/src/assets.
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
# ---------- Reel 2 (17 Dec 2026): credit score / CIBIL — props ----------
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
def gauge(c,x,y,s,val,lab="",k=GRN,show=True):
    """score meter 300-900, centre-bottom at (x,y); val=None hides needle"""
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    segs=[(RED,300,550),((1,.6,.2),550,700),(YEL,700,750),(GRN,750,900)]
    for kk,a,b in segs:
        a0=math.pi+(a-300)/600*math.pi;a1=math.pi+(b-300)/600*math.pi
        c.new_sub_path();c.arc(0,0,250,a0,a1);c.arc_negative(0,0,165,a1,a0);c.close_path();fs(c,kk,INK,6)
    text(c,"300",-208,45,34,WHT,ow=6,o=INK);text(c,"900",208,45,34,WHT,ow=6,o=INK)
    if val is not None:
        a=math.pi+(val-300)/600*math.pi
        col(c,INK);c.set_line_width(16);c.set_line_cap(1);c.move_to(0,0);c.line_to(150*math.cos(a),150*math.sin(a));c.stroke()
        circ(c,0,0,28);fs(c,WHT,INK,6)
        if show:rr(c,-120,55,240,100,30);fs(c,WHT,INK,6);text(c,str(int(val)),0,106,70,k,shadow=0)
    if lab:text(c,lab,0,-300,52,WHT,ow=8,o=INK)
    c.restore()
def bank(c,x,y,s):
    """bank building, bottom-centre (x,y)"""
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-260,-330);c.line_to(0,-450);c.line_to(260,-330);c.close_path();fs(c,(.95,.93,.88),INK,8)
    text(c,"BANK",0,-370,52,INK,shadow=0)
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
def card(c,x,y,s,rot=0):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-170,-105,340,210,24);fs(c,(.25,.3,.6),INK,7);rr(c,-130,-45,60,45,8);fs(c,YEL,INK,4)
    text(c,"CREDIT CARD",0,55,30,WHT,shadow=0);c.restore()
# ---------- shots ----------
def s_hook(c,u,t):      # 0: Rahul salary zyada... loan Priya ko
    B(c,t,0,True)
    text(c,"SALARY ZYADA...",540,320,100,WHT,ow=12,o=INK,maxw=980)
    text(c,"LOAN NAHI?!",540,460,120,YEL,ow=14,o=INK,maxw=980,rot=-.03+.02*math.sin(t*6))
    actor(c,"r1",290,1400,800,t,0.0,who="R",pop=False)
    actor(c,"p1",800,1400,800,t,0.0,who="P",pop=False)
    q=1
    if q>.02:c.save();c.translate(290,555);c.scale(min(q,1.05),min(q,1.05));pill(c,0,0,"SALARY ZYADA",40,(.15,.35,.8));c.restore()
    pill(c,290,1310,"RAHUL",40,(.15,.35,.8));pill(c,800,1310,"PRIYA",40,(.75,.15,.45))
def s_hook2(c,u,t):     # loan mila Priya ko: stamps
    B(c,t,1,True)
    text(c,"LOAN KISKO MILA?",540,320,90,WHT,ow=10,o=INK,maxw=980)
    actor(c,"r2",290,1400,700,t,T(1)-.05,who="R")
    actor(c,"p5",800,1400,700,t,T(1)-.05,who="P")
    stamp(c,800,560,popin(t,T(1)+.9),"APPROVED",GRN,-.12,60)
    stamp(c,290,560,popin(t,T(1)+1.4),"NAHI",RED,.1,60)
def s_shock(c,u,t):     # Rahul: meri salary to zyada hai
    B(c,t,2,True)
    actor(c,"r2",540,1400,980,t,T(2)-.05,who="R")
    q=popin(t,T(2)+.5)
    if q>.02:text(c,"PAR SALARY TO ZYADA HAI!",540,330,int(70*min(1,q))+1,YEL,ow=10,o=INK,maxw=1000,rot=.02*math.sin(t*9))
    for i in range(3):
        k=popin(t,T(2)+.8+.15*i);text(c,"?",[150,930,170][i],[560,620,900][i],int(110*min(1,k))+1,WHT,ow=10,o=INK) if k>.02 else None
def s_bank(c,u,t):      # bank ne credit score bhi dekha
    B(c,t,3)
    bank(c,540,980,popin(t,T(3)-.05)*1.15)
    q=popin(t,T(4)-.2)
    if q>.02:c.save();c.translate(540,360);c.scale(min(q,1.05),min(q,1.05));pill(c,0,0,"CREDIT SCORE BHI DEKHA",54,RED);c.restore()
    # magnifier
    q=popin(t,T(3)+.5)
    if q>.02:
        x=540+90*math.sin(t*2);c.save();c.translate(x,1060);c.scale(q,q);circ(c,0,0,110);col(c,(.8,.95,1),.5);c.fill_preserve();col(c,INK);c.set_line_width(16);c.stroke()
        c.set_line_cap(1);c.move_to(78,78);c.line_to(170,170);c.set_line_width(30);c.stroke();c.restore()
    actor(c,"g1",880,1400,380,t,T(3)+.1,who="G")
def s_num(c,u,t):       # yaani ek number
    B(c,t,4,True)
    text(c,"CREDIT SCORE",540,320,96,WHT,ow=12,o=INK)
    q=popin(t,T(5)+.2)
    if q>.02:c.save();c.translate(540,450);c.scale(min(q,1.05),min(q,1.05));pill(c,0,0,"= EK NUMBER (300 se 900)",48,(.15,.35,.8));c.restore()
    v=300+600*(.5+.5*math.sin((t-T(5))*1.6-1.57)) if t>T(5)+.6 else None
    gauge(c,540,1000,popin(t,T(5)-.05)*1.2,v,"",show=False)
    actor(c,"g3",880,1400,330,t,T(6),who="G")
def s_habit(c,u,t):     # udhaar time par lautaate ho ya nahi
    B(c,t,5,True)
    text(c,"YE NUMBER BATATA HAI:",540,320,74,WHT,ow=10,o=INK,maxw=1000)
    q=popin(t,T(7)-.05)
    if q>.02:
        c.save();c.translate(540,560);c.scale(min(q,1.05),min(q,1.05));rr(c,-440,-90,880,180,30);fs(c,WHT,INK,7)
        text(c,"UDHAAR LAUTAYA...",0,0,60,INK,shadow=0);c.restore()
    for j,(lab,k,f) in enumerate([("TIME PAR",GRN,tick),("LATE",RED,cross)]):
        q=popin(t,T(8)-.1+j*.6)
        if q<.02:continue
        x=300+j*480;c.save();c.translate(x,900);c.scale(min(q,1.05),min(q,1.05));rr(c,-200,-150,400,300,36);fs(c,WHT,INK,7)
        f(c,0,-40,1.3);text(c,lab,0,95,52,k,shadow=0);c.restore()
    actor(c,"g1",540,1400,300,t,T(7),who="G")
def s_priya(c,u,t):     # Priya: har kist time par bhari
    B(c,t,6 if t<T(10)-.05 else 17)
    actor(c,"p2",300,1400,860,t,T(9)-.05,who="P")
    phone(c,780,820,.75,.06)
    def scr(c):
        c.rectangle(-182,-382,364,764);fill(c,(.95,.97,1));text(c,"Phone EMI",0,-300,40,INK,shadow=0)
        tick(c,0,-120,1.5*min(1,popin(t,T(9)+.8)));text(c,"PAID",0,0,64,GRN,shadow=0)
        text(c,"Time par",0,90,40,(.4,.4,.5),shadow=0)
    screen(c,780,820,.75,.06,scr)
    q=popin(t,T(10)-.05)
    if q>.02:c.save();c.translate(540,330);c.scale(min(q,1.05),min(q,1.05));pill(c,0,0,"EMI = HAR MAHINE KI KIST",52,(.75,.15,.45));c.restore()
def s_cal(c,u,t):       # every month, on time
    B(c,t,7,True)
    text(c,"HAR MAHINE: TIME PAR",540,320,80,WHT,ow=10,o=INK,maxw=1000)
    mon=["JAN","FEB","MAR","APR","MAY","JUN"]
    for i,m in enumerate(mon):
        q=popin(t,T(11)-.05+i*.14)
        if q<.02:continue
        x=230+(i%3)*310;y=640+(i//3)*330
        c.save();c.translate(x,y);c.scale(min(q,1.05)*.8,min(q,1.05)*.8);cal(c,0,0,1,m);c.restore()
        tick(c,x+95,y+90,min(1,popin(t,T(11)+.15+i*.14))*.9)
    actor(c,"p5",540,1400,330,t,T(11),who="P")
def s_rahul(c,u,t):     # Rahul paid card bill late, again and again
    B(c,t,8 if t<T(13)-.05 else 18)
    actor(c,"r1",260,1400,820,t,T(12)-.05,who="R")
    paper(c,720,820,popin(t,T(12)+.3)*1.05,"CREDIT CARD BILL",["Due date:","15 tareekh"],.05)
    card(c,720,450,popin(t,T(12)+.1),-.1)
    for i in range(3):
        stamp(c,720+(i-1)*70,960+i*70,popin(t,T(13)+i*.35),"LATE",RED,-.2+i*.15,56)
def s_excuse(c,u,t):    # bas kuch din hi late tha
    B(c,t,9,True)
    actor(c,"r1",680,1400,880,t,T(14)-.05,who="R")
    q=popin(t,T(14)+.1);cal(c,250,700,1.0*min(q,1.05),"+3 DIN") if q>.02 else None
    q=popin(t,T(14)+.6)
    if q>.02:text(c,"BAS KUCH DIN?",540,330,int(92*min(1,q))+1,YEL,ow=12,o=INK)
def s_cibil(c,u,t):     # bank har late payment CIBIL ko bata deta hai
    B(c,t,10)
    bank(c,250,860,popin(t,T(15)-.05)*.62)
    q=popin(t,T(16)-.1)
    if q>.02:
        c.save();c.translate(800,700);c.scale(min(q,1.05),min(q,1.05));rr(c,-200,-170,400,300,30);fs(c,WHT,INK,8)
        text(c,"CIBIL",0,-70,80,(.15,.35,.8),shadow=0);text(c,"sabke udhaar",0,20,34,INK,shadow=0);text(c,"ka hisaab",0,70,34,INK,shadow=0);c.restore()
    # flying LATE notes bank -> CIBIL
    for i in range(3):
        a=t-(T(15)+.6+i*.5)
        if a<0:continue
        p=eo(min(1,a*1.2));x=lerp(300,700+i*90,p);y=lerp(560,980,p)-200*math.sin(p*math.pi)
        stamp(c,x,y,.55,"LATE",RED,-.1+i*.1,50)
    text(c,"HAR LATE PAYMENT KI KHABAR",540,330,62,WHT,ow=8,o=INK,maxw=1000)
    actor(c,"g1",540,1400,330,t,T(15),who="G")
def s_score(c,u,t):     # Priya 800, Rahul 650
    B(c,t,11 if t<T(18)-.05 else 12,True)
    text(c,"ISLIYE SCORE:",540,300,86,WHT,ow=10,o=INK)
    gp=eo((t-T(17)-.4)*1.0) if t>T(17)+.4 else 0
    gauge(c,290,820,popin(t,T(17))*.78,300+500*gp if gp>0 else None,"PRIYA",GRN,gp>.97)
    gr=eo((t-T(18)-.3)*1.0) if t>T(18)+.3 else 0
    gauge(c,790,820,popin(t,T(18)-.05)*.78,300+350*gr if gr>0 else None,"RAHUL",(1,.5,.1),gr>.97)
    if t>T(18)-.05:
        actor(c,"p5",290,1400,380,t,T(17)+.2,who="P");actor(c,"r2",790,1400,380,t,T(18)+.3,who="R")
    else:actor(c,"p5",290,1400,380,t,T(17)+.2,who="P")
    text(c,"(example ke numbers)",540,1015,30,WHT,shadow=0)
def s_seekh(c,u,t):
    ph=0 if t<T(20)-.05 else (1 if t<T(21)-.05 else 2)
    B(c,t,[13,14,19][ph])
    rr(c,90,280,900,120,40);fs(c,YEL,INK,8);text(c,"AAJ KI SEEKH",540,340,68,INK,shadow=0)
    q=popin(t,T(20)-.05)
    if q>.02:
        c.save();c.translate(540,540);c.scale(min(q,1.05),min(q,1.05));rr(c,-450,-80,900,160,30);fill(c,WHT,.95)
        text(c,"Credit score = kamaai NAHI",0,0,52,RED,shadow=0,maxw=860);c.restore()
    q=popin(t,T(21)-.05)
    if q>.02:
        c.save();c.translate(540,740);c.scale(min(q,1.05),min(q,1.05));rr(c,-450,-80,900,160,30);fill(c,WHT,.95)
        text(c,"= udhaar lautaane ki AADAT",0,0,52,GRN,shadow=0,maxw=860);c.restore()
        tick(c,420,960,min(1,popin(t,T(21)+.4)));cross(c,660,960,min(1,popin(t,T(21)+.7)))
    actor(c,"g1",850,1400,360,t,T(19)-.05,who="G")
def s_share(c,u,t):
    ph=0 if t<T(24)-.05 else 1
    B(c,t,[15,16][ph])
    phone(c,330,880,.62,-.08)
    def scr(c):
        c.rectangle(-182,-382,364,764);fill(c,(.95,.97,1));text(c,"Share",0,-300,40,INK,shadow=0)
        for i in range(3):circ(c,-110+i*110,-160,42);fill(c,[(.3,.8,.45),(1,.5,.6),(.3,.6,1)][i])
    screen(c,330,880,.62,-.08,scr)
    q=eo(u*1.4);x,y=lerp(380,620,q),lerp(860,660,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.4,1.4);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,INK,7);c.restore()
    actor(c,"g3",800,1400,480,t,T(23)-.05,who="G")
    if ph:
        text(c,"BILL KI TAAREEKH?",540,330,80,YEL,ow=10,o=INK,maxw=1000)
SH=[(0,s_hook),(T(1),s_hook2),(T(2),s_shock),(T(3),s_bank),(T(5),s_num),(T(7),s_habit),(T(9),s_priya),(T(11),s_cal),(T(12),s_rahul),(T(14),s_excuse),(T(15),s_cibil),(T(17),s_score),(T(19),s_seekh),(T(23),s_share)]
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
