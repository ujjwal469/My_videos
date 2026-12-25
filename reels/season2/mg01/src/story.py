# Motion-graphics Reel MG1 (25 Dec 2026): RBI digital fraud compensation (no characters). Engine copied from reels/season2/day07/src/story.py.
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
    if s<.02:return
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
    if s<.02:return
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
# ---------- Reel 6 props ----------
def hbill(c,x,y,s,rows,title="HOSPITAL BILL",rot=0,hl=-1,strike=None):
    """hospital bill paper centred at (x,y); rows=[(label,amount)]"""
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(min(s,1.05),min(s,1.05))
    h=170+len(rows)*86
    rr(c,-260,-h/2,520,h,24);fs(c,WHT,INK,7);c.rectangle(-260,-h/2,520,96);fill(c,(.85,.2,.3));rr(c,-260,-h/2,520,h,24);col(c,INK);c.set_line_width(7);c.stroke()
    circ(c,-205,-h/2+48,28);fill(c,WHT);c.rectangle(-213,-h/2+30,16,36);fill(c,RED);c.rectangle(-223,-h/2+40,36,16);fill(c,RED)
    text(c,title,20,-h/2+48,40,WHT,shadow=0,maxw=380)
    for i,(a,b) in enumerate(rows):
        yy=-h/2+150+i*86
        if i==hl:rr(c,-245,yy-38,490,76,14);fill(c,(1,.9,.4))
        text(c,a,-230,yy,34,INK,al="l",shadow=0,maxw=280);text(c,b,230,yy,36,INK,al="r",shadow=0,maxw=200)
        if strike is not None and i in strike:col(c,RED);c.set_line_width(8);c.move_to(-235,yy);c.line_to(235,yy);c.stroke()
    c.restore()
def hospital(c,x,y,s):
    """hospital building, bottom-centre (x,y)"""
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-230,-420,460,420,14);fs(c,(.93,.96,1),INK,8);rr(c,-80,-520,160,110,14);fs(c,WHT,INK,7)
    c.rectangle(-14,-500,28,70);fill(c,RED);c.rectangle(-35,-479,70,28);fill(c,RED)
    for r_ in range(3):
        for k in range(4):rr(c,-190+k*100,-380+r_*100,70,60,8);fs(c,(.6,.8,1),INK,4)
    rr(c,-55,-110,110,110,8);fs(c,(.45,.65,.9),INK,5)
    c.restore()
def bed(c,x,y,s,lab="",k=BLU):
    """hospital room card: bed + price, centre (x,y)"""
    if s<.02:return
    c.save();c.translate(x,y);c.scale(min(s,1.05),min(s,1.05))
    rr(c,-230,-200,460,400,30);fs(c,(.97,.98,1),INK,8)
    rr(c,-170,-20,340,70,16);fs(c,(.75,.85,1),INK,6);rr(c,-170,-70,110,60,18);fs(c,WHT,INK,5)
    c.rectangle(-180,-120,22,230);fill(c,INK);c.rectangle(158,-40,22,150);fill(c,INK)
    text(c,"ROOM",0,-150,40,INK,shadow=0)
    if lab:pill(c,0,150,lab,46,k)
    c.restore()
def doctor(c,x,y,s,lab="DOCTOR"):
    """doctor bust, centre of face (x,y)"""
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-160,300);c.curve_to(-160,140,-100,100,0,100);c.curve_to(100,100,160,140,160,300);c.close_path();fs(c,WHT,INK,7)
    c.move_to(-30,100);c.line_to(0,170);c.line_to(30,100);c.close_path();fill(c,(.45,.7,.95))
    col(c,INK);c.set_line_width(8);c.move_to(-60,110);c.curve_to(-90,230,40,260,50,200);c.stroke();circ(c,50,200,16);fs(c,(.7,.7,.75),INK,4)
    ell(c,0,0,95,112);fs(c,(.93,.72,.55),INK,7)
    c.move_to(-98,-20);c.curve_to(-100,-140,100,-140,98,-20);c.curve_to(60,-80,-60,-80,-98,-20);fs(c,(.2,.14,.1),INK,5)
    for d in(-1,1):circ(c,d*36,0,10);fill(c,INK)
    c.move_to(-30,45);c.curve_to(-10,62,10,62,30,45);col(c,INK);c.set_line_width(7);c.stroke()
    if lab:pill(c,0,340,lab,40,(.2,.55,.75))
    c.restore()
def anchor(c,x,y,s,lab="KAMRA"):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);col(c,(.35,.38,.45));c.set_line_width(26);c.set_line_cap(1)
    c.move_to(0,-120);c.line_to(0,110);c.stroke();c.arc(0,30,110,.25,math.pi-.25);c.stroke();c.move_to(-70,-60);c.line_to(70,-60);c.stroke()
    circ(c,0,-150,34);col(c,(.35,.38,.45));c.set_line_width(18);c.stroke()
    pill(c,0,190,lab,44,RED);c.restore()
