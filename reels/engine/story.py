import cairo,json,math,random
W,H,FPS=1080,1920,30
D=json.load(open("work/t.json"));CH=D["chunks"];N=round(D["dur"]*FPS)
T=lambda k:CH[k][0][1]
INK=(.09,.08,.16);WHT=(1,1,1);YEL=(1,.82,.15);RED=(.93,.2,.22);GRN=(.2,.7,.4);PUR=(.55,.3,.9);NIGHT=(.13,.1,.3)
R_=(.95,.3,.3);Y_=(1,.78,.2);P_=(.6,.38,.95)
cl=lambda v,a=0.,b=1.:max(a,min(b,v))
eo=lambda t:1-(1-cl(t))**3
def bk(t):
    t=cl(t)
    if t<=0:return .01
    t-=1;return t*t*(2.9*t+1.9)+1
def lerp(a,b,t):return a+(b-a)*t
def col(c,k,a=1):c.set_source_rgba(*k,a)
def fs(c,f,o=INK,w=9):
    col(c,f);c.fill_preserve()
    if w:col(c,o);c.set_line_width(w);c.stroke()
    else:c.new_path()
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def circ(c,x,y,r):c.new_sub_path();c.arc(x,y,r,0,7)
def ell(c,x,y,a,b):
    c.save();c.translate(x,y);c.scale(max(a,.1),max(b,.1));c.new_sub_path();c.arc(0,0,1,0,7);c.restore()
def font(c,s):c.select_font_face("Poppins",0,1);c.set_font_size(s)
def text(c,s,x,y,size,f=WHT,o=INK,ow=12,sc=1,rot=0,al="c",maxw=None):
    if sc<=.01:return
    font(c,size);e=c.text_extents(s)
    if maxw and e.x_advance>maxw:size*=maxw/e.x_advance;font(c,size);e=c.text_extents(s)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(sc,sc)
    c.move_to(-e.x_advance/2 if al=="c" else 0,size*.35);c.text_path(s)
    if ow:
        c.set_line_join(1);col(c,o);c.set_line_width(ow);c.stroke_preserve()
    col(c,f);c.fill();c.restore()
def bg(c,a,b,rays=None,t=0):
    g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
    if rays:
        col(c,rays,.16)
        for i in range(12):
            q=i*math.pi/6+t*.25;c.move_to(540,850);c.line_to(540+2200*math.cos(q),850+2200*math.sin(q));c.line_to(540+2200*math.cos(q+.26),850+2200*math.sin(q+.26));c.close_path();c.fill()
def floor(c,k,y=1290):
    col(c,k);c.rectangle(-300,y,1700,900);c.fill();col(c,INK);c.set_line_width(9);c.move_to(-300,y);c.line_to(1400,y);c.stroke()
def ik(a,b,L,s):
    dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy) or 1
    if d>2*L:k=2*L/d;b=(a[0]+dx*k,a[1]+dy*k);dx*=k;dy*=k;d=2*L
    h=math.sqrt(max(0,L*L-d*d/4));return (a[0]+dx/2-dy/d*h*s,a[1]+dy/2+dx/d*h*s),b
def face(c,k,r=68,t=0):
    col(c,INK);bl=(t%2.7)<.1
    ex=24;ey=-4
    if k=="shock":
        for s in(-1,1):circ(c,s*26,-10,15);fs(c,WHT,w=6);circ(c,s*26,-8,5);col(c,INK);c.fill()
        ell(c,0,32,14,18);col(c,INK);c.fill()
    else:
        for s in(-1,1):
            if bl or k=="joy":
                c.set_line_width(7);c.new_sub_path();c.arc(s*ex,ey,11,math.pi,2*math.pi);c.stroke()
            else:circ(c,s*ex+(8 if k=="think" else 0),ey-(8 if k=="think" else 0),8.5);c.fill()
        c.set_line_width(7);c.set_line_cap(1);c.new_sub_path()
        if k in("smile","joy"):
            c.arc(0,16,24,.25,math.pi-.25)
            if k=="joy":c.close_path();c.fill()
            else:c.stroke()
        elif k=="sad":c.arc(0,42,20,math.pi+.4,2*math.pi-.4);c.stroke()
        elif k=="think":c.move_to(0,30);c.line_to(26,26);c.stroke()
        elif k=="angry":
            c.move_to(-20,32);c.line_to(20,32);c.stroke()
            for s in(-1,1):c.move_to(s*38,-32);c.line_to(s*12,-20);c.stroke()
        elif k=="talk":ell(c,0,30,14,4+12*abs(math.sin(t*14)));c.fill()
        else:c.move_to(-16,30);c.line_to(16,30);c.stroke()
