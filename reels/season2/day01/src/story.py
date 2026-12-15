# Sample 01 (15 Dec 2026): new format from the 15 Dec research — Gullu (gullak mascot) narrator + Priya (flat 2D),
# AI-drawn character poses (assets/*.png, transparent) animated in cairo: pop-in, breathing, talk bounce from the voice level,
# real-looking phone screens (call, QR scanner, PIN "Paying", debit SMS), new background every 2-4 s, captions by speaker.
import sys,os,json,math,random,wave
import numpy as np,cairo
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","day04","src"))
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
def badge(c):
    rr(c,70,232,330,58,29);fs(c,INK,YEL,4);text(c,"MONEY TRAP #1",235,261,30,YEL,shadow=0)
    rr(c,414,232,200,58,29);fs(c,WHT,INK,4);text(c,"DAY 1/75",514,261,30,RED,shadow=0)
def room(c,t,k1=(1,.93,.8),k2=(1,.84,.66)):
    grad(c,k1,k2)
    # window + plant + floor
    rr(c,640,330,330,360,20);fs(c,(.75,.9,1),(.55,.4,.3),12);c.rectangle(800,330,10,360);fill(c,(.55,.4,.3));c.rectangle(640,505,330,10);fill(c,(.55,.4,.3))
    c.rectangle(0,1330,W,H-1330);fill(c,(.82,.62,.45));c.rectangle(0,1330,W,10);fill(c,(0,0,0),.12)
    for i in range(6):c.rectangle(0,1330+i*95,W,3);fill(c,(0,0,0),.05)
# ---------- props ----------
def sofa(c,x,y,s,col1=(.3,.55,.85)):
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-260,-230,520,170,40);fs(c,col1,INK,8)
    rr(c,-300,-110,600,130,40);fs(c,tuple(v*.85 for v in col1),INK,8)
    for d in(-1,1):rr(c,d*300-50,-170,100,200,40);fs(c,col1,INK,8)
    for d in(-1,1):c.rectangle(d*230-12,20,24,50);fill(c,INK)
    c.restore()
def tag(c,x,y,s,txt,k=YEL,rot=-.08,fg=INK):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.move_to(-150,-60);c.line_to(150,-60);c.line_to(200,0);c.line_to(150,60);c.line_to(-150,60);c.close_path();fs(c,k,INK,7)
    circ(c,160,0,11);fs(c,WHT,INK,4);text(c,txt,-5,0,52,fg,shadow=0,maxw=280);c.restore()
def stamp(c,x,y,s,txt,k=RED,rot=-.15,size=64):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);font(c,size);e=c.text_extents(txt);w_=e.x_advance+70
    rr(c,-w_/2,-size*.95,w_,size*1.9,18);col(c,WHT,.85);c.fill_preserve();col(c,k);c.set_line_width(10);c.stroke();text(c,txt,0,0,size,k,shadow=0);c.restore()
