# Reel 3 (19 Dec 2026): gold jewellery bill = sona + making charge + 3% GST. Engine copied from reels/season2/day02/src/story.py; poses reused from day01/src/assets.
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
GOLD=(1,.78,.2);DGOLD=(.75,.5,.05)
def rateboard(c,x,y,s,flash=0):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-330,-210,660,420,34);fs(c,(.16,.12,.22),INK,10);rr(c,-310,-190,620,380,26);col(c,GOLD);c.set_line_width(6);c.stroke()
    text(c,"AAJ KA GOLD RATE",0,-130,42,GOLD,shadow=0)
    text(c,"22 CARAT · 10 GRAM",0,-65,34,WHT,shadow=0)
    text(c,"₹1,17,000",0,40,104,(1,.9,.4) if not flash else WHT,shadow=0)
    text(c,"(example, Dec 2026)",0,135,28,(.8,.8,.9),shadow=0)
    c.restore()
def goldbar(c,x,y,s,lab=""):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-200,60);c.line_to(200,60);c.line_to(150,-60);c.line_to(-150,-60);c.close_path();fs(c,GOLD,DGOLD,8)
    c.move_to(-150,-60);c.line_to(150,-60);c.line_to(120,-90);c.line_to(-120,-90);c.close_path();fs(c,(1,.9,.5),DGOLD,6)
    text(c,"10 g",0,5,56,(.55,.35,.02),shadow=0)
    if lab:pill(c,0,140,lab,46,DGOLD)
    c.restore()
def chain(c,x,y,s,t=0,lab=""):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    n=18
    for i in range(n):
        a=math.pi*.1+math.pi*.8*i/(n-1);px=170*math.cos(a);py=-40+150*math.sin(a)
        c.save();c.translate(px,py);c.rotate(a+(i%2)*1.57);ell(c,0,0,20,12);col(c,DGOLD);c.set_line_width(7);c.stroke();c.restore()
    c.move_to(0,110);c.line_to(-42,165);c.line_to(0,235);c.line_to(42,165);c.close_path();fs(c,GOLD,DGOLD,6)
    circ(c,0,170,14);fill(c,RED)
    sp=.5+.5*math.sin(t*7)
    for dx,dy in((-120,40),(110,70),(10,250)):star(c,dx,dy,16*sp)
    if lab:pill(c,0,320,lab,42,DGOLD)
    c.restore()
def star(c,x,y,r):
    if r<1:return
    c.move_to(x,y-r*2);c.line_to(x+r*.5,y-r*.5);c.line_to(x+r*2,y);c.line_to(x+r*.5,y+r*.5);c.line_to(x,y+r*2);c.line_to(x-r*.5,y+r*.5);c.line_to(x-r*2,y);c.line_to(x-r*.5,y-r*.5);c.close_path();fill(c,WHT,.95)
def bill(c,x,y,s,rows,total,rot=0):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    h=200+len(rows)*80
    rr(c,-270,-h/2-60,540,h+120,24);fs(c,WHT,INK,7);c.rectangle(-270,-h/2-60,540,90);fill(c,DGOLD);rr(c,-270,-h/2-60,540,h+120,24);col(c,INK);c.set_line_width(7);c.stroke()
    text(c,"JEWELLERY BILL",0,-h/2-15,40,WHT,shadow=0)
    for i,(a,b,k) in enumerate(rows):
        yy=-h/2+80+i*80;text(c,a,-245,yy,36,INK,al="l",shadow=0);text(c,b,245,yy,38,k,al="r",shadow=0)
    yy=-h/2+80+len(rows)*80;c.rectangle(-240,yy-30,480,5);fill(c,INK)
    text(c,"TOTAL",-245,yy+40,44,INK,al="l",shadow=0);text(c,total,245,yy+40,52,RED,al="r",shadow=0)
    c.restore()
def hammer(c,x,y,s,t):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(-.6+.5*abs(math.sin(t*6)))
    rr(c,-14,-20,28,220,12);fs(c,(.6,.4,.25),INK,6);rr(c,-70,-70,140,60,14);fs(c,(.6,.6,.68),INK,6);c.restore()
def umbrella(c,x,y,w_,s,lab):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-w_/2,0);c.curve_to(-w_/2,-170,w_/2,-170,w_/2,0)
    for i in range(4,-1,-1):c.curve_to(-w_/2+w_*(i+.5)/5+40,-40,-w_/2+w_*(i+.5)/5-40,-40,-w_/2+w_*i/5,0) if False else None
    c.close_path();fs(c,RED,INK,8)
    text(c,lab,0,-70,64,WHT,shadow=0);c.restore()
