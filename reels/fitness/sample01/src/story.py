# Fitness sample 01 (20 Dec 2026): khane ke baad 2-5 min walk -> sugar spike kam. 3D-look AI poses (assets/) animated in cairo.
import sys,os,json,math,random,wave
import numpy as np,cairo
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..","day04","src"))
from look import *
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
FPS=30
D=json.load(open(os.path.join(HERE,"work/t.json")));CH=D["chunks"];LN=D["lines"];N=round(D["dur"]*FPS)
T=lambda k:CH[k]["w"][0][1]
cl=lambda v:max(0.,min(1.,v))
eo=lambda t:1-(1-cl(t))**3
lerp=lambda a,b,t:a+(b-a)*t
def bk(t):
    t=cl(t)
    if t<=0:return .01
    t-=1;return t*t*(2.7*t+1.7)+1
def popin(t,t0,sp=3.2):return 0 if t<t0 else bk((t-t0)*sp)
w=wave.open(os.path.join(HERE,"work/vo.wav"));x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
hop=48000//FPS;ENV=np.array([np.sqrt((x[i*hop:(i+1)*hop]**2).mean()+1e-9) if len(x[i*hop:(i+1)*hop]) else 0. for i in range(len(x)//hop+2)]);ENV=np.clip(ENV/(ENV.max()*.6),0,1)
def env(t):i=int(t*FPS);return float(ENV[min(max(i,0),len(ENV)-1)])
def speaking(t,who):return any(sp==who and a<=t<=b for sp,a,b in LN)
_SP={}
def sprite(name,h=None,wd=None):
    k=(name,h,wd)
    if k not in _SP:
        im=Image.open(os.path.join(HERE,"assets",name+".png")).convert("RGBA")
        if h:r=h/im.size[1]
        else:r=wd/im.size[0]
        im=im.resize((max(1,int(im.size[0]*r)),max(1,int(im.size[1]*r))),Image.LANCZOS)
        a=np.array(im).astype(np.float32);al=a[...,3:4]/255;a[...,:3]*=al;b=a[...,[2,1,0,3]].astype(np.uint8)
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,im.size[0],im.size[1]);st=s.get_stride();buf=s.get_data()
        arr=np.ndarray((im.size[1],st//4,4),np.uint8,buf);arr[:,:im.size[0]]=b;s.mark_dirty();_SP[k]=s
    return _SP[k]
def actor(c,name,x,y,h,t,t0,who=None,flip=1,rot=0,pop=True,sway=1):
    u=t-t0
    if u<0:return
    s=sprite(name,h);w_=s.get_width();hh=s.get_height()
    sc=bk(u*3.2) if pop else 1
    if sc<=0.011:return
    br=1+.015*math.sin(t*3.1+x)
    tb=.05*env(t) if (who and speaking(t,who)) else 0
    c.save();c.translate(x,y);c.rotate(rot+sway*.02*math.sin(t*2.3+x*.01));c.scale(sc*flip*(1-tb*.4),sc*br*(1+tb))
    c.set_source_surface(s,-w_/2,-hh);c.paint();c.restore()
    ell(c,x,y+6,w_*.3*sc,16*sc);fill(c,(0,0,0),.12)
def photo(c,name,t,z0=1.0,z1=1.08,dur=4,cx=540,cy=960):
    s=sprite(name,wd=1080);sc=max(1920/s.get_height(),1)*lerp(z0,z1,cl(t/dur))
    c.save();c.translate(cx,cy);c.scale(sc,sc);c.set_source_surface(s,-s.get_width()/2,-s.get_height()/2);c.paint();c.restore()
def bg(c,a,b,t,seed=1):
    grad(c,a,b);rd=random.Random(seed)
    for i in range(9):
        X=rd.random()*W;Y=250+rd.random()*1250;R=40+rd.random()*150
        circ(c,X+25*math.sin(t*.7+i),Y+25*math.cos(t*.5+i),R);fill(c,(1,1,1),.07)
    glow(c,540,800,650,(1,1,1),.16)
def rays(c,x,y,k,a,t,n=16):
    c.save();c.translate(x,y);c.rotate(t*.22)
    for i in range(n):
        c.move_to(0,0);c.arc(0,0,1500,i*2*math.pi/n,i*2*math.pi/n+math.pi/n);c.close_path();col(c,k,a);c.fill()
    c.restore()
PAL=[((.25,.8,.75),(.05,.45,.55)),((1,.55,.3),(.85,.2,.35)),((.35,.6,1),(.18,.25,.75)),((.55,.4,1),(.3,.15,.7)),((1,.8,.3),(1,.5,.25)),
((1,.5,.7),(.75,.2,.5)),((.3,.8,.5),(.08,.5,.35)),((.4,.75,1),(.1,.4,.8)),((1,.65,.35),(.85,.35,.2)),((.7,.45,1),(.45,.15,.8)),((.2,.7,.9),(.05,.35,.6)),((1,.6,.45),(.8,.25,.3))]
def B(c,t,n,r=False):
    bg(c,*PAL[n%len(PAL)],t,n+3)
    if r:rays(c,540,900,(1,1,1),.06,t)
def head(c,txt,t,y=310,size=88,k=WHT,t0=None):
    q=1 if t0 is None else min(1.05,popin(t,t0))
    if q<.02:return
    c.save();c.translate(540,y);c.scale(q,q);text(c,txt,0,0,size,k,ow=12,o=INK,maxw=1000);c.restore()
# ---------- props ----------
def cube(c,x,y,s,rot=0,a=1):
    if s<.5:return
    c.save();c.translate(x,y);c.rotate(rot);rr(c,-s/2,-s/2,s,s,s*.18);col(c,(1,1,1),a);c.fill_preserve();col(c,(.7,.72,.8),a);c.set_line_width(max(2,s*.07));c.stroke()
    rr(c,-s/2+s*.12,-s/2+s*.12,s*.3,s*.3,s*.08);col(c,(.88,.9,.97),a);c.fill();c.restore()
def meter(c,x,y,s,lvl,lab,k):
    """vertical sugar meter, bottom-centre (x,y), lvl 0..1"""
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-55,-360,110,360,55);fs(c,WHT,INK,7)
    h=max(0,(360-20)*cl(lvl));rr(c,-42,-10-h,84,h,42) if h>10 else None
    if h>10:col(c,k);c.fill()
    pill(c,0,50,lab,34,INK);c.restore()
def vessel(c,t,y=900,h=300,k=(.75,.12,.2)):
    c.rectangle(0,y-h/2,W,h);col(c,k);c.fill()
    c.rectangle(0,y-h/2,W,22);fill(c,(1,.5,.55),.5);c.rectangle(0,y+h/2-22,W,22);fill(c,(.4,.02,.08),.5)
    rd=random.Random(5)
    for i in range(10):
        X=(rd.random()*W+t*160)%(W+200)-100;Y=y-h/2+40+rd.random()*(h-80)
        ell(c,X,Y,46,26);fill(c,(.92,.25,.3));ell(c,X,Y,24,12);fill(c,(.7,.1,.16))
def flame(c,x,y,s,t):
    if s<.05:return
    c.save();c.translate(x,y);c.scale(s,s*(1+.08*math.sin(t*18)))
    for k,sc in(((1,.45,.1),1),((1,.8,.2),.65),((1,1,.8),.35)):
        c.save();c.scale(sc,sc);c.move_to(0,-120);c.curve_to(60,-60,70,0,0,40);c.curve_to(-70,0,-60,-60,0,-120);col(c,k);c.fill();c.restore()
    c.restore()
def muscle(c,x,y,s,t,glowv=0):
    if s<.02:return
    if glowv>0:glow(c,x,y,260*s,(1,.85,.3),.35*glowv)
    c.save();c.translate(x,y);c.scale(s,s)
    ell(c,0,0,190,120);fs(c,(.93,.45,.4),INK,8)
    for i in range(-2,3):
        c.move_to(i*55-30,-95+abs(i)*15);c.curve_to(i*55,-30,i*55,30,i*55+30,95-abs(i)*15);col(c,(.75,.25,.25));c.set_line_width(7);c.stroke()
    text(c,"MUSCLE",0,175,44,WHT,ow=8,o=INK);c.restore()
def stopwatch(c,x,y,s,t,lab="5:00"):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s)
    rr(c,-22,-170,44,40,10);fs(c,(.75,.75,.8),INK,6)
    circ(c,0,0,140);fs(c,WHT,INK,10);circ(c,0,0,118);col(c,(.9,.95,1));c.fill()
    a=t*4;c.move_to(0,0);c.line_to(95*math.sin(a),-95*math.cos(a));col(c,RED);c.set_line_width(10);c.set_line_cap(1);c.stroke()
    circ(c,0,0,12);fill(c,INK);text(c,lab,0,70,52,INK,shadow=0);c.restore()
