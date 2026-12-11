from shots import *
PINK=(1,.5,.75);RB=(.2,.45,.95);HAIR=(.22,.13,.1)
def speaking(t,who):
    for sp,a,b in LN:
        if sp==who and a<=t<=b:return True
    return False
def rahul(c,x,y,s=1,*a,f="smile",t=0,**k):
    return man(c,x,y,s,*a,f=("talk" if speaking(t,"R") and f in("smile","joy","think","plain") else f),t=t,cap=RB,**k)
def priya(c,x,y,s=1,*a,f="smile",t=0,bob=0,flip=1,rot=0,**k):
    h=man(c,x,y,s,*a,f=("talk" if speaking(t,"P") and f in("smile","joy","think","plain") else f),t=t,cap=None,bob=bob,flip=flip,rot=rot,**k)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s);hy=-408+bob
    circ(c,0,hy-80,36);fs(c,HAIR,w=9)
    c.move_to(-72,hy-6);c.curve_to(-80,hy-100,80,hy-100,72,hy-6);c.curve_to(40,hy-50,-40,hy-50,-72,hy-6);c.close_path();fs(c,HAIR,w=9)
    c.save();c.translate(36,hy-96);c.move_to(0,0);c.line_to(-26,-18);c.line_to(-26,18);c.close_path();c.move_to(0,0);c.line_to(26,-18);c.line_to(26,18);c.close_path();fs(c,PINK,w=6);c.restore()
    c.restore();return h
def tapri(c,t):
    bg(c,(1,.72,.45),(.95,.5,.35))
    rr(c,410,820,260,340,16);fs(c,(.75,.45,.25),w=10);rr(c,390,780,300,80,20);fs(c,RED,w=10);text(c,"CHAI",540,820,54,WHT,ow=0)
    rr(c,440,900,200,120,14);fs(c,(.95,.85,.6),w=8)
    for i in range(2):rr(c,470+i*90,950,50,56,10);fs(c,WHT,w=6)
    for i in range(2):
        q=(t*.6+i/2)%1;col(c,WHT,.6*(1-q));circ(c,495+i*90+12*math.sin(t*3+i),940-q*110,9+q*10);c.fill()
    floor(c,(.6,.35,.25))
def cup(c,x,y):rr(c,x-26,y-40,52,56,10);fs(c,WHT,w=7)
def bubble2(c,x,y,r,k):
    if k<.02:return
    for (dx,dy,rr_) in((-r*.9,r*1.05,18),(-r*.7,r*.85,28)):circ(c,x+dx*k,y+dy*k,rr_*k);fs(c,WHT,w=7)
    c.save();c.translate(x,y);c.scale(k,k);ell(c,0,0,r,r*.72);fs(c,WHT,w=10);c.restore()
def goa(c,x,y,s,t):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);c.save();ell(c,0,0,300,210);c.clip()
    g=cairo.LinearGradient(0,-210,0,210);g.add_color_stop_rgb(0,.45,.8,1);g.add_color_stop_rgb(1,.8,.95,1);c.set_source(g);c.paint()
    circ(c,120,-90,50);fs(c,(1,.85,.3),w=0)
    col(c,(.15,.55,.85));c.rectangle(-320,10,640,90);c.fill()
    for i in range(6):
        col(c,WHT,.8);c.set_line_width(6);c.new_sub_path();c.arc(-260+i*100+20*math.sin(t*2),30,24,math.pi,2*math.pi);c.stroke()
    col(c,(1,.88,.6));c.rectangle(-320,90,640,150);c.fill()
    c.set_line_width(18);col(c,(.55,.35,.2));c.move_to(-150,140);c.curve_to(-160,40,-130,-40,-110,-90);c.stroke()
    for a in(-2.6,-2.0,-1.2,-.5,.2):
        c.move_to(-110,-90);c.curve_to(-110+70*math.cos(a),-90+70*math.sin(a)-20,-110+130*math.cos(a),-90+130*math.sin(a),-110+150*math.cos(a),-90+150*math.sin(a)+30);col(c,(.2,.65,.3));c.set_line_width(16);c.stroke()
    c.restore();ell(c,0,0,300,210);col(c,INK);c.set_line_width(10);c.stroke();text(c,"GOA!",60,150,70,YEL,INK,14,rot=-.06);c.restore()
