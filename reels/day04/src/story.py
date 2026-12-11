from shots import *
# Day 4: Rahul's griha pravesh. Repo rate up, EMI same, loan quietly longer.
PINK=(1,.5,.75);RB=(.2,.45,.95);HAIR=(.22,.13,.1);GREY=(.75,.75,.78);MARI=(1,.6,.1);LEAF=(.2,.6,.25)
def speaking(t,who):
    for sp,a,b in LN:
        if sp==who and a<=t<=b:return True
    return False
def rahul(c,x,y,s=1,*a,f="smile",t=0,old=False,**k):
    h=man(c,x,y,s,*a,f=("talk" if speaking(t,"R") and f in("smile","joy","think","plain") else f),t=t,cap=RB,**k)
    if old:
        bob=k.get("bob",0);rot=k.get("rot",0);flip=k.get("flip",1)
        c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s);hy=-408+bob
        c.move_to(-34,hy+30);c.curve_to(-20,hy+18,-6,hy+22,0,hy+26);c.curve_to(6,hy+22,20,hy+18,34,hy+30);c.curve_to(18,hy+40,-18,hy+40,-34,hy+30);fs(c,GREY,w=5)
        for sx in(-1,1):circ(c,sx*24,hy-4,15);col(c,INK);c.set_line_width(5);c.stroke()
        c.restore()
    return h
def priya(c,x,y,s=1,*a,f="smile",t=0,bob=0,flip=1,rot=0,**k):
    h=man(c,x,y,s,*a,f=("talk" if speaking(t,"P") and f in("smile","joy","think","plain") else f),t=t,cap=None,bob=bob,flip=flip,rot=rot,**k)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s);hy=-408+bob
    circ(c,0,hy-80,36);fs(c,HAIR,w=9)
    c.move_to(-72,hy-6);c.curve_to(-80,hy-100,80,hy-100,72,hy-6);c.curve_to(40,hy-50,-40,hy-50,-72,hy-6);c.close_path();fs(c,HAIR,w=9)
    c.save();c.translate(36,hy-96);c.move_to(0,0);c.line_to(-26,-18);c.line_to(-26,18);c.close_path();c.move_to(0,0);c.line_to(26,-18);c.line_to(26,18);c.close_path();fs(c,PINK,w=6);c.restore()
    c.restore();return h
def sweat(c,x,y,t,n=2):
    for i in range(n):
        q=(t*1.4+i/n)%1;c.save();c.translate(x+i*34,y+q*120);c.move_to(0,-24);c.curve_to(18,0,13,20,0,20);c.curve_to(-13,20,-18,0,0,-24);fs(c,(.6,.85,1),w=5);c.restore()
def tag(c,x,y,s,txt,k):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);font(c,40);e=c.text_extents(txt);rr(c,-e.x_advance/2-24,-34,e.x_advance+48,68,34);fs(c,k,WHT,6);text(c,txt,0,0,40,WHT,ow=0);c.restore()
# ---------- the new flat (rich background with parallax) ----------
def toran(c,t,y=232,pan=0):
    col(c,INK);c.set_line_width(6);c.move_to(-40,y);c.line_to(1120,y);c.stroke()
    for i in range(13):
        x=-20+i*90+pan*.2;sw=4*math.sin(t*2+i)
        c.save();c.translate(x+sw,y+38);c.move_to(0,-36);c.curve_to(26,-6,18,30,0,44);c.curve_to(-18,30,-26,-6,0,-36);fs(c,LEAF,w=5);c.restore()
    for i in range(24):
        x=-30+i*48+pan*.2;yy=y+8+14*math.sin(i*math.pi/6)
        circ(c,x,yy,19);fs(c,MARI if i%2 else (1,.8,.15),w=5)
def lights(c,t,pan=0):
    for i in range(16):
        x=40+i*66+pan*.3;y=318+30*math.sin(i*.8)
        on=.55+.45*math.sin(t*5+i*1.7)
        g=cairo.RadialGradient(x,y,2,x,y,30);g.add_color_stop_rgba(0,1,.9,.5,.7*on);g.add_color_stop_rgba(1,1,.9,.5,0);c.set_source(g);circ(c,x,y,30);c.fill()
        circ(c,x,y,8);col(c,(1,.95,.6));c.fill()