def curve(c,pts,k,wd,prog):
    n=max(2,int(len(pts)*cl(prog)))
    c.move_to(*pts[0])
    for p in pts[1:n]:c.line_to(*p)
    col(c,k);c.set_line_width(wd);c.set_line_cap(1);c.set_line_join(1);c.stroke()
def graph(c,t,t0):
    rr(c,70,520,940,700,40);fs(c,WHT,INK,8)
    text(c,"KHAANE KE BAAD SUGAR",540,585,42,INK,shadow=0)
    X0,Y0,X1,Y1=150,1120,960,660
    c.move_to(X0,Y1-20);c.line_to(X0,Y0);c.line_to(X1,Y0);col(c,INK);c.set_line_width(6);c.stroke()
    text(c,"WAQT",X1-60,Y0+40,30,(.4,.4,.5),shadow=0)
    def pts(peak):
        out=[]
        for i in range(60):
            u=i/59;v=math.exp(-((u-.35)/.2)**2)
            out.append((X0+u*(X1-X0),Y0-40-peak*v))
        return out
    p=cl((t-t0)/1.6)
    curve(c,pts(330),RED,14,p);curve(c,pts(170),GRN,14,cl((t-t0-.6)/1.6))
    if p>.9:pill(c,700,720,"BAITHE RAHE",34,RED)
    if t-t0>2:pill(c,720,960,"HALKI WALK",34,GRN)