J=lambda c,x,y,s:chain(c,x,y,s,0)
def s_hook(c,u,t):      # 0: sone ka rate 1,17,000 ... bill 1,32,000
    B(c,t,0,True)
    text(c,"RATE ₹1,17,000...",540,300,92,WHT,ow=12,o=INK,maxw=1000)
    text(c,"BILL ₹1,32,000?!",540,430,104,YEL,ow=14,o=INK,maxw=1000,rot=-.03+.02*math.sin(t*6))
    rateboard(c,540,660,.85,0)
    actor(c,"p1",250,1400,580,t,0.0,who="P",pop=False)
    actor(c,"r1",840,1400,560,t,0.0,who="R",pop=False)
def s_bill(c,u,t):      # par Priya ka bill
    B(c,t,1)
    actor(c,"p2",250,1400,760,t,T(2)-.05,who="P")
    chain(c,720,420,popin(t,T(2)+.2)*.6,t)
    bill(c,720,880,popin(t,T(2)+.1)*.95,[("Chain, 10 gram","…",INK)],"?",.04)
    text(c,"PRIYA KA BILL",540,300,90,WHT,ow=10,o=INK)
def s_bill2(c,u,t):     # 1,32,000!
    B(c,t,2,True)
    bill(c,540,780,1.15,[("Chain, 10 gram","…",INK)],"₹1,32,561",-.02)
    stamp(c,440,1170,popin(t,T(3)+.5),"₹15,000 ZYADA?",RED,-.06,70)
    actor(c,"g2",900,1400,330,t,T(3),who="G")
    text(c,"BOARD SE ZYADA!",540,300,86,YEL,ow=10,o=INK)
def s_shock(c,u,t):     # Priya: 15,000 zyada? kyun?
    B(c,t,3,True)
    actor(c,"p3",540,1400,960,t,T(4)-.05,who="P")
    q=popin(t,T(4)+.2)
    if q>.02:text(c,"₹15,000 ZYADA?",540,320,int(96*min(1,q))+1,YEL,ow=12,o=INK,rot=.02*math.sin(t*9))
    for i in range(3):
        k=popin(t,T(4)+.8+.18*i);text(c,"?",[150,930,190][i],[560,620,900][i],int(120*min(1,k))+1,WHT,ow=10,o=INK) if k>.02 else None
def s_board(c,u,t):     # board ka rate
    B(c,t,4)
    rateboard(c,540,760,popin(t,T(5)-.05)*1.2,0)
    text(c,"BOARD KA RATE",540,300,92,WHT,ow=10,o=INK)
    actor(c,"g1",880,1400,360,t,T(5),who="G")
def s_onlygold(c,u,t):  # sirf sone ki keemat
    B(c,t,5,True)
    text(c,"SIRF SONE KI KEEMAT",540,300,82,WHT,ow=10,o=INK,maxw=1000)
    goldbar(c,540,700,popin(t,T(6)-.05)*1.5)
    q=popin(t,T(6)+.6)
    if q>.02:c.save();c.translate(540,940);c.scale(min(q,1.05),min(q,1.05));pill(c,0,0,"= ₹1,17,000",64,DGOLD);c.restore()
    actor(c,"g3",880,1400,330,t,T(6)+.2,who="G")
def s_rahul(c,u,t):     # Rahul: to baaki paise kis baat ke?
    B(c,t,6,True)
    actor(c,"r1",420,1400,900,t,T(7)-.05,who="R")
    q=popin(t,T(7)+.3)
    if q>.02:text(c,"BAAKI ₹15,000 KISKE?",540,320,int(84*min(1,q))+1,YEL,ow=12,o=INK,maxw=1000)
    q=popin(t,T(7)+.6)
    if q>.02:
        c.save();c.translate(850,800);c.scale(q,q);circ(c,0,0,110);fs(c,WHT,INK,8);text(c,"?",0,5,140,RED,shadow=0);c.restore()
def s_making(c,u,t):    # pehla, making charge
    B(c,t,7,True)
    rr(c,90,250,900,120,40);fs(c,YEL,INK,8);text(c,"1. MAKING CHARGE",540,310,72,INK,shadow=0)
    goldbar(c,300,800,popin(t,T(8)+.1)*.9)
    arrow(c,450,800,600,800,WHT,18,min(1,popin(t,T(8)+.6)))
    chain(c,800,700,popin(t,T(8)+.9)*.85,t)
    actor(c,"g1",880,1400,330,t,T(8),who="G")