def balloons(c,t,x0=120,pan=0):
    for i,(dx,dy,k) in enumerate(((0,0,RED),(70,-40,YEL),(-40,-70,(.3,.6,1)))):
        x=x0+dx+pan*.5;y=560+dy+12*math.sin(t*2.2+i)
        col(c,INK);c.set_line_width(3);c.move_to(x,y+70);c.curve_to(x+10,y+180,x-10,y+260,x0+pan*.5,y+420-dy);c.stroke()
        ell(c,x,y,52,64);fs(c,k,w=7);ell(c,x-18,y-22,10,16);col(c,WHT,.7);c.fill()
def room(c,t,pan=0,dim=0):
    g=cairo.LinearGradient(0,0,0,1290);g.add_color_stop_rgb(0,1,.9,.74);g.add_color_stop_rgb(1,.98,.76,.58);c.set_source(g);c.paint()
    # window with city and evening sky
    wx=600+pan*.6
    c.save();rr(c,wx,420,360,430,20);c.clip()
    g=cairo.LinearGradient(0,420,0,850);g.add_color_stop_rgb(0,.98,.62,.45);g.add_color_stop_rgb(1,1,.85,.55);c.set_source(g);c.paint()
    circ(c,wx+250,720,60);col(c,(1,.95,.7));c.fill()
    for i,(bx,bw,bh) in enumerate(((0,70,220),(64,90,300),(150,60,180),(205,80,260),(280,90,200))):
        rr(c,wx+bx,850-bh,bw,bh+20,6);col(c,(.45,.3,.45));c.fill()
        for j in range(int(bh/50)):
            col(c,(1,.9,.5),.8 if (i+j)%3 else .3);c.rectangle(wx+bx+14,850-bh+20+j*46,14,18);c.fill()
    c.restore();rr(c,wx,420,360,430,20);col(c,WHT);c.set_line_width(22);c.stroke_preserve();col(c,INK);c.set_line_width(8);c.stroke()
    col(c,INK);c.set_line_width(8);c.move_to(wx+180,420);c.line_to(wx+180,850);c.move_to(wx,635);c.line_to(wx+360,635);c.stroke()
    # light patch from the window
    c.move_to(wx,850);c.line_to(wx+360,850);c.line_to(wx+520,1290);c.line_to(wx-60,1290);c.close_path();col(c,(1,.95,.7),.22);c.fill()
    # moving boxes
    for i,(bx,by,bw,bh) in enumerate(((330,1110,170,180),(380,980,130,130))):
        x=bx+pan*.7;rr(c,x,by,bw,bh,8);fs(c,(.82,.6,.38),w=8);col(c,(.95,.85,.55));c.rectangle(x+bw/2-14,by,28,bh);c.fill()
    text(c,"SHIFTING",405+pan*.7,1200,26,(.45,.3,.2),ow=0)
    toran(c,t,pan=pan);lights(c,t,pan)
    # floor
    col(c,(.72,.48,.3));c.rectangle(-300,1290,1700,700);c.fill()
    col(c,(.6,.38,.22));c.set_line_width(4)
    for i in range(-6,14):c.move_to(540+(i*110-540)*1+pan,1290);c.line_to(540+(i*110-540)*2.2+pan*1.4,1920);c.stroke()
    col(c,WHT);c.rectangle(-300,1272,1700,22);c.fill();col(c,INK);c.set_line_width(8);c.move_to(-300,1294);c.line_to(1400,1294);c.stroke()
    if dim:col(c,INK,dim);c.paint()