def form(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-280,-330,560,660,20);fs(c,WHT,w=12);text(c,"ITR-U",0,-250,72,INK,ow=0)
    for i,l in enumerate(("Income","Tax","Extra tax","Refund")):text(c,l,-230,-130+i*110,44,(.3,.3,.4),ow=0,al="l");col(c,(.75,.75,.8));rr(c,40,-148+i*110,180,36,10);c.fill()
    c.restore()
def road(c,t,u):
    bg(c,(1,.85,.55),(.6,.85,1));circ(c,540,760,140);fs(c,(1,.9,.4),w=0)
    col(c,(.3,.7,.35));c.rectangle(0,860,W,1100);c.fill()
    c.move_to(480,860);c.line_to(600,860);c.line_to(980,1520);c.line_to(100,1520);c.close_path();fs(c,(.4,.4,.45),w=9)
    for i in range(5):
        q=((i/5+u*.6)%1);y=lerp(880,1500,q*q);w=lerp(6,30,q*q);col(c,WHT);c.rectangle(540-w/2,y,w,lerp(20,80,q*q));c.fill()
def tag(c,x,y,s,txt,k):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);font(c,40);e=c.text_extents(txt);rr(c,-e.x_advance/2-24,-34,e.x_advance+48,68,34);fs(c,k,WHT,6);text(c,txt,0,0,40,WHT,ow=0);c.restore()
# ---------------- shots ----------------
def h0(c,u,p,t):
    bg(c,(.95,.3,.28),(.6,.06,.18),(1,.7,.5),t)
    circ(c,540,860,360);fs(c,(1,.95,.85),w=14)
    for i in range(12):
        a=i*math.pi/6;col(c,INK);circ(c,540+325*math.cos(a),860+325*math.sin(a),11);c.fill()
    a=-math.pi/2+u*5;col(c,RED);c.set_line_width(18);c.set_line_cap(1);c.move_to(540,860);c.line_to(540+300*math.cos(a),860+300*math.sin(a));c.stroke()
    cal(c,540,860,1.0*max(.6,bk(u*4+.3)),r=-.05+.03*math.sin(t*6))
    text(c,"EK TAREEKH...",540,440,110,YEL,INK,26,max(.7,bk(u*4+.3)),maxw=900)
def h1(c,u,p,t):
    bg(c,(.1,.55,.45),(.03,.3,.28),YEL,t);floor(c,(.04,.22,.2))
    safe(c,600,880,1.15*bk(u*3)+.01,glow=.6+.3*math.sin(t*5),amt="₹30,000")
    rahul(c,190,1300,.95,(-70,-80),(80,-80),f="joy",t=t,bob=-10*abs(math.sin(t*8)))
    text(c,"REFUND",600,470,120,WHT,INK,26,bk((u-.3)*4),-.04)
def h2(c,u,p,t):
    bg(c,(.2,.2,.32),(.07,.07,.14));floor(c,(.1,.1,.16))
    safe(c,600,900,1.15,amt="₹30,000",shut=eo(u*3),chain=eo((u-.25)*3),t=t)
    padlock(c,600,lerp(-200,900,eo((u-.2)*3)),.9)
    rahul(c,190,1300,.95,(-70,-80),(80,-80),f="shock",t=t,bob=5*math.sin(t*30))
    text(c,"ATAK?",600,470,150,RED,WHT,28,bk((u-.35)*4),-.05)