def man(c,x,y,s=1,hl=(-60,140),hr=(60,140),fl=(-48,0),fr=(48,0),f="smile",t=0,cap=RED,bob=0,flip=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s);c.set_line_cap(1);c.set_line_join(1)
    hip=(0,-165+bob);sh=(0,-310+bob);P=[]
    for q,sg in((fl,1),(fr,-1)):k,e=ik(hip,q,96,sg);P.append([hip,k,e])
    for q,sg in((hl,1),(hr,-1)):k,e=ik(sh,(sh[0]+q[0],sh[1]+q[1]),92,sg);P.append([sh,k,e])
    P.append([hip,(0,-345+bob)]);hy=-408+bob
    for wd,k in((34,WHT),(17,INK)):
        col(c,k);c.set_line_width(wd)
        for p in P:
            c.move_to(*p[0])
            for q in p[1:]:c.line_to(*q)
            c.stroke()
        if k==WHT:circ(c,0,hy,84);c.fill()
    circ(c,0,hy,68);fs(c,WHT,w=14)
    c.save();c.translate(0,hy+8);face(c,f,t=t);c.restore()
    if cap:
        c.move_to(-70,hy-26);c.curve_to(-66,hy-104,66,hy-104,70,hy-26);c.close_path();fs(c,cap,w=9)
        rr(c,10,hy-40,104,20,10);fs(c,cap,w=9)
    c.restore();hx=lambda p:(x+flip*s*p[0],y+s*p[1]);return hx(P[2][2]),hx(P[3][2])
def ghost(c,x,y,s,k,t,kind="b",mouth=0,fat=1,sil=False,look=0):
    if s<.02:return
    c.save();c.translate(x,y+14*math.sin(t*4));c.scale(s*fat,s);c.set_line_join(1)
    def body():
        c.move_to(-110,130);c.line_to(-110,-40);c.curve_to(-110,-190,110,-190,110,-40);c.line_to(110,130)
        for i in range(4):
            xa=110-55*i;w=12*math.sin(t*7+i);c.curve_to(xa-9,175+w,xa-46,175+w,xa-55,128)
        c.close_path()
    body();col(c,WHT);c.set_line_width(34);c.stroke();body();fs(c,(.05,.03,.12) if sil else k,w=12)
    if not sil:
        for s_ in(-1,1):
            ell(c,s_*118,20+10*math.sin(t*6+s_),30,20);fs(c,k,w=10)
    if kind=="b" and not sil:
        for s_ in(-1,1):c.move_to(s_*80,-115);c.line_to(s_*104,-190);c.line_to(s_*38,-142);c.close_path();fs(c,WHT,w=9)
    if kind=="g" and not sil:
        rr(c,-105,-166,210,30,12);fs(c,INK,w=6);rr(c,-64,-262,128,100,10);fs(c,INK,w=6);col(c,YEL);c.rectangle(-64,-190,128,18);c.fill()
    for s_ in(-1,1):
        ell(c,s_*42,-52,27,32 if (t%2.3)>.1 else 4);col(c,WHT if not sil else YEL);c.fill_preserve();col(c,INK);c.set_line_width(7);c.stroke()
        circ(c,s_*42+look*12,-48,11);col(c,INK);c.fill()
        if kind=="g" and not sil:c.set_line_width(11);c.move_to(s_*76,-104);c.line_to(s_*20,-80);c.stroke()
    if not sil:
        m=abs(math.sin(t*11))*mouth;ell(c,0,20,38,9+30*m);col(c,INK);c.fill()
        if m>.3:col(c,WHT);c.rectangle(-18,-4-18*m,12,14);c.rectangle(6,-4-18*m,12,14);c.fill()
        c.save();c.scale(1/fat,1);lab={"b":"BYAAJ","f":"FEE","g":"GST"}[kind];text(c,lab,0,98,46,WHT,INK,11);c.restore()
    c.restore()