def kalash(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,0,70,62);fs(c,(.85,.55,.2),w=8);rr(c,-40,-80,80,30,10);fs(c,(.85,.55,.2),w=7)
    for a in(-1.0,-.5,0,.5,1.0):c.save();c.translate(0,-84);c.rotate(a);c.move_to(0,0);c.curve_to(14,-30,10,-60,0,-80);c.curve_to(-10,-60,-14,-30,0,0);fs(c,LEAF,w=5);c.restore()
    ell(c,0,-110,34,30);fs(c,(.55,.35,.2),w=6);c.restore()
def big_phone(c,x,y,s,msgs,t,tick=0):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-230,-400,460,800,50);fs(c,INK,WHT,12);rr(c,-200,-350,400,700,24);fs(c,(.93,.95,1),w=0)
    rr(c,-200,-350,400,90,24);col(c,(.2,.45,.95));c.fill();c.rectangle(-200,-290,400,30);c.fill();text(c,"BANK",0,-305,40,WHT,ow=0)
    yy=-220
    for i,(m,k,q) in enumerate(msgs):
        if q<.02:continue
        c.save();c.translate(-170,yy);c.scale(q,q);font(c,46);rr(c,0,0,340,len(m)*62+30,24);fs(c,WHT,(.7,.75,.85),5)
        for j,l in enumerate(m):text(c,l,170,46+j*62,46,k[j] if isinstance(k,list) else k,ow=0,maxw=310)
        c.restore();yy+=len(m)*62+60
    if tick>0:
        circ(c,130,250,70*tick);fs(c,GRN,w=8);col(c,WHT);c.set_line_width(16);c.move_to(95,250);c.line_to(122,278);c.line_to(170,222);c.stroke()
    c.restore()
def tv(c,x,y,s,u,t):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-300,-190,600,380,24);fs(c,INK,WHT,10);rr(c,-276,-166,552,332,12);fs(c,(.1,.18,.4),w=0)
    rr(c,-276,-166,552,70,12);col(c,RED);c.fill();text(c,"BREAKING",-150,-131,40,WHT,ow=0);circ(c,220,-131,12);col(c,WHT,.5+.5*math.sin(t*10));c.fill()
    text(c,"RBI REPO RATE",0,-40,50,WHT,ow=0)
    q=eo((u-.4)*3);text(c,"5.50%",-160,70,70,(.75,.8,.9),ow=0)
    col(c,YEL);c.set_line_width(12);c.move_to(-40,70);c.line_to(-40+50*q,70);c.stroke()
    if q>.9:c.move_to(-10,48);c.line_to(12,70);c.line_to(-10,92);c.stroke()
    text(c,"6.00%",150,70,90*max(.01,bk((u-.7)*4)),YEL,INK,10)
    col(c,INK);c.set_line_width(10);c.move_to(-60,190);c.line_to(-100,250);c.move_to(60,190);c.line_to(100,250);c.stroke();c.restore()
def grid(c,x0,y0,n_old,n_new,u,t,cw=54,chh=16,gap=4):
    for i in range(n_new):
        r,k=divmod(i,12);x=x0+k*(cw+gap);y=y0+r*(chh+gap)
        if i<n_old:
            q=cl(u*1.8-i/n_old*1.2)
            if q<=0:continue
            rr(c,x,y,cw,chh,5);col(c,(.25,.75,.45),q);c.fill()
        else:
            j=i-n_old;q=eo(cl((u-j*.012)*5))
            if q<=0:continue
            yy=lerp(y-260,y,q);rr(c,x,yy,cw,chh,5);col(c,RED);c.fill_preserve();col(c,INK);c.set_line_width(3);c.stroke()