def share(c,t):
    rr(c,170,560,420,760,56);fs(c,(.1,.1,.14),(.05,.05,.08),6);rr(c,188,578,384,724,42);fill(c,(.97,.97,1))
    text(c,"Share",380,650,40,INK,shadow=0)
    for i in range(3):circ(c,270+i*110,780,42);fill(c,[(.3,.8,.45),(1,.5,.6),(.3,.6,1)][i])
    c.save();c.translate(380,1050);c.scale(.8,.8);s=sprite("p_sofa",wd=300);c.set_source_surface(s,-150,-s.get_height()/2);c.paint();c.restore()
def note(c,t):  # small disclaimer + source, above captions
    rr(c,90,1300,900,96,24);col(c,(0,0,0),.45);c.fill()
    text(c,"Sirf jaankari. Sehat ki dikkat ho to doctor se poochhein.",540,1330,28,WHT,shadow=0,maxw=860)
    text(c,"Source: Buffey et al., Sports Medicine 2022 (7 studies)",540,1370,26,(1,.9,.6),shadow=0,maxw=860)
# ---------- shots ----------
def s_hook(c,u,t):        # same khana, same plate...
    photo(c,"table",t,1.04,1.08,3.5,540,960)
    c.rectangle(0,0,W,480);col(c,(0,0,0),.35);c.fill()
    text(c,"SAME KHANA, SAME PLATE...",540,300,74,WHT,ow=12,o=INK,maxw=1000)
    q=popin(t,T(2)-.05)
    if q>.02:c.save();c.translate(540,420);c.scale(min(q,1.05),min(q,1.05));text(c,"RAHUL KI SUGAR KAM KYUN?",0,0,70,YEL,ow=12,o=INK,maxw=1000,rot=-.02+.015*math.sin(t*6));c.restore()