def h3(c,u,p,t):
    bg(c,(.2,.65,.95),(.1,.4,.85),WHT,t);k=bk(u*3.5)
    c.save();c.translate(540,840);c.scale(k or .01,k or .01);c.translate(-540,-840)
    rr(c,250,470,580,700,40);fs(c,WHT,w=14);rr(c,250,470,580,150,40);fs(c,TEAL,w=14);text(c,"DAY",540,548,96)
    text(c,"3",540,840,340,INK,ow=0);text(c,"of 90",540,1090,84,TEAL,ow=0);c.restore()
    rahul(c,150,1330,.75,(-60,-60),(90,-60+25*math.sin(t*12)),f="joy",t=t);priya(c,930,1330,.75,(-90,-60-25*math.sin(t*12)),(60,-60),f="joy",t=t)
def h4(c,u,p,t):
    bg(c,(.95,.65,.15),(.85,.45,.1),WHT,t)
    for i,(w,kk) in enumerate((("MONEY",WHT),("SIMPLY",INK),("TOLD",WHT))):text(c,w,540,700+i*160,160,kk,INK if kk==WHT else WHT,26,bk((u-i*.12)*5))
def h5(c,u,p,t):
    tapri(c,t);w=math.sin(t*10)
    rahul(c,220,1290,1.1,(-90,-80+50*w),(90,-80-50*w),(-40+20*w,0),(40-20*w,0),f="joy",t=t,bob=-18*abs(w))
    priya(c,860,1290,1.1,(-80,60),(60,120),f="think",t=t,flip=-1)
    cup(c,880,1030);tag(c,220,560,bk(u*4),"RAHUL",RB);tag(c,860,560,bk((u-.15)*4),"PRIYA",PINK)
    qm(c,720,700,110*bk((u-.4)*4)+1,t)
def h6(c,u,p,t):
    bg(c,(.85,.92,1),(.65,.78,.95));floor(c,(.45,.55,.7))
    rahul(c,260,1290,1.1,(-60,120),(150,-60),f="joy",t=t)
    slip(c,700,640,1.0*bk(u*4)+.01,-.05,"TDS KATA","₹30,000",(1,.95,.8))
    for i in range(6):
        q=(u*1.1+i/6)%1;note(c,lerp(700,880,q),lerp(820,1150,q*q),q*4,.9*(1-q*.4))
    text(c,"SARKAR",880,1230,46,WHT,INK,12)
def h7(c,u,p,t):
    tapri(c,t);w=math.sin(t*12)
    rahul(c,200,1290,1.1,(-110,-120+30*w),(110,-120-30*w),f="joy",t=t,bob=-16*abs(w))
    goa(c,600,620,.95*bk((u-.45)*3.5)+.001,t)
    priya(c,900,1290,1.0,(-60,120),(60,120),f="smile",t=t,flip=-1)
def h8(c,u,p,t):
    bg(c,(1,.55,.75),(.8,.3,.6),WHT,t);floor(c,(.6,.2,.45))
    priya(c,700,1290,1.35,(-150,-60),(60,120),f="think",t=t,flip=-1,bob=-6*math.sin(t*4))
    text(c,"ITR?",330,700,220*bk(u*4)+1,YEL,INK,36,1,-.08)
def h9(c,u,p,t):
    bg(c,(.6,.65,.75),(.4,.45,.55));floor(c,(.3,.32,.4))
    rahul(c,540,1290,1.35,(70,-170),(80,120),f="sad",t=t,rot=.04)
    for i in range(3):
        q=(t*1.5+i/3)%1;c.save();c.translate(700+i*30,620+q*180);c.move_to(0,-26);c.curve_to(20,0,14,22,0,22);c.curve_to(-14,22,-20,0,0,-26);fs(c,(.6,.85,1),w=5);c.restore()
    text(c,"ARRE...",540,470,130,WHT,INK,26,bk(u*4))