def iceberg(c,u,t):
    g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,.55,.85,1);g.add_color_stop_rgb(.42,.8,.95,1);g.add_color_stop_rgb(.42,.1,.45,.75);g.add_color_stop_rgb(1,.02,.18,.4);c.set_source(g);c.paint()
    wy=800
    for i in range(12):
        col(c,WHT,.6);c.set_line_width(6);c.new_sub_path();c.arc(i*100+30*math.sin(t*2)-20,wy,30,math.pi,2*math.pi);c.stroke()
    # tip
    c.move_to(420,wy);c.line_to(520,560);c.line_to(600,620);c.line_to(680,wy);c.close_path();fs(c,WHT,w=10)
    text(c,"EMI",545,720,60,(.2,.45,.95),ow=0)
    q=eo((u-.3)*1.5)
    if q>0:
        c.save();c.rectangle(0,wy,W,800*q+4);c.clip()
        c.move_to(420,wy);c.line_to(180,1060);c.line_to(240,1250);c.line_to(560,1300);c.line_to(880,1220);c.line_to(930,1000);c.line_to(680,wy);c.close_path();col(c,(.75,.9,1),.9);c.fill_preserve();col(c,INK);c.set_line_width(10);c.stroke()
        text(c,"+58 MAHINE",560,1000,86,RED,WHT,14,maxw=640);text(c,"+₹22.7 LAKH",560,1130,70,INK,WHT,10,maxw=600)
        c.restore()
def agebar(c,x0,x1,y,u,t):
    rr(c,x0,y-24,x1-x0,48,24);fs(c,WHT,w=8)
    X=lambda a:lerp(x0+20,x1-20,(a-30)/30)
    q1=eo(u*2.5);rr(c,x0+8,y-16,max(16,(X(55)-x0-8)*q1),32,16);col(c,GRN);c.fill()
    q2=eo((u-.45)*2.5)
    if q2>0:rr(c,X(55)-4,y-16,max(8,(X(59.83)-X(55)+4)*q2),32,12);col(c,RED);c.fill()
    for a in(30,55,60):
        text(c,str(a),X(a),y+62,46,INK,WHT,8)
        col(c,INK);c.set_line_width(6);c.move_to(X(a),y-30);c.line_to(X(a),y-50);c.stroke()
# ---------------- shots ----------------
def s0(c,u,p,t):
    # frame 0: the whole hook is already on screen, with movement
    bg(c,(.9,.16,.2),(.45,.03,.14),(1,.7,.45),t)
    g=cairo.RadialGradient(540,980,40,540,980,560);g.add_color_stop_rgba(0,1,.85,.35,.55);g.add_color_stop_rgba(1,1,.85,.35,0);c.set_source(g);c.paint()
    pul=1+.04*math.sin(t*9)
    text(c,"EMI SAME...",540,330,118,WHT,INK,24,rot=-.03,maxw=900)
    text(c,"₹22 LAKH",540,520,210,YEL,INK,40,pul,-.03,maxw=960)
    text(c,"ZYADA?",540,690,150,WHT,RED,30,rot=-.03)
    # house with money pouring out of the chimney
    hx,hy=560,1110
    for i in range(10):
        q=(t*.9+i/10)%1;note(c,hx+140+lerp(0,(i%2*2-1)*300,q),lerp(hy-250,hy-330,q)+260*q*q,q*5+i,.75*(1-.3*q))
    c.move_to(hx-230,hy-60);c.line_to(hx,hy-250);c.line_to(hx+230,hy-60);c.close_path();fs(c,(.95,.45,.3),w=11)
    rr(c,hx+110,hy-240,60,110,6);fs(c,(.7,.3,.25),w=9)
    rr(c,hx-190,hy-70,380,300,12);fs(c,(1,.93,.78),w=11);rr(c,hx-40,hy+80,80,150,10);fs(c,(.6,.36,.22),w=8)
    rr(c,hx-160,hy-30,90,80,8);fs(c,(.55,.8,1),w=7);rr(c,hx+70,hy-30,90,80,8);fs(c,(.55,.8,1),w=7)
    priya(c,170,1300,.82,(70,-150),(60,120),f="shock",t=t,bob=4*math.sin(t*30))
    rahul(c,900,1300,.78,(-60,-90),(60,-90),f="joy",t=t,flip=-1,bob=-8*abs(math.sin(t*7)))
def s1(c,u,p,t):
    bg(c,(.15,.55,.5),(.05,.3,.3),YEL,t)
    big_phone(c,600,860,.95,[(["Home loan EMI:","₹39,757"],[INK,(.2,.45,.95)],bk(u*5)),(["NO CHANGE"],GRN,bk((u-.3)*5))],t,tick=bk((u-.5)*4))
    priya(c,170,1300,.8,(120,-120),(60,120),f="think",t=t)
    text(c,"EMI SAME",600,330,120,WHT,INK,24,1,-.03)