def note(c,x,y,r=0,s=1,tx="₹"):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-62,-34,124,68,8);fs(c,(.55,.85,.55),w=7);circ(c,0,0,22);fs(c,(.75,.95,.72),w=5);text(c,tx,0,0,32,INK,ow=0);c.restore()
def phone(c,x,y,s=1,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-50,-95,100,190,18);fs(c,INK,WHT,9);rr(c,-38,-76,76,148,8);fs(c,(.35,.75,1),w=0);circ(c,0,0,18);col(c,WHT,.8);c.fill();c.restore()
def card(c,x,y,s=1,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-110,-68,220,136,18);fs(c,(.2,.45,.95),w=9);col(c,INK);c.rectangle(-110,-40,220,28);c.fill();rr(c,-84,12,50,34,6);fs(c,YEL,w=5);c.restore()
def bubble(c,x,y,w,h,tx,ty,sc=1):
    if sc<.02:return
    c.save();c.translate(x,y);c.scale(sc,sc);c.translate(-x,-y);rr(c,x-w/2,y-h/2,w,h,46);fs(c,WHT,w=10)
    b=y+h/2;c.move_to(tx-36,b-6);c.line_to(tx+10,ty);c.line_to(tx+36,b-6);fs(c,WHT,w=0);col(c,INK);c.set_line_width(10);c.move_to(tx-36,b);c.line_to(tx+10,ty);c.line_to(tx+36,b);c.stroke();c.restore()
def shop(c,t):
    bg(c,(1,.86,.5),(1,.72,.4));floor(c,(.75,.45,.3))
    for i in range(4):
        col(c,INK);c.rectangle(80,560+i*0,920,10) if i==0 else None;c.fill()
    rr(c,90,470,900,130,20);fs(c,RED,w=10);text(c,"MOBILE SHOP",540,535,74)
    for r in range(2):
        col(c,(.6,.35,.22));c.rectangle(110,800+r*190-70,860,18);c.fill()
        for i in range(6):phone(c,180+i*145,690+r*190-18,.52)
def counter(c,x=600,w=520):
    rr(c,x,1090,w,230,12);fs(c,(.55,.3,.2),w=10);rr(c,x-25,1065,w+50,44,10);fs(c,(.85,.55,.35),w=10)
def poof(c,x,y,p,s=1):
    if not 0<p<1:return
    for i in range(9):
        a=i*.7;d=170*s*eo(p);circ(c,x+d*math.cos(a),y+d*math.sin(a),60*s*(1-p)+4);col(c,WHT,1-p*.5);c.fill()
def qm(c,x,y,s,t):text(c,"?",x,y,s,YEL,INK,26,rot=.1*math.sin(t*6))
def night(c,t,a=NIGHT,b=(.3,.18,.5)):
    bg(c,a,b);rd=random.Random(3)
    for i in range(26):circ(c,rd.random()*1080,220+rd.random()*800,3+2*math.sin(t*3+i));col(c,WHT,.6);c.fill()
    floor(c,(.2,.14,.36))
# ---- shots: f(c,u seconds in shot,p 0..1,t global)
def s0(c,u,p,t):
    bg(c,(1,.85,.25),(1,.65,.2),WHT,t);floor(c,(.95,.55,.2));b=-28*abs(math.sin(t*9))
    h=man(c,540,1280,1.2,(-120,40+50*math.sin(t*9)),(120,-110),(-60,b*.3),(60,0),"joy",t,bob=b);phone(c,h[1][0],h[1][1]-40,1.15,.15)
    text(c,"₹30,000",540,460,170,WHT,INK,30,bk(u*4),-.04)
def s1(c,u,p,t):
    bg(c,(.95,.3,.28),(.7,.1,.2),(1,.7,.5),t);floor(c,(.5,.05,.15));y=lerp(-900,0,eo(u*2.2))
    c.save();c.translate(0,y);rr(c,480,330,500,740,12);fs(c,WHT,w=10);text(c,"BILL",730,410,76,INK,ow=0)
    for i in range(4):
        col(c,(.7,.7,.75));rr(c,530,490+i*70,220,20,8);c.fill();rr(c,840,490+i*70,90,20,8);c.fill()
    c.restore();text(c,"₹33,800",730,860,100,RED,WHT,20,bk((u-.9)*4),-.08);man(c,260,1280,1.2,(-70,-70),(70,-70),f="shock",t=t,bob=6*math.sin(t*30))
def s2(c,u,p,t):
    night(c,t)
    for i,(x,k,kd,s) in enumerate(((230,R_,"b",1.0),(540,Y_,"f",.8),(850,P_,"g",1.0))):ghost(c,x,960,s*bk((u-i*.15)*3),k,t+i,kd,1,sil=True) if kd=="g" else ghost(c,x,960,max(.01,s*bk((u-i*.15)*3)),k,t+i,kd,1,sil=True)
    for i in range(10):
        q=(u*.9+i*.1)%1;x=[230,540,850][i%3];note(c,lerp(540+(i-5)*90,x,q),lerp(520,975,q*q),q*5+i,1.1*(1-q*.6))
    text(c,"3 BHOOT?",540,500,130,YEL,INK,26,bk(u*4))