def phone(c,x,y,s,rot=0):
    """returns nothing; caller draws screen with clip via phone_screen()"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-200,-400,400,800,56);fs(c,(.1,.1,.14),(.05,.05,.08),6)
    rr(c,-182,-382,364,764,42);fill(c,(.97,.97,1))
    rr(c,-50,-372,100,20,10);fill(c,(.1,.1,.14))
    c.restore()
def screen(c,x,y,s,rot,draw):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-182,-382,364,764,42);c.clip();draw(c);c.restore()
def qr(c,x,y,sz,seed=7,a=1):
    rd=random.Random(seed);n=21;cs=sz/n
    rr(c,x-sz/2-16,y-sz/2-16,sz+32,sz+32,14);col(c,WHT,a);c.fill()
    for i in range(n):
        for j in range(n):
            fin=any(i0<=i<i0+7 and j0<=j<j0+7 for i0,j0 in((0,0),(0,14),(14,0)))
            if fin:
                ii,jj=i%7 if i<7 else (i-14)%7,j%7 if j<7 else (j-14)%7
                on=ii in(0,6) or jj in(0,6) or (2<=ii<=4 and 2<=jj<=4)
            else:on=rd.random()<.5
            if on:c.rectangle(x-sz/2+j*cs,y-sz/2+i*cs,cs+.5,cs+.5);col(c,INK,a);c.fill()
def tijori(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-150,-170,300,340,24);fs(c,(.45,.5,.6),INK,9);rr(c,-120,-140,240,280,16);fs(c,(.55,.6,.7),INK,5)
    circ(c,0,0,55);fs(c,(.85,.85,.9),INK,7);
    for i in range(6):a=i*math.pi/3;c.move_to(0,0);c.line_to(50*math.cos(a),50*math.sin(a));col(c,INK);c.set_line_width(6);c.stroke()
    circ(c,0,0,14);fill(c,INK);c.restore()
def gift(c,x,y,s,t=0):
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.05*math.sin(t*4))
    rr(c,-120,-90,240,180,16);fs(c,(.95,.35,.5),INK,8);rr(c,-140,-140,280,60,14);fs(c,(1,.45,.6),INK,8)
    c.rectangle(-18,-140,36,230);fill(c,YEL)
    for d in(-1,1):ell(c,d*40,-160,45,26);fs(c,YEL,INK,6)
    c.restore()
def keyicon(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);col(c,(1,.78,.2))
    circ(c,-70,0,45);c.set_line_width(26);c.stroke();c.rectangle(-30,-13,170,26);c.fill();c.rectangle(100,13,22,40);c.fill();c.rectangle(60,13,22,30);c.fill()
    c.restore()
def cross(c,x,y,s):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);col(c,RED);c.set_line_width(26);c.set_line_cap(1)
    c.move_to(-70,-70);c.line_to(70,70);c.move_to(70,-70);c.line_to(-70,70);c.stroke();c.restore()
def arrow(c,x0,y0,x1,y1,k=RED,w_=22,a=1):
    col(c,k,a);c.set_line_width(w_);c.set_line_cap(1);c.move_to(x0,y0);c.line_to(x1,y1);c.stroke()
    ang=math.atan2(y1-y0,x1-x0);L=48
    c.move_to(x1+math.cos(ang)*14,y1+math.sin(ang)*14);c.line_to(x1-L*math.cos(ang-.5),y1-L*math.sin(ang-.5));c.line_to(x1-L*math.cos(ang+.5),y1-L*math.sin(ang+.5));c.close_path();c.fill()
def note(c,x,y,s,rot=0,lab="₹500"):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-110,-55,220,110,12);fs(c,(.62,.86,.62),INK,6);circ(c,0,0,28);fill(c,(.82,.96,.8));c.restore()
# ---------- shots ----------
def s_hook(c,u,t):
    bg(c,(1,.45,.3),(.82,.12,.3),t,1);rays(c,540,1050,(1,1,1),.06,t)
    text(c,"₹5,000 KA SOFA BECHA...",540,350,78,WHT,maxw=960)
    text(c,"ULTA ₹5,000 GAYE?!",540,490,104,YEL,ow=12,o=INK,maxw=980,rot=-.025)
    sofa(c,330,1060,.62+.01*math.sin(t*3))
    tag(c,330,800,.9 if t<.05 else .9*(.9+.1*bk(u*3)),"SOLD ₹5,000",(.3,.85,.5),-.12)
    # phone with debit
    q=eo((t-T(2)+.1)*3) if t>T(2)-.1 else 0
    phone(c,820,960,.52+.0,.1)
    def scr(c):
        c.rectangle(-182,-382,364,764);fill(c,(.97,.97,1))
        text(c,"UPI",0,-300,40,INK,shadow=0)
        rr(c,-150,-200,300,170,24);fill(c,(1,.9,.9));text(c,"DEBITED",0,-150,44,RED,shadow=0);text(c,"-₹5,000",0,-80,64,RED,shadow=0)
        if q>0:rr(c,-150,20,300,90,20);fill(c,RED,q);text(c,"Balance kam!",0,65,34,WHT,shadow=0)
    screen(c,820,960,.52,.1,scr)
    actor(c,"p3",560,1390,620,t,0,who="P",pop=False)
    actor(c,"g2",930,1400,380,t,0,who="G",pop=False)
    badge(c)
def s_call(c,u,t):
    bg(c,(.25,.18,.45),(.1,.06,.22),t,2)
    actor(c,"s1",330,1400,860,t,T(3)-.05,who="S")
    # call card
    rr(c,560,330,450,150,30);fs(c,(.15,.15,.2),(.4,.9,.5),5);text(c,"📞",600,405,40,WHT,shadow=0) if False else None
    circ(c,620,405,34);fill(c,(.3,.85,.45));text(c,"BUYER",790,385,40,WHT,shadow=0);text(c,"Unknown number",790,440,28,(.7,.7,.8),shadow=0)
    if t>T(3)+.3:
        q=bk((t-T(3)-.3)*3);c.save();c.translate(800,760);c.scale(q,q);qr(c,0,0,330,7);c.restore()
        if q>.6:text(c,"SCAN KARO",800,980,58,YEL,ow=8,o=INK)
    if t>T(4)-.05:
        q=bk((t-T(4)+.05)*3);c.save();c.translate(800,1110);c.scale(q,q);rr(c,-190,-60,380,120,24);fs(c,WHT,INK,6)
        for i in range(4):circ(c,-105+i*70,0,18);fill(c,INK)
        c.restore();text(c,"PIN",800,1215,40,WHT) if q>.6 else None
    if t>T(5)-.05:
        q=eo((t-T(5)+.05)*3);pill(c,800,1300,"₹5,000 AAYENGE!",int(44*q)+1,(.3,.8,.45))
    badge(c)
def s_waah(c,u,t):
    bg(c,(1,.85,.3),(1,.6,.2),t,3);rays(c,540,800,(1,1,1),.09,t)
    actor(c,"p1",540,1400,960,t,T(6)-.05,who="P")
    text(c,"ARRE WAAH!",540,390,110,WHT,ow=12,o=INK,rot=.04*math.sin(t*10))
    for i in range(6):
        a=t*1.5+i;circ(c,540+380*math.cos(a),800+300*math.sin(a*1.3),10);fill(c,WHT,.8)
    badge(c)
def s_scan(c,u,t):
    bg(c,(.3,.7,1),(.15,.35,.85),t,4)
    actor(c,"p2",270,1400,820,t,T(7)-.05,who="P")
    ph=0 if t<T(8)-.05 else (1 if t<T(9)-.05 else 2)
    phone(c,740,860,.98,.03)
    def scr(c):
        if ph==0:
            c.rectangle(-182,-382,364,764);fill(c,(.1,.1,.12));qr(c,0,-20,230,7)
            col(c,(.3,1,.5));c.set_line_width(8)
            for sx in(-1,1):
                for sy in(-1,1):c.move_to(sx*150,sy*150-20);c.line_to(sx*150,sy*100-20);c.move_to(sx*150,sy*150-20);c.line_to(sx*100,sy*150-20)
            c.stroke();yy=-170+((t*1.6)%1)*300;c.rectangle(-140,yy-20,280,6);fill(c,(.3,1,.5),.8)
            text(c,"Scan QR code",0,300,30,WHT,shadow=0)
        else:
            c.rectangle(-182,-382,364,764);fill(c,(.97,.97,1))
            rr(c,-182,-382,364,150,0);fill(c,(.35,.25,.75));text(c,"Paying",0,-320,30,WHT,shadow=0);text(c,"BUYER  ₹5,000",0,-270,34,WHT,shadow=0)
            text(c,"ENTER UPI PIN",0,-150,32,INK,shadow=0)
            n=min(4,int((t-T(8))*8)+1) if ph>=1 else 0
            for i in range(4):
                circ(c,-105+i*70,-80,20)
                if i<n:fill(c,INK)
                else:col(c,INK);c.set_line_width(4);c.stroke()
            for r in range(3):
                for k in range(3):text(c,str(r*3+k+1),-100+k*100,40+r*90,40,INK,shadow=0)
            if ph==2:
                q=eo((t-T(9)+.05)*3);c.save();c.translate(0,-380+q*260);rr(c,-170,-80,340,150,24);fs(c,WHT,RED,6)
                text(c,"₹5,000 DEBITED",0,-25,32,RED,shadow=0);text(c,"A/c XX4821",0,25,24,(.4,.4,.5),shadow=0);c.restore()
    screen(c,740,860,.98,.03,scr)
    if ph>=1:pill(c,740,1330,"PIN screen pe likha: PAYING",34,INK)
    badge(c)
def s_debit(c,u,t):
    bg(c,(1,.35,.4),(.7,.05,.2),t,5);rays(c,540,850,(1,1,1),.07,t)
    actor(c,"p3",540,1400,880,t,T(10)-.05,who="P")
    q=bk(u*3);stamp(c,560,420,q*1.0,"-₹5,000",RED,-.08,84)
    badge(c)
def s_chaal(c,u,t):
    bg(c,(.2,.75,.6),(.05,.45,.4),t,6)
    actor(c,"g4",230,1400,560,t,T(12)-.05,who="G")
    text(c,"YAHI CHAAL HAI!",540,360,96,YEL,ow=10,o=INK,maxw=980)
    if t>T(13)-.1:
        q=bk((t-T(13)+.1)*3);c.save();c.translate(720,720);c.scale(q,q);qr(c,0,0,260,7);c.restore()
        if q>.5:
            g=eo((t-T(13)-.2)*1.5)
            arrow(c,720,880,720,880+260*g,RED)
            if g>.2:
                for i in range(3):
                    k=((t*1.2+i*.33)%1);note(c,720+40*math.sin(i*2),900+200*k,.45,k)
    if t>T(14)-.05:
        q=eo((t-T(14)+.05)*3)
        rr(c,450,1180,560,110,30);fill(c,RED,q);text(c,"QR = PAISE BHEJNA",730,1235,48,WHT,shadow=0,maxw=520)
    badge(c)
def s_key(c,u,t):
    bg(c,(.45,.35,.95),(.2,.12,.6),t,7);rays(c,700,800,(1,1,1),.06,t)
    actor(c,"g5",280,1400,600,t,T(15)-.05,who="G")
    q=bk(u*3);tijori(c,760,760,q*1.05)
    if t>T(16)-.1:
        g=eo((t-T(16)+.1)*2);keyicon(c,lerp(420,700,g),lerp(560,760,g),.8,lerp(-.6,0,g))
        if g>.8:pill(c,760,1060,"PIN = TIJORI KI CHAABI",44,INK)
    text(c,"AUR PIN?",540,360,100,WHT,ow=10,o=INK)
    badge(c)
def s_joke(c,u,t):
    bg(c,(1,.75,.3),(1,.45,.35),t,8)
    actor(c,"g3",230,1400,540,t,T(17)-.4,who="G")
    text(c,"PAISE LENE KE LIYE PIN?",540,360,72,WHT,ow=8,o=INK,maxw=980)
    gift(c,760,880,bk(u*3)*1.1,t)
    if t>T(18)-.05:
        q=bk((t-T(18)+.05)*3);text(c,"GIFT LO...",540,500,60,INK,shadow=0) if q>.5 else None
    if t>T(19)-.1:
        g=eo((t-T(19)+.1)*2.5)
        actor(c,"s1",lerp(1250,840,g),1400,460,t,T(19)-.1,pop=False,flip=-1)
        keyicon(c,lerp(420,640,g),1120,.9,.2*math.sin(t*6))
        text(c,"...GHAR KI CHAABI DO?!",540,620,62,RED,ow=8,o=WHT,maxw=960)
    badge(c)
def s_seekh(c,u,t):
    ph=0 if t<T(22)-.05 else 1
    bg(c,*[((.15,.75,.75),(.05,.45,.5)),((.2,.8,.5),(.05,.5,.35))][ph],t,9+ph)
    rr(c,90,330,900,120,40);fs(c,YEL,INK,8);text(c,"AAJ KI SEEKH",540,390,68,INK,shadow=0)
    rr(c,70,490,940,170,30);fill(c,WHT,.95);text(c,"Paise LENE ke liye",540,545,56,INK,shadow=0);text(c,"na QR scan, na PIN",540,615,56,RED,shadow=0)
    if t>T(22)-.1:
        q=bk((t-T(22)+.1)*3);c.save();c.translate(330,860);c.scale(q*.9,q*.9);qr(c,0,0,220,9);c.restore();cross(c,330,860,q)
    if t>T(23)-.1:
        q=bk((t-T(23)+.1)*3);c.save();c.translate(750,860);c.scale(q,q);rr(c,-170,-60,340,120,24);fs(c,WHT,INK,6)
        for i in range(4):circ(c,-105+i*70,0,18);fill(c,INK)
        c.restore();cross(c,750,860,q)
    actor(c,"g1",540,1400,420,t,T(20)-.05,who="G")
    badge(c)
def s_share(c,u,t):
    bg(c,(.6,.35,1),(.35,.1,.75),t,11)
    rr(c,70,330,940,190,26);fill(c,(0,0,0),.35)
    text(c,"ASLI CASE (Hyderabad, Nov 2026):",540,385,32,YEL,shadow=0,maxw=880)
    text(c,"sofa bechne wali ke ₹12.2 lakh gaye",540,450,40,WHT,shadow=0,maxw=880)
    phone(c,330,920,.62,-.08)
    def scr(c):
        c.rectangle(-182,-382,364,764);fill(c,(.95,.97,1));text(c,"Share",0,-300,40,INK,shadow=0)
        for i in range(3):circ(c,-110+i*110,-160,42);fill(c,[(.3,.8,.45),(1,.5,.6),(.3,.6,1)][i])
    screen(c,330,920,.62,-.08,scr)
    q=eo(u*1.4);x,y=lerp(380,620,q),lerp(900,700,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.4,1.4);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,INK,7);c.restore()
    actor(c,"g3",800,1400,480,t,T(24)-.05,who="G")
    if t>D["dur"]-1.3:
        q=eo((t-D["dur"]+1.3)*3);rr(c,70,1230,520,90,45);fill(c,INK,q);text(c,"MONEY SIMPLY TOLD",330,1275,40,YEL,shadow=0)
    badge(c)
SH=[(0,s_hook),(T(3),s_call),(T(6),s_waah),(T(7),s_scan),(T(10),s_debit),(T(12),s_chaal),(T(15),s_key),(T(17)-.4,s_joke),(T(20),s_seekh),(T(24),s_share)]
SPK={"G":(1,.78,.2),"P":(1,.6,.85),"S":(.55,.9,1)}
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