def qmark(c,x,y,s,k=YEL):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(min(s,1.05),min(s,1.05));text(c,"?",0,0,200,k,ow=14,o=INK);c.restore()
# ---------- motion-graphics look (no characters) ----------
GOLD=(1,.8,.2);MINT=(.25,.9,.6);CORAL=(1,.35,.38);SKY=(.4,.75,1)
MPAL=[((.06,.09,.22),(.02,.03,.1)),((.35,.05,.1),(.12,.02,.05)),((.04,.2,.25),(.01,.07,.1)),((.15,.08,.3),(.05,.02,.12)),((.05,.22,.12),(.01,.08,.05)),
((.25,.12,.03),(.09,.04,.01)),((.06,.12,.32),(.02,.04,.14)),((.3,.05,.2),(.1,.02,.08)),((.03,.18,.3),(.01,.06,.12)),((.2,.2,.05),(.07,.07,.02))]
def MB(c,t,n,acc=GOLD):
    a,b=MPAL[n%len(MPAL)];grad(c,a,b)
    c.save();col(c,(1,1,1),.05);c.set_line_width(2)
    off=(t*40)%90
    for x in range(-90,W+90,90):c.move_to(x+off,0);c.line_to(x+off,H);c.stroke()
    for y in range(-90,H+90,90):c.move_to(0,y+off);c.line_to(W,y+off);c.stroke()
    c.restore()
    glow(c,540+120*math.sin(t*.6+n),850,700,acc,.18)
    rd=random.Random(n)
    for i in range(14):
        x=rd.random()*W;y=(rd.random()*H-t*(30+rd.random()*40))%H;circ(c,x,y,2+rd.random()*4);fill(c,acc,.35)
def ktext(c,s,x,y,size,k,t,t0,dy=40,maxw=1000,rot=0):
    """kinetic text: slides up + fades in from t0"""
    if t<t0:return
    p=eo((t-t0)*4);c.save();c.push_group();text(c,s,x,y+dy*(1-p),size,k,ow=10,o=(0,0,0),maxw=maxw,rot=rot,shadow=0);c.pop_group_to_source();c.paint_with_alpha(p);c.restore()
def counter(c,x,y,size,v0,v1,t,t0,dur,k,pre="₹",sign=""):
    p=0 if t<t0 else eo((t-t0)/dur);v=int(round(v0+(v1-v0)*p))
    s=f"{sign}{pre}{v:,}" if v<1000 else f"{sign}{pre}"+f"{v:,}".replace(",","X",1)
    # Indian grouping for < 1 lakh: 20,000 style
    s=f"{sign}{pre}{v//1000},{v%1000:03d}" if v>=1000 else f"{sign}{pre}{v}"
    text(c,s,x,y,size,k,ow=10,o=(0,0,0),shadow=0)
def card(c,x,y,w_,h,k=(1,1,1),a=.1,line=None):
    rr(c,x-w_/2,y-h/2,w_,h,32);col(c,k,a);c.fill_preserve();col(c,line or (1,1,1),.35 if line is None else 1);c.set_line_width(4);c.stroke()
def ring(c,x,y,r,p,k,w_=26):
    col(c,(1,1,1),.12);c.set_line_width(w_);c.arc(x,y,r,0,2*math.pi);c.stroke()
    col(c,k);c.set_line_width(w_);c.set_line_cap(1);c.arc(x,y,r,-math.pi/2,-math.pi/2+2*math.pi*max(.001,p));c.stroke()
def upi(c,x,y,s,t,title,amt,k,sub):
    """phone with a payment screen"""
    if s<.02:return
    phone(c,x,y,s)
    def scr(c):
        grad(c,(.97,.97,1),(.9,.92,.98),0,-380,0,380)
        c.rectangle(-182,-382,364,110);fill(c,(.2,.25,.45));text(c,"UPI",0,-320,40,WHT,shadow=0)
        if k==CORAL:circ(c,0,-150,70);fill(c,k);text(c,"!",0,-150,80,WHT,shadow=0)
        else:tick(c,0,-150,1.45,k)
        text(c,title,0,-30,40,INK,shadow=0,maxw=330);text(c,amt,0,50,72,k,shadow=0,maxw=340);text(c,sub,0,130,28,(.4,.4,.5),shadow=0,maxw=330)
    screen(c,x,y,s,0,scr)
def lock(c,x,y,s,k=GOLD):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);col(c,k);c.set_line_width(30);c.arc(0,-60,80,math.pi,0);c.stroke()
    rr(c,-130,-60,260,200,30);fs(c,k,(0,0,0),6);circ(c,0,20,24);fill(c,(0,0,0),.6);c.rectangle(-8,20,16,60);fill(c,(0,0,0),.6);c.restore()