def s3(c,u,p,t):
    bg(c,(.22,.1,.35),(.05,.02,.1));g=cairo.RadialGradient(540,880,80,540,880,620);g.add_color_stop_rgba(0,.7,.5,1,.5);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.paint()
    ghost(c,540,920,2.1+.25*p,P_,t,"g",sil=True,look=math.sin(t*3));qm(c,540,500,210*bk(u*4) or 1,t) if u<1e9 else 0
def s5(c,u,p,t):
    bg(c,(.2,.65,.95),(.1,.4,.85),WHT,t);k=bk(u*3.5);c.save();c.translate(540,820);c.scale(k,k);c.translate(-540,-820);rr(c,230,480,620,700,40);fs(c,WHT,w=14);rr(c,230,480,620,160,40);fs(c,RED,w=14)
    text(c,"DAY",540,562,100);text(c,"1",540,850,360,INK,ow=0);text(c,"of 50",540,1095,84,RED,ow=0)
    for x in(360,720):rr(c,x-16,430,32,100,16);fs(c,INK,w=4)
    q=cl((u-.1)*2.2)
    if q<1:
        c.translate(540,640);c.scale(1,max(.02,1-q));rr(c,-310,0,620,540,30);fs(c,(.92,.92,.96),w=10)
    c.restore();man(c,180,1330,.8,(-60,-60),(90,-60+25*math.sin(t*12)),f="joy",t=t)
def s6(c,u,p,t):
    bg(c,(.12,.55,.38),(.05,.35,.28),YEL,t);k=bk(u*4);b=60*abs(math.sin(u*6))*(1-p);circ(c,540,620-b,150*k);fs(c,YEL,w=14);circ(c,540,620-b,116*k);fs(c,(1,.9,.45),w=7);text(c,"₹",540,620-b,170*k+1,INK,ow=0)
    for i,(w,kk) in enumerate((("MONEY",WHT),("SIMPLY",YEL),("TOLD",WHT))):text(c,w,540,880+i*150,150,kk,INK,26,bk((u-.1-i*.14)*5))
def keeper(c,t,f="talk",x=800):man(c,x,1270,1.1,(-90,-10+20*math.sin(t*6)),(70,60),f=f,t=t,cap=None);counter(c)
def s7(c,u,p,t):
    shop(c,t);keeper(c,t,"smile");x=lerp(-150,280,eo(u*1.3));w=math.sin(t*14)*(u<.8);man(c,x,1290,1.1,(-50,110+30*w),(60,110-30*w),(-50*w-20,0),(50*w+20,0),"smile",t)
def s8(c,u,p,t):
    shop(c,t);keeper(c,t);man(c,200,1290,1.1,(-60,120),(70,-40),f="joy",t=t)
    k=bk(u*4);bubble(c,520,500,860,300,760,725,k);text(c,"Bas ₹2,750",520,462,124,RED,WHT,0,k);text(c,"per mahina!",520,582,70,INK,ow=0,sc=k)
def s9(c,u,p,t):
    bg(c,(.6,.85,1),(.4,.7,.95));floor(c,(.35,.6,.5));man(c,360,1290,1.1,(-80,110),(40,-80),f="think",t=t)
    for x,y,r in((480,770,22),(530,715,32)):circ(c,x,y,r*bk(u*5));fs(c,WHT,w=8)
    k=bk((u-.15)*4);c.save();c.translate(650,540);c.scale(k or .01,k or .01);ell(c,0,0,340,165);fs(c,WHT,w=10)
    if u<.95:text(c,"₹2,750...",0,-8,104,INK,ow=0)
    else:
        for i in(-1,1):
            c.save();c.translate(i*120,-5);c.move_to(-70,-60);c.line_to(70,-60);c.line_to(0,90);c.close_path();fs(c,YEL,w=9)
            for a,b in((-20,-30),(20,-25),(0,20)):circ(c,a,b,13);col(c,RED);c.fill()
            c.restore()
        c.set_line_cap(1);col(c,RED);c.set_line_width(18);c.move_to(-230,90);c.line_to(230,-95);c.stroke()
    c.restore()