def s_karigar(c,u,t):   # yaani banaane ki mazdoori
    B(c,t,8)
    text(c,"= BANAANE KI MAZDOORI",540,310,74,WHT,ow=10,o=INK,maxw=1000)
    rr(c,140,620,800,420,40);fs(c,(.98,.94,.85),INK,8)
    text(c,"KARIGAR KA KAAM",540,680,44,DGOLD,shadow=0)
    chain(c,430,800,popin(t,T(9)+.1)*.75,t)
    hammer(c,760,880,popin(t,T(9)+.3),t)
    for i in range(5):
        a=(t*3+i*1.3)%1;star(c,640+math.cos(i*1.7)*90*a,880-120*a,10*(1-a)) if t>T(9)+.4 else None
    actor(c,"g3",880,1400,330,t,T(9)+.1,who="G")
def s_making2(c,u,t):   # kareeb 12,000
    B(c,t,9,True)
    text(c,"MAKING CHARGE",540,300,88,WHT,ow=10,o=INK)
    q=popin(t,T(10)-.05)
    if q>.02:c.save();c.translate(540,560);c.scale(min(q,1.05),min(q,1.05));pill(c,0,0,"+ ₹11,700",110,(.85,.3,.2));c.restore()
    q=popin(t,T(10)+.6)
    if q>.02:
        c.save();c.translate(540,800);c.scale(min(q,1.05),min(q,1.05));rr(c,-430,-110,860,220,30);fs(c,WHT,INK,7)
        text(c,"Yahan sone ka 10% (example)",0,-40,44,INK,shadow=0,maxw=820);text(c,"Design ke hisaab se 5% se 30% tak",0,40,38,(.4,.4,.5),shadow=0,maxw=820);c.restore()
    actor(c,"g1",880,1400,330,t,T(10),who="G")
def s_gst(c,u,t):       # phir 3% GST
    B(c,t,10,True)
    rr(c,90,250,900,120,40);fs(c,YEL,INK,8);text(c,"2. GST",540,310,72,INK,shadow=0)
    q=popin(t,T(11)+.2)
    if q>.02:
        c.save();c.translate(540,690);c.scale(min(q,1.05)*1.6,min(q,1.05)*1.6);circ(c,0,0,140);fs(c,(.15,.35,.8),INK,8);text(c,"3%",0,-15,110,WHT,shadow=0);text(c,"GST",0,70,46,YEL,shadow=0);c.restore()
    actor(c,"g4",880,1400,330,t,T(11),who="G")
def s_sarkar(c,u,t):    # yaani sarkaar ka tax
    B(c,t,11)
    text(c,"= SARKAAR KA TAX",540,310,86,WHT,ow=10,o=INK,maxw=1000)
    bank(c,540,1080,popin(t,T(12)-.05)*1.1,"SARKAAR")
    for i in range(3):
        a=t-(T(12)+.4+i*.35)
        if a<0:continue
        p=eo(min(1,a*1.4));coin(c,lerp(150,470+i*70,p),lerp(500,760,p)-120*math.sin(p*math.pi),40,"₹")
    actor(c,"g1",900,1400,330,t,T(12),who="G")
def blocks(c,t,show_u):
    # gold block + mazdoori block, umbrella of GST over both
    q=popin(t,T(13)-.05);bar(c,380,1180,300,520*min(1,q),GOLD,"","",1) if q>.02 else None
    if q>.5:text(c,"SONA",380,1000,52,INK,shadow=0);text(c,"₹1,17,000",380,1080,44,INK,shadow=0)
    q=popin(t,T(14)+.6);bar(c,720,1180,300,140*min(1,q),(.95,.55,.3),"","",1) if q>.02 else None
    if q>.5:text(c,"MAZDOORI",720,1080,42,INK,shadow=0);text(c,"₹11,700",720,1135,38,INK,shadow=0)
    if show_u:
        q=popin(t,T(15)-.05)
        if q>.02:
            c.save();c.translate(550,620);c.scale(min(q,1.05),min(q,1.05));rr(c,-370,-70,740,140,70);fs(c,(.15,.35,.8),INK,8);text(c,"3% GST = ₹3,861",0,0,60,WHT,shadow=0);c.restore()
            arrow(c,450,700,390,850,WHT,14,min(1,q));arrow(c,650,700,710,970,WHT,14,min(1,q))