def s2(c,u,p,t):
    bg(c,(.95,.75,.2),(.9,.45,.1),WHT,t)
    n=int(lerp(0,22,eo(u*1.2)));h=lerp(60,560,eo(u*1.2))
    for i in range(int(h/40)):rr(c,380+12*math.sin(i*1.7),1250-i*40,330,40,8);fs(c,(.55,.85,.55),w=6);circ(c,545+12*math.sin(i*1.7),1270-i*40,12);col(c,(.35,.65,.35));c.fill()
    text(c,f"+₹{n} LAKH",545,lerp(1200,640,eo(u*1.2))-60,130,YEL,INK,28,maxw=860)
    priya(c,160,1300,.82,(-60,-160),(60,-160),f="shock",t=t,bob=5*math.sin(t*30))
    qm(c,880,980,180*bk((u-.4)*4)+1,t)
def s3(c,u,p,t):
    pan=lerp(-160,0,eo(u*1.2));room(c,t,pan);balloons(c,t,130,pan)
    w=math.sin(t*9)
    rahul(c,470,1290,1.12,(-150,-120+30*w),(150,-120-30*w),f="joy",t=t,bob=-12*abs(w))
    priya(c,lerp(1250,880,eo(u*1.6)),1290,1.0,(-90,40),(60,120),f="smile",t=t,flip=-1)
    tag(c,470,640,bk((u-.2)*4),"RAHUL",RB);tag(c,880,700,bk((u-.6)*4),"PRIYA",PINK)
def s4(c,u,p,t):
    room(c,t,0);balloons(c,t,130)
    rahul(c,380,1290,1.12,(-60,120),(200,-110),f="joy",t=t)
    priya(c,880,1290,1.0,(-60,120),(60,120),f="joy",t=t,flip=-1)
    # nameplate stamp: "NAYA GHAR"
    stamp(c,640,700,bk((u-.25)*5),"NAYA GHAR!",RED,-.08,520,150,96)
def s5(c,u,p,t):
    # intro said over the story: the party keeps going, small ribbon only
    pan=lerp(0,-90,eo(u*.6));room(c,t,pan);balloons(c,t,130,pan);kalash(c,760+pan*.9,1250,1.0)
    w=math.sin(t*10)
    rahul(c,330,1290,1.12,(-110,-120+40*w),(110,-120-40*w),f="joy",t=t,bob=-14*abs(w))
    priya(c,940+pan*.3,1290,.95,(-90,-60-30*w),(90,-60+30*w),f="joy",t=t,flip=-1,bob=-8*abs(w))
    confetti(c,t,26,4)
    k=eo(u*4);y=lerp(150,300,k)
    rr(c,170,y-62,740,124,62);fs(c,INK,WHT,8);text(c,"DAY 4 / 90",360,y,58,YEL,ow=0);text(c,"MONEY SIMPLY TOLD",690,y,32,WHT,ow=0,maxw=360)
def s6(c,u,p,t):
    room(c,t,-90);balloons(c,t,130,-90)
    rahul(c,420,1290,1.15,(-170,-60),(170,-60),f="joy",t=t,bob=-6*abs(math.sin(t*6)))
    priya(c,880,1290,.95,(-60,120),(60,120),f="smile",t=t,flip=-1)
    stamp(c,540,540,bk((u-.1)*5),"30 SAAL, APNA GHAR!",(.15,.55,.3),-.05,860,150,74)