def s11(c,u,p,t):
    bg(c,(.95,.55,.75),(.75,.3,.6),WHT,t);rr(c,260,760,560,560,50);fs(c,(.3,.3,.4),w=14);rr(c,320,820,440,170,16);fs(c,(.7,.95,.75),w=8)
    text(c,"OK ✓" if 0 else ("DONE!" if u>.5 else "..."),540,905,80,INK,ow=0)
    for i in range(6):rr(c,345+(i%3)*140,1030+(i//3)*110,110,80,16);fs(c,WHT,w=6)
    card(c,540,lerp(380,680,eo(u*2.5)),2.0,0.03);
def s12(c,u,p,t):
    bg(c,(.07,.05,.14),(.12,.08,.22));floor(c,(.08,.06,.16));o=eo((u-.1)*1.2)
    col(c,(.95,.8,.4));c.rectangle(420,560,420,730);c.fill();c.move_to(420,1290);c.line_to(840,1290);c.line_to(1000,1500);c.line_to(100,1500);c.close_path();col(c,(.95,.8,.4),.4*o);c.fill()
    for i,(x,y,s) in enumerate(((540,1050,.85),(650,1150,.45),(740,1030,.85))):
        ghost(c,x,y,s,R_,t+i,"b",sil=True)
    w=lerp(420,70,o);c.move_to(420,560);c.line_to(420+w,560+(420-w)*.25*0-(420-w)*.1);c.line_to(420+w,1290+(420-w)*.2);c.line_to(420,1290);c.close_path();fs(c,(.5,.28,.2),w=10)
    man(c,190,1330,.95,(-60,130),(60,120),f="plain",t=t)
def gh(c,t,u,kind,k,title,col1):
    bg(c,*col1,WHT,t)
    ghost(c,540,lerp(1700,960,bk(u*2.4)),2.0,k,t,kind,.6);text(c,title,540,510,140,WHT,INK,30,bk((u-.25)*4),-.04,maxw=940)
def s13(c,u,p,t):gh(c,t,u,"b",R_,"BHOOT #1",((.25,.1,.3),(.5,.1,.2)))
def s14(c,u,p,t):
    bg(c,(.3,.12,.35),(.6,.12,.2),WHT,t);ghost(c,300,1020,1.4,R_,t,"b",.3,look=1);k=bk(u*4);circ(c,730,820,230*k);fs(c,WHT,w=16);text(c,"18%",730,800,170,RED,WHT,0,k);text(c,"byaaj / saal",730,915,46,INK,ow=0,sc=k)
def s15(c,u,p,t):
    night(c,t,(.3,.08,.2),(.5,.15,.25));ghost(c,540,1010,1.45,R_,t,"b",1,1+.45*eo(p*1.3))
    for i in range(7):
        q=(u*1.3+i/7)%1;note(c,lerp(-60 if i%2 else 1140,540,q),lerp(700+i*40,1010,q),q*4,1.2*(1-q*.5))
    text(c,"₹{:,}".format(int(3005*eo(u/1.1))),540,540,180,YEL,INK,30)
def s16(c,u,p,t):
    bg(c,(1,.8,.45),(1,.65,.35));floor(c,(.85,.45,.25));man(c,360,1290,1.3,(-130,-10),(130,-10),f="plain",t=t,bob=-8*math.sin(t*5));ghost(c,790,1040,1.1,R_,t,"b",0,1.3,look=-1);text(c,"Pata tha yaar...",440,580,80,WHT,INK,18,bk(u*4))
def s17(c,u,p,t):
    night(c,t);q=cl((u-.65)*2)
    if q>0:
        ghost(c,760,900,1.3*bk(q),P_,t,"g",sil=True);ghost(c,560,1160,.6*bk(q),Y_,t+1,"f",sil=True)
    ghost(c,290,1010,1.35,R_,t,"b",.2,1.2,look=1);text(c,"Aur kaun?!",540,540,120,YEL,INK,24,bk((u-.6)*4))
def receipt(c):
    rr(c,190,420,700,890,14);fs(c,WHT,w=12);text(c,"BILL",540,510,90,INK,ow=0)
    for i in range(7):col(c,(.75,.75,.8));rr(c,250,600+i*90,330,22,8);c.fill();rr(c,700,600+i*90,120,22,8);c.fill()
    text(c,"*processing fee lagegi",540,1230,34,(.5,.5,.55),ow=0)
def s19(c,u,p,t):
    bg(c,(.35,.8,.75),(.15,.55,.6),WHT,t);receipt(c);x,y=lerp(900,540,eo(u*1.4)),lerp(560,1150,eo(u*1.4))
    c.save();circ(c,x,y,170);col(c,(.85,.97,1));c.fill_preserve();c.clip();ghost(c,540,1155,.75,Y_,t,"f",.2);c.restore();circ(c,x,y,170);col(c,INK);c.set_line_width(26);c.stroke();c.set_line_cap(1);c.set_line_width(44);c.move_to(x+125,y-125);c.line_to(x+260,y-260);c.stroke()
def s20(c,u,p,t):gh(c,t,u,"f",Y_,"BHOOT #2",((.1,.45,.55),(.05,.25,.4)))
def s21(c,u,p,t):
    bg(c,(.1,.45,.55),(.05,.25,.4),YEL,t);ghost(c,540,1130,1.05,Y_,t,"f",1)
    for i,(a,tt) in enumerate((("Fee   ₹199",0.1),("+ GST   ₹36",.6))):text(c,a,540,700+i*110,86,WHT,INK,18,bk((u-tt)*4))
    text(c,"= ₹235",540,520,170,YEL,INK,30,bk((u-.95)*4))
    note(c,lerp(900,560,(u*1.2)%1),lerp(850,1130,(u*1.2)%1),u*5,1)
def s22(c,u,p,t):
    bg(c,(.6,.9,.6),(.35,.75,.5));floor(c,(.25,.55,.35));fl=1 if int(u*2)%2==0 else -1
    man(c,540,1290,1.2,(-100,-30),(100,-30),f="think",t=t,flip=fl);ghost(c,540,665,.6,Y_,t,"f",.4);text(c,"Kidhar?",250 if fl>0 else 830,560,86,WHT,INK,18)
def s24(c,u,p,t):
    bg(c,(.12,.04,.2),(.06,.02,.12));q=eo((u-.7)*1.6)
    for s_ in(-1,1):
        for e in(0,1):
            pass
    ex=look=math.sin(t*4)
    for s_ in(-1,1):
        ell(c,540+s_*110,860,80,95 if (t%1.6)>.12 else 8);fs(c,YEL,w=0);circ(c,540+s_*110+ex*30,870,34);col(c,INK);c.fill()
    for s_ in(-1,1):
        x0=540+s_*lerp(230,330,q)
        for i in range(8):
            xx=x0+s_*i*80;col(c,(.6,.1,.2) if i%2 else (.48,.06,.16));c.rectangle(min(xx,xx+s_*82),-200,82,2500);c.fill()
    text(c,"Sabse chaalaak...",540,500,100,WHT,INK,22,bk(u*4))
def s26(c,u,p,t):
    bg(c,(.2,.08,.35),(.08,.02,.15));c.move_to(480,150);c.line_to(600,150);c.line_to(980,1400);c.line_to(100,1400);c.close_path();col(c,YEL,.3);c.fill()
    ghost(c,540,980,2.0*bk(u*3)+.01,P_,t,"g",.2,look=math.sin(t*5));text(c,"BHOOT #3",540,510,150,YEL,INK,30,bk((u-.3)*4))
def s27(c,u,p,t):
    bg(c,(.65,.35,1),(.4,.1,.75),WHT,t);ghost(c,540,1190,1.0,R_,t,"b",0,1.5,look=0);ghost(c,540,lerp(300,950,eo(u*2)),.8,P_,t,"g",.8)
    text(c,"BYAAJ PAR BHI",540,475,88,WHT,INK,22,bk((u-.1)*4));text(c,"GST!",540,620,170,YEL,INK,34,bk((u-.75)*4)*(1+.04*math.sin(t*20)),-.05)
def s28(c,u,p,t):
    bg(c,(1,.75,.5),(.95,.5,.4));floor(c,(.75,.3,.3));h=man(c,250,1290,1.2,(-60,120),(140,20),f="sad",t=t);ghost(c,790,1030,1.2,R_,t,"b",.6,1.25,look=-1);q=eo(u*1.1);note(c,lerp(h[1][0],690,q),lerp(h[1][1],1050,q),q*.4,1.4)
    text(c,"Byaaj ₹3,005",540,560,110,WHT,INK,22,bk(u*4))
def s29(c,u,p,t):
    bg(c,(.6,.3,.95),(.35,.1,.65),WHT,t);ghost(c,330,1050,1.15,R_,t,"b",0,1.2,look=1);ghost(c,790,lerp(560,960,eo(u*1.6)),1.2,P_,t,"g",.6,look=-1);q=eo((u-.5)*1.6);note(c,lerp(420,740,q),lerp(1010,960,q),q,1.5)
    text(c,"+18% TAX",540,500,150,YEL,INK,30,bk((u-.7)*5),-.1)
def s31(c,u,p,t):
    night(c,t);q=cl((u-.85)*1.6);ghost(c,270,1060,1.1,P_,t,"g",1,look=1)
    if q<=0:
        for i in range(5):note(c,700+(i-2)*14,950-i*22,.08*i,1.8)
    poof(c,700,920,q,1.4);text(c,"₹540",620,560,220,YEL,INK,34,bk(u*4)*(1-.0*q))
    if q>.2:text(c,"GAYAB!",700,920,110,RED,WHT,20,bk(q*2),-.1)
def s32(c,u,p,t):
    bg(c,(1,.9,.4),(1,.75,.2),WHT,t);floor(c,(.95,.6,.15));man(c,540,1290,1.1,(-100,20),(60,-150),f="joy",t=t,bob=-20*abs(math.sin(t*8)));k=bk(u*5);circ(c,540,520,110*k);fs(c,WHT,w=14);text(c,"?",540,520,170,RED,WHT,0,k)
    for i in range(8):
        a=i*math.pi/4+t;col(c,WHT);c.set_line_width(14);c.move_to(540+140*math.cos(a),520+140*math.sin(a));c.line_to(540+185*math.cos(a),520+185*math.sin(a));c.stroke()
def s33(c,u,p,t):
    night(c,t);q=eo(u*2.2)
    for x,k,kd,s in((250,R_,"b",1.05),(540,Y_,"f",.7),(830,P_,"g",1.05)):ghost(c,x,1010,s,k,t*3,kd,1)
    y=lerp(-900,600,q);c.set_line_width(9);col(c,WHT)
    for i in range(12):
        c.move_to(60+i*88,y);c.line_to(60+i*88+20,y+680);c.stroke()
    for j in range(9):c.move_to(50,y+j*84);c.line_to(1050,y+j*84);c.stroke()
    text(c,"PAKDE GAYE!",540,480,120,YEL,INK,24,bk((u-.45)*4))
def s34(c,u,p,t):
    shop(c,t);keeper(c,t,"smile");h=man(c,300,1290,1.25,(-60,120),(150,-20),f="angry",t=t);
    k=bk((u-.2)*4);card(c,620,960,.8,.2);c.save();c.translate(h[1][0]+30,h[1][1]-30);c.scale(k or .01,k or .01);c.new_path()
    for i in range(8):c.line_to(110*math.cos(i*math.pi/4+.39),110*math.sin(i*math.pi/4+.39))
    c.close_path();fs(c,RED,WHT,12);text(c,"RUKO!",0,0,54,WHT,ow=0);c.restore()
def s35(c,u,p,t):
    bg(c,(.3,.75,1),(.15,.5,.95),WHT,t);floor(c,(.1,.35,.75));man(c,250,1330,1.05,(-70,110),(90,-70),f="talk",t=t)
    for i,(x,k,kd,s,dl) in enumerate(((560,R_,"b",.75,1.5),(740,Y_,"f",.5,1.85),(920,P_,"g",.75,2.1))):
        q=(u-dl)*1.8
        if q<0:ghost(c,x,1150,s,k,t*2,kd,.8)
        poof(c,x,1150,q,.9)
    k=bk(u*4);bubble(c,540,540,900,360,300,800,k);text(c,"Sab milakar",540,450,84,INK,ow=0,sc=k);text(c,"TOTAL",540,558,150,RED,WHT,0,bk((u-.9)*4));text(c,"kitna dena padega?",540,665,70,INK,ow=0,sc=bk((u-1.2)*4))
def s37(c,u,p,t):
    bg(c,(1,.45,.6),(.75,.2,.6),WHT,t);phone(c,360,980,3.0,-.1);q=eo(u*1.1);x,y=lerp(380,880,q),lerp(980,560,q);c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.9,1.9);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,w=8);c.restore()
    text(c,"DOST KO BHEJO",540,460,104,YEL,INK,24,bk(u*4))