def h10(c,u,p,t):
    bg(c,(.1,.55,.45),(.03,.3,.28),YEL,t);floor(c,(.04,.22,.2))
    safe(c,680,900,1.0,glow=.5,amt="₹30,000")
    rahul(c,230,1290,1.1,(-60,120),(170,-90),f="smile",t=t)
    text(c,"MERA HAI NA?",540,470,110,WHT,INK,24,bk((u-.4)*4),maxw=900)
def h11(c,u,p,t):
    bg(c,(.35,.8,.75),(.15,.55,.6),WHT,t);floor(c,(.08,.35,.38))
    priya(c,200,1300,1.0,(150,-60),(60,120),f="smile",t=t)
    d=T(12)-T(11)+.8;q=eo((u-d)*2);safe(c,700,930,1.0,amt="₹30,000",shut=(1-q) if u>d else 1,t=t)
    if u<d+.1:key(c,lerp(260,470,eo(u/d)),930,.7*bk((u-.1)*4)+.001,0)
    text(c,"SIRF ITR SE",540,500,120,YEL,INK,26,bk((u-d+.3)*4))
def h13(c,u,p,t):
    bg(c,(.95,.6,.3),(.85,.35,.25),WHT,t)
    cal(c,540,900,1.3*bk(u*4)+.01,"DUE DATE","",-.05,(.5,.5,.6))
    q=eo((u-.3)*4);col(c,RED);c.set_line_width(40);c.set_line_cap(1)
    if q>0:c.move_to(360,840);c.line_to(lerp(360,720,q),lerp(840,1130,q));c.stroke()
    if q>.5:c.move_to(720,840);c.line_to(lerp(720,360,(q-.5)*2),lerp(840,1130,(q-.5)*2));c.stroke()
    text(c,"GAYI!",540,470,140,WHT,INK,28,bk((u-.4)*4))
def h14(c,u,p,t):
    road(c,t,u);k=bk(u*4)
    c.save();c.translate(320,1000);c.scale(k or .01,k or .01);col(c,INK);c.rectangle(-12,0,24,300);c.fill()
    c.move_to(-230,-150);c.line_to(240,-150);c.line_to(310,-65);c.line_to(240,20);c.line_to(-230,20);c.close_path();fs(c,GRN,w=11)
    text(c,"BELATED RETURN",20,-65,54,WHT,INK,10,maxw=460);c.restore()
    priya(c,800,1300,.9,(-110,-40),(60,120),f="smile",t=t,flip=-1)
def h15(c,u,p,t):
    bg(c,(.95,.8,.4),(.9,.6,.3));floor(c,(.7,.45,.25))
    rr(c,680,900,240,390,20);fs(c,(.95,.95,1),w=10);rr(c,640,860,320,80,16);fs(c,RED,w=10);text(c,"TOLL",800,900,54,WHT,ow=0)
    c.save();c.translate(680,1120);rr(c,-560,-22,560,44,22);fs(c,WHT,w=9)
    for i in range(4):col(c,RED);c.rectangle(-520+i*130,-22,60,44);c.fill()
    c.restore();rahul(c,200,1290,.85,(-60,120),(110,-40),f="think",t=t)
    text(c,"LATE FEE",540,500,130,WHT,INK,26,bk(u*4))
    if u>.3:rr(c,140,610,800,150,40);col(c,INK,.85);c.fill();text(c,"Income ₹5 lakh tak: ₹1,000",540,660,40,WHT,ow=0,maxw=740);text(c,"Usse zyada: ₹5,000",540,715,40,YEL,ow=0,maxw=740)
def h16(c,u,p,t):
    bg(c,(.95,.3,.28),(.7,.1,.2),WHT,t);cal(c,540,930,1.5*bk(u*3)+.01,r=-.04+.02*math.sin(t*5))
    text(c,"31 DECEMBER TAK",540,500,100,YEL,INK,24,bk((u-.2)*4),maxw=900)