def s7(c,u,p,t):
    room(c,t,-90);balloons(c,t,130,-90)
    q=eo(u*3)
    rahul(c,330,1290,1.05,(-60,120),(60,120),f="joy",t=t)
    priya(c,lerp(900,760,q),1290,1.0,(-150,-60),(60,120),f="joy",t=t,flip=-1)
    # gift box + popper
    b=bk((u-.15)*4)
    if b>.02:
        c.save();c.translate(560,980);c.scale(b,b);rr(c,-90,-80,180,160,12);fs(c,PINK,w=9);col(c,YEL);c.rectangle(-16,-80,32,160);c.fill();c.rectangle(-90,-14,180,28);c.fill()
        for d in(-1,1):ell(c,d*36,-96,38,22);fs(c,YEL,w=6)
        c.restore()
    confetti(c,t+u*2,30,9)
    text(c,"BADHAI HO!",540,560,120,YEL,INK,26,bk((u-.1)*4),-.04)
def s8(c,u,p,t):
    room(c,t,-200,dim=.15)
    tv(c,560,640,1.05*bk(u*3)+.01,u,t)
    priya(c,860,1290,1.0,(-200,-200),(60,120),f="think",t=t,flip=-1)
    rahul(c,250,1290,1.0,(-60,120),(60,120),f="smile",t=t)
def s9(c,u,p,t):
    bg(c,(1,.55,.75),(.85,.3,.6),WHT,t);floor(c,(.65,.22,.45))
    priya(c,700,1290,1.35,(-170,-90),(60,120),f="think",t=t,flip=-1,bob=-8*math.sin(t*4))
    text(c,"EMI?",300,600,230*bk(u*4)+1,YEL,INK,36,1,-.08)
def s10(c,u,p,t):
    room(c,t,-120);balloons(c,t,130,-120)
    s=math.sin(t*16)*cl(1-u*1.5)
    rahul(c,540,1290,1.3,(-40,-10),(40,-10),f="joy",t=t,rot=.05*s)
    text(c,"BILKUL NAHI!",540,520,130,WHT,INK,26,bk(u*4),.04*s,maxw=920)
def s11(c,u,p,t):
    bg(c,(.2,.45,.95),(.1,.25,.65),WHT,t)
    msgs=[(["Rate revised:","8.35% se 8.85%"],[INK,RED],bk(u*4)),(["Your EMI ₹39,757","UNCHANGED"],[INK,GRN],bk((u-1.3)*4))]
    big_phone(c,620,880,.95,msgs,t,tick=bk((u-2.0)*4))
    rahul(c,170,1300,.85,(-60,120),(140,-150),f="joy",t=t)
def s12(c,u,p,t):
    room(c,t,-120,dim=.72)
    c.save();g=cairo.RadialGradient(700,900,40,700,900,520);g.add_color_stop_rgba(0,1,.95,.7,.35);g.add_color_stop_rgba(1,1,.95,.7,0);c.set_source(g);c.paint();c.restore()
    priya(c,720,1290,1.2,(-30,-170),(60,120),f="smile",t=t,flip=-1)
    text(c,"psst...",400,640,74,WHT,INK,14,bk(u*4),-.06)
    # the loan bar stretches (on "loan lamba")
    d=T(17)-T(16);q=eo((u-d)*1.6)
    y=470;x1=lerp(540,1020,q)
    if u>d-.2:
        rr(c,60,y-50,x1-60,100,50);fs(c,(.25,.75,.45) if q<.2 else (.95,.35,.3),w=10);text(c,"LOAN",(60+x1)/2,y,60,WHT,INK,10,maxw=max(60,x1-120))
        for i in range(3):col(c,WHT,.7);c.set_line_width(6);c.move_to(x1+20+i*14,y-30);c.line_to(x1+20+i*14,y+30);c.stroke()
def s13(c,u,p,t):
    room(c,t,-120);balloons(c,t,130,-120)
    rahul(c,540,1290,1.25,(-110,-150),(110,-150),f="shock",t=t,bob=4*math.sin(t*28))
    sweat(c,640,800,t,3)
    text(c,"KITNA LAMBA?",540,520,120,YEL,INK,26,bk(u*4),maxw=920)