def s_aha(c,u,t):       # aur ye tax, sone aur mazdoori
    B(c,t,12,True)
    text(c,"TAX KIS PAR LAGA?",540,310,86,WHT,ow=10,o=INK,maxw=1000)
    blocks(c,t,False)
def s_aha2(c,u,t):      # dono par lagta hai
    B(c,t,13,True)
    text(c,"DONO PAR!",540,310,110,YEL,ow=12,o=INK)
    blocks(c,t,True)
def s_laugh(c,u,t):     # Rahul: mazdoori par bhi tax!
    B(c,t,14,True)
    actor(c,"r2",540,1400,960,t,T(16)-.3,who="R")
    q=popin(t,T(16)+.1)
    if q>.02:text(c,"MAZDOORI PAR BHI TAX!",540,320,int(80*min(1,q))+1,YEL,ow=12,o=INK,maxw=1020,rot=.03*math.sin(t*8))
    for i in range(4):
        k=popin(t,T(16)+.4+i*.15)
        if k>.02:coin(c,[170,910,150,930][i],[620,600,950,980][i],55*min(1,k),"3%")
def s_seekh(c,u,t):     # aaj ki seekh: gehne ka bill = sona + mazdoori + GST
    ph=0 if t<T(18)-.05 else (1 if t<T(19)+1.3 else 2)
    B(c,t,[15,16,17][ph])
    rr(c,90,250,900,120,40);fs(c,YEL,INK,8);text(c,"AAJ KI SEEKH",540,310,72,INK,shadow=0)
    q=popin(t,T(18)-.05)
    if q>.02:
        c.save();c.translate(540,470);c.scale(min(q,1.05),min(q,1.05));pill(c,0,0,"GEHNE KA BILL =",60,DGOLD);c.restore()
    if t<T(19)-.05:chain(c,540,760,popin(t,T(17)+.1)*1.1,t)
    items=[("SONA","₹1,17,000",GOLD,T(19)-.05),("+ MAZDOORI","₹11,700",(.95,.55,.3),T(19)+.6),("+ 3% GST","₹3,861",(.4,.65,1),T(19)+1.6)]
    for i,(a,b,k,t0) in enumerate(items):
        q=popin(t,t0)
        if q<.02:continue
        c.save();c.translate(540,640+i*150);c.scale(min(q,1.05),min(q,1.05));rr(c,-400,-60,800,120,30);fs(c,k,INK,7)
        text(c,a,-370,0,50,INK,al="l",shadow=0);text(c,b,370,0,52,INK,al="r",shadow=0);c.restore()
    q=popin(t,T(19)+2.4)
    if q>.02:
        c.save();c.translate(540,1110);c.scale(min(q,1.05),min(q,1.05));rr(c,-400,-60,800,120,30);fs(c,WHT,INK,7)
        text(c,"= ₹1,32,561",0,0,62,RED,shadow=0);c.restore()
    actor(c,"g3",960,1400,260,t,T(17)-.05,who="G")
def s_share(c,u,t):
    ph=0 if t<T(21)-.05 else 1
    B(c,t,[0,9][ph])
    phone(c,330,880,.62,-.08)
    def scr(c):
        c.rectangle(-182,-382,364,764);fill(c,(.95,.97,1));text(c,"Share",0,-300,40,INK,shadow=0)
        for i in range(3):circ(c,-110+i*110,-160,42);fill(c,[(.3,.8,.45),(1,.5,.6),(.3,.6,1)][i])
        chain(c,0,60,.55,t)
    screen(c,330,880,.62,-.08,scr)
    q=eo(u*1.4);x,y=lerp(380,620,q),lerp(860,660,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.4,1.4);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,INK,7);c.restore()
    actor(c,"g3",800,1400,480,t,T(20)-.05,who="G")
    if ph:text(c,"SHAADI KE GEHNE?",540,330,80,YEL,ow=10,o=INK,maxw=1000)
SH=[(0,s_hook),(T(2),s_bill),(T(3),s_bill2),(T(4),s_shock),(T(5),s_board),(T(6),s_onlygold),(T(7),s_rahul),(T(8),s_making),(T(9),s_karigar),(T(10),s_making2),(T(11),s_gst),(T(12),s_sarkar),(T(13),s_aha),(T(15),s_aha2),(T(16)-.3,s_laugh),(T(17),s_seekh),(T(20),s_share)]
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