def check(c,y,s,n,txt,k,sub=""):
    if s<.02:return
    c.save();c.translate(540,y);c.scale(min(s,1.05),min(s,1.05))
    rr(c,-440,-80,880,160,36);col(c,(1,1,1),.1);c.fill_preserve();col(c,k);c.set_line_width(6);c.stroke()
    circ(c,-360,0,50);fill(c,k);text(c,str(n),-360,0,58,(0,0,0),shadow=0)
    text(c,txt,40,-14 if sub else 0,60,WHT,shadow=0,maxw=640)
    if sub:text(c,sub,40,44,32,k,shadow=0,maxw=640)
    c.restore()
# ---------- shots ----------
def s_hook(c,u,t):      # 1 January se, online fraud ka paisa bank wapas dega! Par sirf 5 din ka time hai.
    ph=0 if t<T(1)-.05 else (1 if t<T(3)-.05 else 2)
    MB(c,t,[0,6,1][ph],[GOLD,MINT,CORAL][ph])
    if ph<2:
        text(c,"1 JAN 2027 SE",540,300,100,GOLD,ow=10,o=(0,0,0),shadow=0)
        text(c,"FRAUD KA PAISA",540,440,110,WHT,ow=12,o=(0,0,0),shadow=0,maxw=1000)
        text(c,"WAPAS?!",540,580,150,MINT,ow=14,o=(0,0,0),shadow=0,rot=-.03+.02*math.sin(t*6))
        upi(c,540,1010,.8+.02*math.sin(t*3),t,"REFUND","+₹17,000",MINT,"Bank se wapas")
        if ph==1:stamp(c,800,1250,popin(t,T(2)),"RBI RULE",CORAL,-.12,56)
    else:
        text(c,"PAR SIRF",540,330,110,WHT,ow=12,o=(0,0,0),shadow=0)
        p=min(1,(t-T(3))/2.2);ring(c,540,830,250,1-p,CORAL,34)
        text(c,"5",540,800,260,CORAL,ow=14,o=(0,0,0),shadow=0);text(c,"DIN",540,980,80,WHT,shadow=0)
def s_example(c,u,t):   # Maan lo, UPI fraud mein 20,000 rupaye kat gaye.
    ph=0 if t<T(5)-.05 else 1
    MB(c,t,[3,1][ph],[SKY,CORAL][ph])
    ktext(c,"MAAN LO...",540,300,96,GOLD,t,T(4)-.1)
    upi(c,540,900,popin(t,T(4)-.05)*.95,t,"DEBITED" if ph else "UPI PAYMENT","-₹20,000" if ph else "₹20,000",CORAL if ph else SKY,"Fraud transaction" if ph else "Anjaan number")
    if ph==1:
        stamp(c,700,1230,popin(t,T(5)+.15),"FRAUD!",CORAL,-.1,80)
def s_rule(c,u,t):      # RBI ka naya rule: nuksaan ka 85% wapas, yaani 17,000.
    ph=0 if t<T(7)-.05 else (1 if t<T(8)-.05 else 2)
    MB(c,t,[2,4,4][ph],[SKY,MINT,MINT][ph])
    q=popin(t,T(6)-.1)
    if q>.02:
        c.save();c.translate(540,330);c.scale(q,q);rr(c,-330,-70,660,140,70);fs(c,GOLD,(0,0,0),6);text(c,"RBI KA NAYA RULE",0,0,60,(0,0,0),shadow=0);c.restore()
    if ph==0:
        ktext(c,"1 Jan 2027 se",540,520,60,WHT,t,T(6)+.3)
        bank(c,540,1200,popin(t,T(6)-.1)*1.1,"RBI")
    else:
        x0,w_,yb=140,800,860
        rr(c,x0,yb-90,w_,180,30);col(c,CORAL,.85);c.fill()
        text(c,"NUKSAAN ₹20,000",540,yb-150,58,WHT,ow=8,o=(0,0,0),shadow=0)
        p=eo((t-T(7))*1.4)
        rr(c,x0,yb-90,max(1,w_*.85*p),180,30);col(c,MINT);c.fill()
        text(c,f"{int(85*p)}%",x0+w_*.85*p/2+20,yb,90,(0,0,0),shadow=0)
        text(c,"15%",x0+w_*.925,yb,44,WHT,shadow=0)
        if ph==2:
            text(c,"WAPAS:",540,1090,64,WHT,shadow=0)
            counter(c,540,1230,160,0,17000,t,T(8),1.0,MINT)
