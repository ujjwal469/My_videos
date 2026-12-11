from look import *
import json
FPS=30
D=json.load(open("work/t.json"));CH=D["chunks"];LN=D["lines"];N=round(D["dur"]*FPS)
T=lambda k:CH[k]["w"][0][1]
eo=lambda t:1-(1-cl(t))**3
def bk(t):
    t=cl(t)
    if t<=0:return .01
    t-=1;return t*t*(2.9*t+1.9)+1
lerp=lambda a,b,t:a+(b-a)*t
def speaking(t,who):
    return any(sp==who and a<=t<=b for sp,a,b in LN)
def R(c,x,y,s,k="smile",t=0,**kw):
    if speaking(t,"R") and k in("smile","explain","joy","think"):k="talk"
    return person(c,x,y,s,"R",k,t,**kw)
def P(c,x,y,s,k="smile",t=0,**kw):
    if speaking(t,"P") and k in("smile","explain","joy","think"):k="explain"
    return person(c,x,y,s,"P",k,t,**kw)
# ---------- background: bright gradient + soft shapes, new colour each shot ----------
def bgx(c,a,b,t,seed=1,shapes=True):
    grad(c,a,b)
    if shapes:
        rd=random.Random(seed)
        for i in range(7):
            x=rd.random()*W;y=200+rd.random()*1300;r=60+rd.random()*160
            circ(c,x+30*math.sin(t*.8+i),y+30*math.cos(t*.6+i),r);fill(c,(1,1,1),.07)
    glow(c,540,820,700,(1,1,1),.18)
def floor(c,k,y=1360):
    c.rectangle(0,y,W,H-y);fill(c,k);c.rectangle(0,y,W,8);fill(c,(0,0,0),.12)
def ribbon(c,y=250,k=(1,1,1)):pass
def note_stack(c,x,y,s,n=5):
    c.save();c.translate(x,y);c.scale(s,s)
    for i in range(n):rr(c,-130+i*2,-i*16,260,110,14);fs(c,(.55,.85,.55),INK,6);circ(c,i*2,55-i*16,30);fs(c,(.75,.95,.72),INK,4)
    text(c,"₹",(n-1)*2,55-(n-1)*16,44,INK,shadow=0);c.restore()
def coin(c,x,y,r=40,rot=0):
    c.save();c.translate(x,y);c.scale(max(.15,abs(math.cos(rot))),1);circ(c,0,0,r);fs(c,(1,.8,.2),INK,6);circ(c,0,0,r*.72);col(c,(.9,.6,.1));c.set_line_width(4);c.stroke()
    c.restore();text(c,"₹",x,y,r*1.0,(.75,.45,.05),shadow=0)