def s38(c,u,p,t):
    shop(c,t);man(c,620,1290,1.1,(-60,120),(90,-30+20*math.sin(t*8)),f="joy",t=t,cap=(.2,.5,.95));phone(c,735,900,.8)
    for i,(x,k,kd,s) in enumerate(((60,R_,"b",.8),(230,Y_,"f",.5),(360,P_,"g",.75))):ghost(c,x+lerp(-260,0,eo(u)),1140,s,k,t+i,kd,.3,look=1)
    text(c,"Dost",640,700,64,WHT,(.2,.3,.8),16)
def s40(c,u,p,t):
    night(c,t,(.1,.2,.45),(.3,.45,.8));c.save()
    for i in range(14):col(c,WHT,.35);y=560+i*52;x=(i*331-t*1900)%1500-200;c.rectangle(x,y,200,7);c.fill()
    c.restore()
    w=math.sin(t*18);x=lerp(420,760,eo(u*.8));man(c,x,1290,1.2,(-80,40+70*w),(80,40-70*w),(-95*w,-20*abs(w)),(95*w,-20*abs(w)),"joy",t,rot=.14,bob=-14*abs(w))
    for i,(dx,k,kd,s) in enumerate(((-290,R_,"b",.75),(-440,Y_,"f",.5),(-570,P_,"g",.75))):ghost(c,x+dx-35*u,1080,s,k,t*1.5+i,kd,1,look=1)
    text(c,"JALDI BHEJO!",540,500,124,YEL,INK,26,bk(u*4))
    text(c,"Follow  •  Day 2: Roz ka ₹50",540,640,50,WHT,INK,14,bk((u-.7)*4))