def h17(c,u,p,t):
    bg(c,(.25,.15,.4),(.1,.05,.2));floor(c,(.08,.05,.15))
    q=eo((u-.5)*2)
    if q>.05:cal(c,640,900,1.1,"JAN","1",0,(.5,.5,.6))
    cal(c,lerp(640,1400,q),lerp(900,1100,q*q),1.1,r=q*1.2)
    rahul(c,220,1290,1.0,(-70,110),(40,-90),f="think",t=t)
    text(c,"JANUARY?",540,470,130,YEL,INK,26,bk((u-.2)*4))
def h18(c,u,p,t):
    bg(c,(.45,.5,.6),(.25,.28,.36));floor(c,(.2,.22,.28))
    rr(c,520,600,420,690,20);fs(c,(.6,.64,.72),w=12);rr(c,610,780,240,170,16);fs(c,(1,.9,.55),w=10)
    text(c,"ITR-U",730,690,84,WHT,INK,14,bk(u*4));text(c,"Updated return",730,1180,36,INK,ow=0)
    priya(c,260,1290,1.05,(-60,120),(150,-60),f="smile",t=t)
def h19(c,u,p,t):
    bg(c,(.2,.6,.95),(.1,.35,.75),WHT,t);form(c,620,950,.9)
    q=eo(u*2);circ(c,lerp(900,700,q),lerp(500,1140,q),90);col(c,(.85,.97,1),.5);c.fill_preserve();col(c,INK);c.set_line_width(20);c.stroke()
    rahul(c,180,1300,.9,(-60,120),(140,-90),f="smile",t=t)
    text(c,"REFUND?",540,470,120,YEL,INK,26,bk((u-.2)*4))
def h20(c,u,p,t):
    bg(c,(.12,.04,.2),(.06,.02,.12))
    c.move_to(480,150);c.line_to(600,150);c.line_to(980,1400);c.line_to(100,1400);c.close_path();col(c,YEL,.22);c.fill()
    priya(c,540,1300,1.2,(-40,-150),(60,120),f="smile",t=t)
    text(c,"TWIST",540,520,200*bk((u-.3)*3)+1,YEL,INK,34,1,.05*math.sin(t*8))
    text(c,"psst...",820,760,60,WHT,INK,12,bk(u*4))
def h21(c,u,p,t):
    bg(c,(.95,.3,.28),(.6,.08,.18),WHT,t);form(c,540,1000,.95)
    col(c,RED);c.set_line_width(26);c.set_line_cap(1);q=eo((u-1.2)*4)
    if q>0:c.move_to(300,1240);c.line_to(lerp(300,800,q),lerp(1240,1100,q));c.stroke()
    stamp(c,540,580,bk((u-(T(22)-T(21)))*5),"REFUND: NAHI",RED,-.1,720,220,120)
def h23(c,u,p,t):
    tapri(c,t);rahul(c,220,1290,1.1,(-60,120),(60,120),f="shock",t=t,bob=4*math.sin(t*30))
    q=cl((u-.45)*2)
    if q<.05:goa(c,600,620,.8,t)
    poof(c,600,620,q,1.6)
    priya(c,880,1290,1.0,(-60,120),(60,120),f="sad",t=t,flip=-1)
def h24(c,u,p,t):
    bg(c,(.2,.2,.3),(.07,.07,.12));floor(c,(.1,.1,.15))
    safe(c,640,920,1.1,amt="₹30,000",shut=eo(u*3),chain=eo((u-.3)*2.5),t=t)
    w=abs(math.sin(t*12));rahul(c,200,1300,1.0,(80,-120-40*w),(120,-60+40*w),f="sad",t=t)
    text(c,"SARKARI TIJORI",540,480,104,RED,WHT,24,bk((u-.2)*4),-.03,maxw=920)