def s14(c,u,p,t):
    bg(c,(.97,.95,.88),(.9,.86,.75))
    d=T(20)-T(19)
    grid(c,193,470,300,300 if u<d else 358,u,t)
    n=min(300,int(300*eo(u*.9))) if u<d else 300+int(58*eo((u-d)*1.2))
    text(c,"25 SAAL = 300 EMI" if u<d else f"AB: {n} EMI",540,400,70,INK if u<d else RED,WHT,12,bk(u*4))
    if u>d:
        grid(c,193,470,300,358,(u-d),t)
        text(c,"+58 EMI!",540,1160,120,RED,WHT,24,bk((u-d-.4)*4),-.05)
        text(c,"yaani 4 saal 10 mahine aur",540,1270,50,INK,WHT,10,bk((u-d-.7)*4))
def s15(c,u,p,t):
    bg(c,(.12,.5,.35),(.04,.25,.18),YEL,t)
    q=eo(u*1.2)
    rr(c,140,560,800,250,30);fs(c,WHT,w=10)
    text(c,"Pehle kul: ₹1.19 cr",540,630,56,INK,ow=0,maxw=740)
    if u>.9:text(c,"Ab kul: ₹1.42 cr",540,730,64,RED,ow=0,maxw=740)
    if u>1.9:
        stamp(c,540,990,bk((u-2.1)*5),"+₹22.7 LAKH",RED,-.07,760,190,120)
    for i in range(int(lerp(0,6,q))):
        bx=170+i*150;c.save();c.translate(bx,1230);ell(c,0,0,62,56);fs(c,(.85,.7,.35),w=8);text(c,"₹",0,4,52,INK,ow=0);c.restore()
def s16(c,u,p,t):
    bg(c,(.98,.88,.6),(.95,.7,.45));floor(c,(.75,.5,.3))
    agebar(c,120,960,500,u,t)
    text(c,"LOAN KHATAM",540,390,56,INK,WHT,10,bk(u*4))
    q=eo((u-1.2)*2)
    if q<.99:rahul(c,540,1290,1.15,(-60,120),(60,120),f="smile",t=t)
    poof(c,540,960,cl((u-1.1)*2.5),1.4)
    if q>.4:rahul(c,520,1290,1.15,(-60,120),(150,40),f="think",t=t,old=True,rot=.08)
    if q>.4:col(c,(.55,.35,.2));c.set_line_width(16);c.set_line_cap(1);c.move_to(700,1050);c.line_to(730,1290);c.stroke()
def s17(c,u,p,t):
    bg(c,(.35,.35,.5),(.15,.15,.25));floor(c,(.12,.12,.2))
    rahul(c,420,1290,1.2,(150,-130),(60,120),f="shock",t=t,old=True,bob=3*math.sin(t*30))
    b=bk(u*4)
    if b>.02:slip(c,740,700,.9*b,.08,"EMI","₹39,757",(1,.95,.8))
    text(c,"TAB BHI EMI?",540,460,116,YEL,INK,26,bk((u-.2)*4),maxw=920)
def s18(c,u,p,t):
    room(c,t,-120);balloons(c,t,130,-120)
    l=abs(math.sin(t*9))
    priya(c,700,1290,1.15,(-90,30+30*l),(90,30+30*l),f="joy",t=t,flip=-1,bob=-10*l)
    rahul(c,260,1290,1.0,(40,-150),(80,120),f="sad",t=t,rot=.05)
    text(c,"EMI WAHI DIKHTI HAI",540,520,84,WHT,INK,22,bk((u-.4)*4),maxw=920)
def s19(c,u,p,t):iceberg(c,u,t);text(c,"CHUPKE SE...",540,420,104,WHT,INK,24,bk(u*4))
def s20(c,u,p,t):
    bg(c,(1,.45,.6),(.75,.2,.6),WHT,t);phone(c,360,960,2.6,-.1);q=eo(u*1.3);x,y=lerp(380,800,q),lerp(960,650,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.6,1.6);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,w=8);c.restore()
    text(c,"DOST KO BHEJO",540,470,100,YEL,INK,24,bk(u*4))