def passbook(c,x,y,s,amt,up=True,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    rr(c,-170,-220,340,440,26);fs(c,(.15,.35,.8),INK,9);rr(c,-140,-190,280,380,16);fs(c,WHT,INK,0)
    text(c,"PASSBOOK",0,-150,40,(.15,.35,.8),shadow=0);text(c,"Balance",0,-60,34,(.45,.45,.55),shadow=0)
    text(c,amt,0,10,62,GRN if up else RED,shadow=0,maxw=260)
    k=GRN if up else RED;c.save();c.translate(0,110)
    if not up:c.rotate(math.pi)
    c.move_to(0,-50);c.line_to(46,10);c.line_to(16,10);c.line_to(16,50);c.line_to(-16,50);c.line_to(-16,10);c.line_to(-46,10);c.close_path();fs(c,k,INK,5);c.restore()
    c.restore()
def bank(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    c.move_to(-230,-260);c.line_to(0,-380);c.line_to(230,-260);c.close_path();fs(c,(.92,.92,1),INK,9)
    text(c,"BANK",0,-300,46,(.15,.35,.8),shadow=0)
    for i in range(5):rr(c,-200+i*90,-250,40,240,6);fs(c,WHT,INK,6)
    rr(c,-250,-10,500,40,8);fs(c,(.85,.85,.95),INK,7);c.restore()
def gift(c,x,y,s,lab,wob=0):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(wob);c.scale(s,s);rr(c,-120,-100,240,200,16);fs(c,(.95,.3,.5),INK,8)
    c.rectangle(-22,-100,44,200);fill(c,YEL);c.rectangle(-120,-22,240,44);fill(c,YEL);rr(c,-120,-100,240,200,16);col(c,INK);c.set_line_width(8);c.stroke()
    for d in(-1,1):ell(c,d*44,-124,46,26);fs(c,YEL,INK,6)
    c.restore();pill(c,x,y+s*150,lab,40,GRN)
ITEMS=[("DOODH",(.9,.95,1)),("ATTA",(1,.9,.6)),("PYAAZ",(.85,.5,.75)),("TEL",(1,.85,.3)),("DAAL",(1,.7,.35)),("CHAI",(.65,.4,.25))]
def item(c,x,y,i,s=1,a=1):
    nm,k=ITEMS[i%6];c.save();c.translate(x,y);c.scale(s,s)
    if i%3==0:rr(c,-42,-110,84,110,14)
    elif i%3==1:rr(c,-55,-90,110,90,20)
    else:ell(c,0,-50,52,48)
    col(c,k,a);c.fill_preserve();col(c,INK,a);c.set_line_width(6);c.stroke()
    text(c,nm,0,-48,24,(INK[0],INK[1],INK[2]),shadow=0,maxw=90);c.restore()
def cart(c,x,y,s,n=6,fade=None,tag=None,tagk=WHT,tagrot=0,tags=1):
    c.save();c.translate(x,y);c.scale(s,s)
    for i in range(n):
        a=1 if fade is None or i<fade[0] else fade[1]
        item(c,-150+(i%3)*150,-160-(i//3)*80,i,1,a)
    c.move_to(-260,-170);c.line_to(240,-170);c.line_to(200,40);c.line_to(-220,40);c.close_path();fs(c,(.85,.9,.95),INK,9)
    for i in range(1,5):col(c,INK,.35);c.set_line_width(5);c.move_to(-240+i*95,-160);c.line_to(-210+i*85,30);c.stroke()
    col(c,INK);c.set_line_width(12);c.move_to(240,-170);c.line_to(300,-260);c.line_to(360,-260);c.stroke()
    for d in(-150,150):circ(c,d,85,34);fs(c,INK,WHT,6)
    c.restore()
    if tag:pricetag(c,x+s*230,y-s*330,tags,tag,tagk,tagrot)
def pricetag(c,x,y,s,txt,k=WHT,rot=0):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.move_to(-170,-70);c.line_to(170,-70);c.line_to(220,0);c.line_to(170,70);c.line_to(-170,70);c.close_path();fs(c,k,INK,8)
    circ(c,170,0,12);fs(c,WHT,INK,5);text(c,txt,-10,0,64,INK if k!=RED else WHT,shadow=0,maxw=320);c.restore()
def arrow_up(c,x,y,s,k):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,-60);c.line_to(50,0);c.line_to(18,0);c.line_to(18,60);c.line_to(-18,60);c.line_to(-18,0);c.line_to(-50,0);c.close_path();fs(c,k,INK,5);c.restore()
def bubble(c,x,y,w,h,tx,ty,s=1):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);c.translate(-x,-y)
    for (dx,dy,r) in((0,0,0),):pass
    circ(c,tx,ty,14);fs(c,WHT,INK,5);circ(c,(tx+x)/2,(ty+y+h/2)/2,22);fs(c,WHT,INK,6)
    ell(c,x,y,w/2,h/2);fs(c,WHT,INK,8);c.restore()
def confetti(c,t,n=40,seed=1):
    rd=random.Random(seed)
    for i in range(n):
        x=(rd.random()*W+math.sin(t*2+i)*40)%W;y=(rd.random()*1500+t*(260+rd.random()*200))%1500+200
        c.save();c.translate(x,y);c.rotate(t*3+i);col(c,[YEL,RED,BLU,GRN,PINK,WHT][i%6]);c.rectangle(-12,-6,24,12);c.fill();c.restore()
def assume(c):
    rr(c,90,226,900,54,27);fill(c,(0,0,0),.4);text(c,"Maan lo: savings par 2.5% byaaj, mehengai lagbhag 6% (Oct 2026: 6.09%)",540,253,24,WHT,shadow=0,maxw=860)
# ---------------- shots ----------------
def s_hook(c,u,t):
    bgx(c,(1,.35,.45),(.75,.1,.35),t,1)
    pul=1+.03*math.sin(t*8)
    text(c,"PAISA BADHA...",540,330,120,WHT,ow=0,maxw=960)
    text(c,"PHIR BHI",540,470,100,YEL,maxw=960)
    text(c,"GHAATA?!",540,610,170,YEL,ow=14,o=RED,maxw=980,rot=-.03)
    passbook(c,800,1000,.95,"₹1,02,500",True,.1+.03*math.sin(t*3))
    R(c,330,1380,1.05,"shock",t,hl=(-120,-150),hr=(150,-120),bob=6*math.sin(t*25))
    arrow_up(c,960,760,.8*pul,GRN)
def s_ghaata(c,u,t):
    bgx(c,(.25,.08,.2),(.08,.02,.1),t,2)
    # falling red graph
    pts=[(120,700),(320,640),(520,760),(720,820),(960,1060)];q=eo(u*1.5)
    col(c,RED);c.set_line_width(18);c.set_line_cap(1);c.move_to(*pts[0])
    for i in range(1,5):
        f=cl(q*4-(i-1))
        if f<=0:break
        a=pts[i-1];b=pts[i];c.line_to(lerp(a[0],b[0],f),lerp(a[1],b[1],f))
    c.stroke()
    text(c,"GHAATA?!",540,420,150,RED,ow=14,o=WHT,maxw=960,rot=.04*math.sin(t*20)*cl(1-u*2))
    R(c,540,1380,1.2,"shock",t,hl=(-150,-160),hr=(150,-160),bob=8*math.sin(t*30))
def s_ekLakh(c,u,t):
    bgx(c,(.2,.75,.7),(.05,.45,.5),t,3);floor(c,(.04,.35,.38))
    bank(c,700,1100,1.0)
    note_stack(c,700,900,1.2*bk(u*3)+.01,6)
    text(c,"₹1,00,000",700,620,96,YEL,maxw=600,ow=0)
    R(c,240,1380,1.0,"joy",t,hl=(-90,140),hr=(170,-80))
def s_badha(c,u,t):
    bgx(c,(.25,.8,.45),(.05,.5,.3),t,4);floor(c,(.03,.4,.22))
    n=int(lerp(100000,102500,eo(u*1.2)))
    s=f"₹{n:,}";s="₹1,"+f"{n-100000:05,}".replace(",","").rjust(5,"0")[:2]+","+f"{n-100000:05d}"[2:] if False else "₹"+("1,"+f"{(n-100000)//1000:02d},{(n-100000)%1000:03d}")
    text(c,s,540,420,130,WHT,maxw=960)
    pill(c,540,560,"+₹2,500 byaaj",52,(.1,.55,.25))
    for i in range(8):
        q=cl(u*2-i*.12)
        if q>0:coin(c,380+i*60,lerp(680,1240-(i%3)*30,eo(q)),44,t*6+i)
    R(c,250,1380,1.0,"joy",t,hl=(-150,-150),hr=(150,-150),bob=-10*abs(math.sin(t*7)))
def market(c,t,pan=0):
    bgx(c,(1,.85,.35),(1,.6,.25),t,5,False)
    for r in range(3):
        y=430+r*230;rr(c,60+pan,y+150,960,22,8);fs(c,(.6,.36,.22),INK,6)
        for i in range(6):item(c,140+i*160+pan,y+150,i+r,0.9)
    rr(c,0,290,W,90,0);fill(c,RED);text(c,"KIRANA STORE",540,335,52,WHT,shadow=0)
    floor(c,(.92,.75,.5))
def s_intro(c,u,t):
    pan=lerp(0,-60,u/3.3);market(c,t,pan)
    w=math.sin(t*9)
    R(c,lerp(150,330,eo(u)),1380,1.0,"joy",t,hl=(-110,-60+40*w),hr=(110,-60-40*w),fl=(-40+30*w,0),fr=(40-30*w,0))
    P(c,lerp(1000,780,eo(u)),1380,.95,"smile",t,hl=(-90,140),hr=(90,140),flip=-1,fl=(-40-30*w,0),fr=(40+30*w,0))
    k=eo(u*4);y=lerp(150,230,k);rr(c,190,y-50,700,100,50);fs(c,INK,WHT,6);text(c,"DAY 4 / 90",370,y,46,YEL,shadow=0);text(c,"MONEY SIMPLY TOLD",680,y,28,WHT,shadow=0,maxw=360)
def s_byaaj(c,u,t):
    bgx(c,(.35,.55,1),(.15,.3,.8),t,6);floor(c,(.1,.22,.6));assume(c)
    bank(c,760,1040,.8)
    q=eo((u-.3)*1.5);gift(c,lerp(700,520,q),lerp(820,860,q),.8*bk(u*3)+.01,"BYAAJ +₹2,500",.08*math.sin(t*6))
    P(c,190,1380,.95,"explain",t,hl=(150,-150),hr=(80,140))
    text(c,"BYAAJ = BANK KA INAAM",540,400,64,WHT,maxw=960)
def s_cart(c,u,t):
    bgx(c,(.3,.85,.6),(.1,.6,.45),t,7);floor(c,(.06,.45,.32));assume(c)
    pill(c,540,370,"PICHHLE SAAL",48,INK)
    cart(c,600,1180,1.0,6,tag="₹1,00,000",tagk=WHT,tags=bk((u-.8)*4))
    P(c,170,1380,.9,"explain",t,hl=(170,-110),hr=(80,140))
def s_sure(c,u,t):
    bgx(c,(.65,.4,1),(.4,.15,.8),t,8);floor(c,(.3,.1,.6));assume(c)
    R(c,300,1380,1.1,"smug",t,hl=(-90,140),hr=(90,140) if False else (60,-200))
    s=bk(u*3);bubble(c,720,700,520,420,430,1000,s)
    if s>.5:cart(c,720,820,.55,6);pricetag(c,720,640,.62,"₹1,00,000?",WHT)
def s_flip(c,u,t):
    bgx(c,(1,.3,.25),(.7,.05,.15),t,9);floor(c,(.5,.05,.1));assume(c)
    cart(c,560,1180,.95,6)
    q=cl((u-.55)*5)
    if q<.5:pricetag(c,760,800,1.1*max(.02,1-q*2),"₹1,00,000",WHT,-.06)
    else:pricetag(c,760,800,1.25*bk((q-.5)*2),"₹1,06,000",RED,-.06+.03*math.sin(t*12))
    text(c,"NAHI!",540,420,140,WHT,maxw=960)
    if q>.5:pill(c,760,650,"+₹6,000",48,INK)
def s_mehengai(c,u,t):
    bgx(c,(1,.6,.2),(.95,.35,.1),t,10);floor(c,(.75,.25,.05));assume(c)
    text(c,"MEHENGAI",540,390,130,WHT,maxw=960)
    pill(c,540,520,"= cheezon ke daam badhna",44,INK)
    for i in range(3):
        x=220+i*320;item(c,x,1100,i*2,1.6)
        q=eo(cl(u*1.5-i*.25));pricetag(c,x,lerp(1000,760,q),.55,["₹30","₹40","₹55"][i]if q<.5 else ["₹32","₹43","₹58"][i],WHT if q<.5 else YEL,.05)
        if q>.3:arrow_up(c,x+130,lerp(980,800,q),.5,RED)
def s_race1(c,u,t,phase=0):
    bgx(c,(.12,.15,.4),(.04,.05,.18),t,11);assume(c)
    text(c,"SAAL BHAR MEIN",540,360,60,WHT,maxw=960)
    g=eo(cl(u*1.5)) if phase==0 else 1;r=0 if phase==0 else eo(cl(u*1.3))
    mx=820
    text(c,"Paisa badha",110,520,46,WHT,al="l");rr(c,110,560,860,90,45);fill(c,(1,1,1),.12);rr(c,110,560,max(90,mx*g*2500/6000),90,45);fill(c,GRN)
    text(c,"+₹2,500",140+max(90,mx*g*2500/6000)-60,605,44,WHT,al="r",shadow=0)
    if phase:
        text(c,"Daam badhe",110,740,46,WHT,al="l");rr(c,110,780,860,90,45);fill(c,(1,1,1),.12);rr(c,110,780,max(90,mx*r),90,45);fill(c,RED)
        text(c,"+₹6,000",110+max(90,mx*r)-30,825,44,WHT,al="r",shadow=0)
    R(c,300,1440,.78,"shock" if phase else "smile",t,hl=(-120,-140),hr=(120,-140) if phase else (90,140))
    coin(c,780,1180,60,t*4)
def s_race2(c,u,t):s_race1(c,u,t,1)
def s_peeche(c,u,t):
    bgx(c,(1,.45,.7),(.8,.15,.5),t,12);floor(c,(.6,.1,.4));assume(c)
    cart(c,620,1150,.9,6,fade=(4,cl(1-u*1.5)*.85+.15))
    text(c,"-₹3,500",620,460,150,WHT,ow=12,o=RED,maxw=900)
    pill(c,620,610,"utna saaman nahi aata",42,INK)
    P(c,170,1380,.9,"laugh" if u<1.2 else "explain",t,hl=(-80,60),hr=(80,60))
def s_seekh(c,u,t):
    bgx(c,(.2,.8,.75),(.05,.5,.55),t,13)
    rr(c,90,300,900,130,40);fs(c,YEL,INK,8);text(c,"AAJ KI SEEKH",540,365,70,INK,shadow=0)
    # seesaw: byaaj vs mehengai
    tilt=-.18*eo(u*1.2);c.save();c.translate(540,900);c.rotate(tilt)
    rr(c,-400,-14,800,28,14);fs(c,(.6,.36,.22),INK,6)
    rr(c,-390,-170,220,150,20);fs(c,GRN,INK,7);text(c,"BYAAJ",-280,-120,36,WHT,shadow=0);text(c,"+₹2,500",-280,-65,40,WHT,shadow=0)
    rr(c,170,-200,220,180,20);fs(c,RED,INK,7);text(c,"MEHENGAI",280,-140,32,WHT,shadow=0,maxw=200);text(c,"+₹6,000",280,-80,40,WHT,shadow=0)
    c.restore();c.move_to(540,910);c.line_to(490,1010);c.line_to(590,1010);c.close_path();fs(c,INK,WHT,4)
    rr(c,90,1080,900,190,30);fill(c,(1,1,1),.92);text(c,"Byaaj mehengai se kam ho,",540,1135,44,INK,shadow=0,maxw=860);text(c,"to paisa badhkar bhi ghatta hai",540,1210,44,RED,shadow=0,maxw=860)
def s_share(c,u,t):
    bgx(c,(.6,.35,1),(.35,.1,.75),t,14)
    c.save();c.translate(380,900);c.rotate(-.1);c.scale(2.2,2.2);rr(c,-60,-115,120,230,20);fs(c,INK,WHT,6);rr(c,-48,-96,96,180,10);fill(c,(.35,.75,1));c.restore()
    q=eo(u*1.3);x,y=lerp(400,820,q),lerp(900,560,q)
    c.save();c.translate(x,y);c.rotate(-.5);c.scale(1.6,1.6);c.move_to(-70,-50);c.line_to(80,0);c.line_to(-70,50);c.line_to(-40,0);c.close_path();fs(c,WHT,INK,7);c.restore()
    text(c,"DOST KO BHEJO",540,420,100,YEL,maxw=960)
    P(c,860,1380,.85,"joy",t,hl=(-90,-140),hr=(90,-140),flip=-1)
def s_end(c,u,t):
    bgx(c,(1,.75,.3),(1,.45,.35),t,15);floor(c,(.8,.35,.25));confetti(c,t,36,3)
    w=math.sin(t*10)
    R(c,330,1380,1.0,"joy",t,hl=(-110,-90+40*w),hr=(110,-90-40*w),bob=-12*abs(w))
    P(c,760,1380,1.0,"joy",t,hl=(-110,-90-40*w),hr=(110,-90+40*w),bob=-12*abs(w),flip=-1)
    text(c,"PAISA BADHE,",540,400,90,WHT,maxw=960);text(c,"PAR DAAM SE ZYADA?",540,510,80,YEL,maxw=960)
SH=[(0,s_hook),(T(1),s_ghaata),(T(2),s_ekLakh),(T(3),s_badha),(T(4),s_intro),(T(7),s_byaaj),(T(8),s_cart),(T(10),s_sure),(T(11),s_flip),(T(12),s_mehengai),(T(14),s_race1),(T(15),s_race2),(T(16),s_peeche),(T(17),s_seekh),(T(19),s_share),(T(20)+.7,s_end)]
def caps(c,t):
    k=max([i for i,ch in enumerate(CH) if ch["w"][0][1]-.04<=t] or [0]);ch=CH[k];ws_=ch["w"]
    if t>ws_[-1][2]+.45 or t<ws_[0][1]-.25:return
    hi=YEL if ch["sp"]=="R" else (1,.6,.85)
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
    z=1+.025*min(u,3)+.05*(1-eo(u*5))*(i>0)
    c.save();c.translate(540,900);c.scale(z,z);c.translate(-540,-900);SH[i][1](c,u,t);c.restore()
    caps(c,t)
    if i>0 and u<.05:col(c,WHT,.3*(1-u/.05));c.paint()
    return S
def raw(f):S=surf(f);S.flush();return bytes(S.get_data())