def s_meters(c,u,t):      # kam kyun badhi?
    photo(c,"table",t,1.08,1.11,3,540,960)
    c.rectangle(0,0,W,480);col(c,(0,0,0),.35);c.fill()
    text(c,"RAHUL KI SUGAR KAM KYUN?",540,330,70,YEL,ow=12,o=INK,maxw=1000)
    a=eo((t-T(3))*1.2);meter(c,95,1230,popin(t,T(3)-.1)*.62,.3*a,"RAHUL",GRN);meter(c,985,1230,popin(t,T(3))*.62,.85*a,"PRIYA",RED)
def s_sofa(c,u,t):        # Priya: khaakar seedha let gayi
    B(c,t,1,True);head(c,"KHAAKAR SEEDHA LET GAYI!",t,y=320,size=74)
    s=sprite("p_sofa",wd=900);q=popin(t,T(4)-.3)
    if q>.02:
        c.save();c.translate(540,950);c.scale(q,q);c.set_source_surface(s,-450,-s.get_height()/2);c.paint();c.restore()
    for i in range(3):
        k=popin(t,T(4)+.4+i*.3)
        if k>.02:text(c,"z",730+i*70,720-i*80,int((60+i*20)*min(1,k)),WHT,ow=8,o=INK)
def s_walk(c,u,t):        # Rahul: bas 5 minute tehla
    B(c,t,2,True);head(c,"BAS 5 MINUTE TEHLA",t,y=320,size=80)
    p=cl((t-T(6))/2.6);actor(c,"r_walk",lerp(300,620,p),1400,880,t,T(6)-.2,who="R",sway=0,rot=.03*math.sin(t*9))
    stopwatch(c,850,700,popin(t,T(7))*1.0,t)
def s_lie(c,u,t):         # Priya leti rahi, to khaane ki cheeni
    B(c,t,3);head(c,"PRIYA LETI RAHI...",t,y=300,size=84)
    vessel(c,t,1020,320)
    text(c,"KHOON",120,840,34,WHT,al="l",shadow=0)
    for i in range(7):
        k=popin(t,T(9)+i*.12)
        if k>.02:cube(c,(140+i*150+t*90)%1100,1020+60*math.sin(i*1.7+t*2),46*min(1,k),t+i)
    q=popin(t,T(8)-.1)
    if q>.02:s=sprite("p_sofa",wd=360);c.save();c.translate(260,560);c.scale(q,q);c.set_source_surface(s,-180,-s.get_height()/2);c.paint();c.restore()
    if t>T(9):pill(c,720,580,"KHAANE KI CHEENI",44,(.85,.3,.35))
def s_rise(c,u,t):        # khoon mein zyada chadh gayi
    B(c,t,4,True);head(c,"KHOON MEIN CHEENI ZYADA!",t,y=300,size=74)
    vessel(c,t,1050,280,(.7,.1,.18))
    for i in range(16):cube(c,(60+i*70+t*120)%1100,1050+80*math.sin(i*2.1+t*2.5),44,t*.7+i)
    meter(c,190,880,popin(t,T(10)-.05)*.8,lerp(.4,.95,eo((t-T(10))*1.2)),"SUGAR",RED)
    actor(c,"d_shock",830,930,440,t,T(10)+.1,who="D")
def s_rahul(c,u,t):       # par Rahul chala, to uski muscles ne
    B(c,t,5,True);head(c,"PAR RAHUL CHALA...",t,y=300,size=84)
    actor(c,"r_walk",330,1400,820,t,T(12)-.1,sway=0,rot=.03*math.sin(t*9))
    g=cl((t-T(13))*2);muscle(c,790,860,popin(t,T(13))*.85,t,g)
    if g>.5:arrow_(c,560,1060,700,930)