SH=[(T(0),s0),(T(1),s1),(T(2),s2),(T(3),s3),(T(5),s5),(T(6),s6),(T(7),s7),(T(8),s8),(T(9),s9),(T(11),s11),(T(12),s12),(T(13),s13),(T(14),s14),(T(15),s15),(T(16),s16),(T(17),s17),(T(19),s19),(T(20),s20),(T(21),s21),(T(22),s22),(T(24),s24),(T(26),s26),(T(27),s27),(T(28),s28),(T(29),s29),(T(31),s31),(T(32),s32),(T(33),s33),(T(34),s34),(T(35),s35),(T(37),s37),(T(38),s38),(T(40),s40)]
def hud(c,t):
    if not T(13)-.1<t<T(35):return
    k=eo((t-T(13)+.1)*3);y=lerp(120,290,k);ex=0
    for at,v in((T(15),3005),(T(21)+.95,235),(T(31),540)):ex+=v*eo((t-at)*1.2)
    rr(c,70,y-62,830,124,62);col(c,INK,.88);c.fill()
    text(c,"Extra",165,y,44,(.8,.8,.9),ow=0);text(c,"₹{:,}".format(round(ex)),360,y,70,YEL,ow=0)
    for i,(at,kk,kd,s) in enumerate(((T(13),R_,"b",.27),(T(20),Y_,"f",.27),(T(26),P_,"g",.25))):
        x=560+i*125
        if t<at:circ(c,x,y,46);col(c,(.3,.28,.42));c.fill();text(c,"?",x,y,56,WHT,ow=0)
        else:ghost(c,x,y+4,s*(1+.6*(1-eo((t-at)*2))),kk,0.5,kd)
    if T(14)<t<T(32):(rr(c,70,y+72,830,48,24),col(c,INK,.75),c.fill(),text(c,"Maan lo: card EMI, 18% saalana, 12 mahine, fee ₹199 + GST",485,y+96,25,WHT,ow=0))