def s_cap(c,u,t):       # Zyaada se zyaada, 25,000 tak.
    ph=0 if t<T(10)-.05 else 1
    MB(c,t,[5,9][ph],GOLD)
    ktext(c,"ZYAADA SE ZYAADA",540,320,90,WHT,t,T(9)-.1)
    q=popin(t,T(9)+.4)
    if q>.02:
        c.save();c.translate(540,760);c.scale(q,q)
        rr(c,-420,-150,840,300,40);fs(c,GOLD,(0,0,0),8);text(c,"MAX ₹25,000",0,-10,120,(0,0,0),shadow=0,maxw=780);c.restore()
    if ph==1:
        ktext(c,"Nuksaan ₹50,000 tak ho tabhi",540,1060,52,WHT,t,T(10)+.3)
        ktext(c,"(85% ya ₹25,000 — jo kam ho)",540,1150,44,GOLD,t,T(10)+.6)
def s_shart(c,u,t):     # Shart: 5 din ke andar, bank ko bhi batana hai, aur 1930 par bhi.
    ph=0 if t<T(12)-.05 else (1 if t<T(13)-.05 else 2)
    MB(c,t,[7,8,0][ph],[CORAL,SKY,GOLD][ph])
    text(c,"SHART",540,300,120,CORAL,ow=12,o=(0,0,0),shadow=0)
    check(c,560,popin(t,T(11)+.2),1,"5 DIN ke andar",CORAL,"fraud ke din se")
    check(c,760,popin(t,T(12)-.05),2,"BANK ko batao",SKY,"apne bank ko")
    check(c,960,popin(t,T(13)-.05),3,"1930 / cybercrime.gov.in",GOLD,"cyber helpline par bhi")
    q=popin(t,T(13)+1.0)
    if q>.02:box(c,540,1170,q,"Phir bank 5 din mein paisa deta hai",None,MINT,880,40,(0,0,0))
def s_once(c,u,t):      # Aur ye madad zindagi mein sirf ek baar milegi.
    ph=0 if t<T(15)-.05 else 1
    MB(c,t,[3,6][ph],GOLD)
    if ph==0:
        lock(c,540,760,popin(t,T(14)-.05)*1.3)
        ktext(c,"YE MADAD...",540,330,100,WHT,t,T(14)-.1)
    else:
        text(c,"ZINDAGI MEIN",540,300,90,WHT,ow=10,o=(0,0,0),shadow=0)
        q=popin(t,T(15)-.05)
        if q>.02:
            c.save();c.translate(540,520);c.scale(q,q);text(c,"SIRF 1 BAAR",0,0,140,GOLD,ow=12,o=(0,0,0),shadow=0);c.restore()
        rows=[("Nuksaan","₹20,000",T(15)+.3),("Wapas (85%, max ₹25,000)","₹17,000",T(15)+.7),("Report","5 din",T(15)+1.1)]
        for i,(a,b,t0) in enumerate(rows):
            q=popin(t,t0)
            if q>.02:box(c,540,760+i*130,q,a,b,(1,.92,.5) if i==1 else WHT,900,42)
        q=popin(t,T(15)+1.5)
        if q>.02:
            box(c,540,1150,q,"Maan lo: ₹20,000 ka UPI fraud | 1 Jan 2027 se",None,WHT,900,30,(.4,.4,.5))
            box(c,540,1270,q,"Source: RBI Directions, 24 Jun 2026",None,WHT,900,30,(.4,.4,.5))
def s_share(c,u,t):
    ph=0 if t<T(17)-.05 else 1
    MB(c,t,[2,7][ph],MINT)
    phone(c,330,880,.62,-.08)
    def scr(c):
        c.rectangle(-182,-382,364,764);fill(c,(.95,.97,1));text(c,"Share",0,-300,40,INK,shadow=0)
        for i in range(3):circ(c,-110+i*110,-160,42);fill(c,[(.3,.8,.45),(1,.5,.6),(.3,.6,1)][i])
        text(c,"FRAUD KA PAISA",0,40,36,RED,shadow=0);text(c,"WAPAS?",0,95,40,RED,shadow=0)
    screen(c,330,880,.62,-.08,scr)
    q=eo(u*1.4);x,y=lerp(380,700,q),lerp(860,640,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.6,1.6);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,INK,7);c.restore()
    text(c,"ROZ UPI WALA DOST?",540,330,90,GOLD,ow=10,o=(0,0,0),shadow=0) if ph else text(c,"SHARE KARO",540,330,100,WHT,ow=10,o=(0,0,0),shadow=0)
SH=[(0,s_hook),(T(4)-.1,s_example),(T(6)-.1,s_rule),(T(9)-.1,s_cap),(T(11)-.1,s_shart),(T(14)-.1,s_once),(T(16)-.1,s_share)]
SPK={"G":(1,.8,.2)}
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