def arrow_(c,x0,y0,x1,y1,k=YEL):
    col(c,k);c.set_line_width(18);c.set_line_cap(1);c.move_to(x0,y0);c.line_to(x1,y1);c.stroke()
    ang=math.atan2(y1-y0,x1-x0);L=44
    c.move_to(x1+math.cos(ang)*12,y1+math.sin(ang)*12);c.line_to(x1-L*math.cos(ang-.5),y1-L*math.sin(ang-.5));c.line_to(x1-L*math.cos(ang+.5),y1-L*math.sin(ang+.5));c.close_path();c.fill()
def s_burn(c,u,t):        # wo cheeni, fuel ki tarah jala daali!  (AHA)
    B(c,t,6,True);head(c,"MUSCLES NE CHEENI JALA DI!",t,y=300,size=72)
    vessel(c,t,1130,240)
    muscle(c,540,720,1.0,t,1)
    for i in range(8):
        a=t-(T(14)+i*.22)
        if a<0:cube(c,100+i*120,1130+40*math.sin(i+t*2),42,i);continue
        p=eo(min(1,a*1.6))
        if p<1:cube(c,lerp(100+i*120,540,p),lerp(1130,720,p)-120*math.sin(p*math.pi),42*(1-.7*p),i+t*3)
    flame(c,540,600,popin(t,T(15)-.1)*1.1,t);flame(c,420,640,popin(t,T(15)+.2)*.7,t);flame(c,660,640,popin(t,T(15)+.35)*.7,t)
    actor(c,"d_flex",900,1400,420,t,T(16)-.1,who="D")
    if t>T(15):pill(c,330,930,"FUEL!",50,(.95,.5,.1))
def s_shock(c,u,t):       # Priya: sirf chalne se?!
    B(c,t,7,True);head(c,"SIRF CHALNE SE?!",t,y=320,size=100,k=YEL,t0=T(17))
    actor(c,"p_shock",540,1400,980,t,T(17)-.2,who="P")
def s_study(c,u,t):       # study mein dikha: khaane ke baad, 2 se 5 minute
    B(c,t,8,True);head(c,"STUDY MEIN DIKHA",t,y=300,size=88)
    q=popin(t,T(18)+.2)
    if q>.02:
        c.save();c.translate(400,640);c.scale(min(q,1.05),min(q,1.05));rr(c,-300,-150,600,300,30);fs(c,WHT,INK,7)
        text(c,"7 STUDIES",0,-70,56,INK,shadow=0);text(c,"Sports Medicine",0,0,40,(.4,.4,.5),shadow=0);text(c,"2022",0,60,44,(.4,.4,.5),shadow=0);c.restore()
    stopwatch(c,400,1060,popin(t,T(20)-.05)*1.1,t,"2-5 MIN")
    actor(c,"d_point",850,1270,560,t,T(18)-.1,who="D")
    note(c,t)
def s_graph(c,u,t):       # halki walk bhi, sugar ka spike kam kar sakti hai
    B(c,t,9);head(c,"SPIKE KAM HO SAKTA HAI",t,y=300,size=78,k=YEL)
    graph(c,t,T(21)-.2)
    note(c,t)
def s_share(c,u,t):       # share line
    B(c,t,10,True);head(c,"US DOST KO BHEJO!",t,y=300,size=88,k=YEL)
    share(c,t)
    actor(c,"d_run",830,1270,500,t,T(24)-.05,who="D",rot=.05*math.sin(t*8))
SH=[(0,s_hook),(T(3)-.1,s_meters),(T(4)-.35,s_sofa),(T(6)-.25,s_walk),(T(8)-.15,s_lie),(T(10)-.1,s_rise),(T(12)-.15,s_rahul),(T(14)-.1,s_burn),(T(17)-.25,s_shock),(T(18)-.15,s_study),(T(21)-.25,s_graph),(T(24)-.2,s_share)]
SPK={"D":(1,.55,.55),"P":(1,.6,.85),"R":(.55,.9,1)}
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