def caps(c,t):
    k=max([i for i,ch in enumerate(CH) if ch[0][1]-.04<=t] or [0]);ch=CH[k]
    if t>ch[-1][2]+.5:return
    size=76;font(c,size);sp=22;ws=[c.text_extents(w[0]).x_advance for w in ch];tot=sum(ws)+sp*(len(ws)-1)
    lines=[list(range(len(ch)))]
    if tot>880:
        best=min(range(1,len(ch)),key=lambda j:abs(sum(ws[:j])-sum(ws[j:])));lines=[lines[0][:best],lines[0][best:]]
    pop=lerp(.82,1,bk((t-ch[0][1]+.04)*7));y0=1440-(len(lines)-1)*48
    c.save();c.translate(515,1440);c.scale(pop,pop);c.translate(-515,-1440)
    for li,L in enumerate(lines):
        tw=sum(ws[j] for j in L)+sp*(len(L)-1);x=515-tw/2
        for j in L:
            act=ch[j][1]-.03<=t and (j==len(ch)-1 or t<ch[j+1][1]-.03)
            text(c,ch[j][0],x+ws[j]/2,y0+li*98,size,YEL if act else WHT,INK,20,1.06 if act else 1);x+=ws[j]+sp
    c.restore()
def surf(f):
    t=f/FPS;i=max(j for j,(a,_) in enumerate(SH) if a-.034<=t or j==0);a=SH[i][0];b=SH[i+1][0] if i+1<len(SH) else D["dur"]
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);u=max(0,t-a);p=cl(u/(b-a))
    z=1+.05*p+.10*(1-eo(u*6))*(i>0);c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);SH[i][1](c,u,p,t);c.restore()
    hud(c,t);caps(c,t)
    if i>0 and u<.07:col(c,WHT,.45*(1-u/.07));c.paint()
    return S
def raw(f):S=surf(f);S.flush();return bytes(S.get_data())