def s21(c,u,p,t):
    room(c,t,0);balloons(c,t,130);confetti(c,t,40,2)
    w=math.sin(t*10);rahul(c,330,1290,1.05,(-90,-80+40*w),(90,-80-40*w),f="joy",t=t,bob=-14*abs(w))
    priya(c,760,1290,1.05,(-90,-80-40*w),(90,-80+40*w),f="joy",t=t,bob=-14*abs(w),flip=-1)
    text(c,"EMI SAME, LOAN LAMBA!",540,560,76,YEL,INK,20,bk(u*4),maxw=920)
SH=[(0,s0),(T(1),s1),(T(2),s2),(LN[1][1],s3),(T(4),s4),(T(5),s5),(T(8),s6),(T(9),s7),(T(10),s8),(T(12),s9),(T(13),s10),(T(14),s11),(T(16),s12),(T(18),s13),(T(19),s14),(T(21),s15),(T(23),s16),(T(25),s17),(T(26),s18),(T(27),s19),(T(29),s20),(T(30)+.5,s21)]
def hud(c,t):
    if not T(8)-.05<t<T(23)-.05 or T(19)-.05<t<T(21) or t>T(27)-.05 or T(16)-.05<t<T(18)-.05 or t<T(9):return
    k=eo((t-T(9))*3);y=lerp(130,262,k)
    rr(c,90,y-46,900,92,46);col(c,INK,.88);c.fill();text(c,"Rahul ka home loan: ₹50 lakh • 25 saal",540,y,38,WHT,ow=0,maxw=840)
    rr(c,90,y+58,900,46,23);col(c,INK,.72);c.fill();text(c,"Maan lo: rate 8.35% se 8.85%, poora 0.5% badha, loan abhi shuru hua",540,y+81,24,WHT,ow=0,maxw=860)
def caps(c,t):
    k=max([i for i,ch in enumerate(CH) if ch["w"][0][1]-.04<=t] or [0]);ch=CH[k];ws_=ch["w"]
    if t>ws_[-1][2]+.45 or t<ws_[0][1]-.25:return
    hi=YEL if ch["sp"]=="R" else (1,.6,.85)
    size=74;font(c,size);sp=22;ws=[c.text_extents(w[0]).x_advance for w in ws_];tot=sum(ws)+sp*(len(ws)-1)
    lines=[list(range(len(ws_)))]
    if tot>860:
        best=min(range(1,len(ws_)),key=lambda j:abs(sum(ws[:j])-sum(ws[j:])));lines=[lines[0][:best],lines[0][best:]]
    pop=lerp(.82,1,bk((t-ws_[0][1]+.04)*7)) if t>.2 else 1;y0=1440-(len(lines)-1)*48
    c.save();c.translate(515,1440);c.scale(pop,pop);c.translate(-515,-1440)
    for li,Lw in enumerate(lines):
        tw=sum(ws[j] for j in Lw)+sp*(len(Lw)-1);x=515-tw/2
        for j in Lw:
            act=ws_[j][1]-.03<=t and (j==len(ws_)-1 or t<ws_[j+1][1]-.03)
            text(c,ws_[j][0],x+ws[j]/2,y0+li*98,size,hi if act else WHT,INK,20,1.06 if act else 1);x+=ws[j]+sp
    c.restore()
def surf(f):
    t=f/FPS;i=max(j for j,(a,_) in enumerate(SH) if a-.034<=t or j==0);a=SH[i][0];b=SH[i+1][0] if i+1<len(SH) else D["dur"]
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);u=max(0,t-a);p=cl(u/(b-a))
    # smooth camera: slow push in plus a gentle ease-in drift at each cut (no hard zoom pop)
    z=1+.04*p+.05*(1-eo(u*4))*(i>0);dx=8*math.sin(t*.7)
    c.save();c.translate(540+dx,900);c.scale(z,z);c.translate(-540,-900);SH[i][1](c,u,p,t);c.restore()
    hud(c,t);caps(c,t)
    if i>0 and u<.06:col(c,WHT,.35*(1-u/.06));c.paint()
    return S
def raw(f):S=surf(f);S.flush();return bytes(S.get_data())