def h25(c,u,p,t):
    tapri(c,t);rahul(c,220,1290,1.1,(40,-150),(80,120),f="sad",t=t,rot=.04)
    l=abs(math.sin(t*9));priya(c,860,1290,1.1,(-80,40+30*l),(80,40+30*l),f="joy",t=t,flip=-1,bob=-10*l)
    text(c,"EK TAREEKH KA KHEL!",540,500,84,YEL,INK,22,bk((u-.3)*4),maxw=900)
def h26(c,u,p,t):
    bg(c,(1,.45,.6),(.75,.2,.6),WHT,t);phone(c,360,960,2.6,-.1);q=eo(u*1.3);x,y=lerp(380,800,q),lerp(960,650,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.6,1.6);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,w=8);c.restore()
    text(c,"DOST KO BHEJO",540,470,100,YEL,INK,24,bk(u*4))
def h27(c,u,p,t):
    bg(c,(.6,.3,.95),(.35,.1,.7),WHT,t);floor(c,(.25,.05,.5));confetti(c,t)
    w=math.sin(t*10);rahul(c,320,1290,1.05,(-90,-80+40*w),(90,-80-40*w),f="joy",t=t,bob=-14*abs(w))
    priya(c,760,1290,1.05,(-90,-80-40*w),(90,-80+40*w),f="joy",t=t,bob=-14*abs(w),flip=-1)
SH=[(0,h0),(T(1),h1),(T(2),h2),(T(3),h3),(T(4),h4),(T(5),h5),(T(6),h6),(T(7),h7),(T(8),h8),(T(9),h9),(T(10),h10),(T(11),h11),(T(13),h13),(T(14),h14),(T(15),h15),(T(16),h16),(T(17),h17),(T(18),h18),(T(19),h19),(T(20),h20),(T(21),h21),(T(23),h23),(T(24),h24),(T(25),h25),(T(26),h26),(T(27),h27)]
def hud(c,t):
    if not T(6)-.05<t<T(26):return
    k=eo((t-T(6))*3);y=lerp(120,280,k)
    lab,val,kk=("Rahul ka refund","₹30,000",YEL) if t<T(22) else ("Rahul ka refund","ATKA",(1,.45,.45))
    rr(c,90,y-56,640,112,56);col(c,INK,.88);c.fill();text(c,lab,290,y,38,(.85,.85,.95),ow=0);text(c,val,580,y,60,kk,ow=0)
    rr(c,760,y-56,180,112,30);col(c,RED,.95);c.fill();text(c,"31 DEC",850,y,42,WHT,ow=0)
    rr(c,90,y+70,850,46,23);col(c,INK,.72);c.fill();text(c,"Maan lo: Rahul ka tax zero, TDS ₹30,000 kata (FY 2025-26)",515,y+93,24,WHT,ow=0,maxw=820)
def caps(c,t):
    k=max([i for i,ch in enumerate(CH) if ch["w"][0][1]-.04<=t] or [0]);ch=CH[k];ws_=ch["w"]
    if t>ws_[-1][2]+.45 or t<ws_[0][1]-.04:return
    hi=YEL if ch["sp"]=="R" else (1,.6,.85)
    size=74;font(c,size);sp=22;ws=[c.text_extents(w[0]).x_advance for w in ws_];tot=sum(ws)+sp*(len(ws)-1)
    lines=[list(range(len(ws_)))]
    if tot>860:
        best=min(range(1,len(ws_)),key=lambda j:abs(sum(ws[:j])-sum(ws[j:])));lines=[lines[0][:best],lines[0][best:]]
    pop=lerp(.82,1,bk((t-ws_[0][1]+.04)*7));y0=1440-(len(lines)-1)*48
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
    z=1+.05*p+.10*(1-eo(u*6))*(i>0);c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);SH[i][1](c,u,p,t);c.restore()
    hud(c,t);caps(c,t)
    if i>0 and u<.07:col(c,WHT,.45*(1-u/.07));c.paint()
    return S
def raw(f):S=surf(f);S.flush();return bytes(S.get_data())
