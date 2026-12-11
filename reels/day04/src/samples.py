from look import *
def cap(c,words,act,k):
    size=64;font(c,size);sp=22;ws=[c.text_extents(w).x_advance for w in words];tw=sum(ws)+sp*(len(words)-1);x=540-tw/2
    for i,w in enumerate(words):
        text(c,w,x+ws[i]/2,1500,size,k if i==act else WHT,shadow=0,ow=18);x+=ws[i]+sp
def phone(c,x,y,s,r,lines):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s)
    rr(c,-110,-200,220,400,34);fs(c,INK,WHT,10);rr(c,-94,-178,188,356,20);fill(c,(.95,.97,1))
    rr(c,-94,-178,188,60,20);fill(c,BLU);c.rectangle(-94,-140,188,22);fill(c,BLU);text(c,"BANK",0,-150,30,WHT,shadow=0)
    for i,(t_,k,sz) in enumerate(lines):text(c,t_,0,-70+i*62,sz,k,shadow=0,maxw=170)
    c.restore()
def f1(c):
    grad(c,(.1,.12,.32),(.04,.04,.14));glow(c,540,980,700,(.35,.5,1),.45);glow(c,540,420,500,(1,.75,.3),.18)
    rd=random.Random(2)
    for i in range(12):
        x=rd.random()*1080;y=520+rd.random()*800;s=40+rd.random()*50;font(c,s);c.move_to(x,y);c.text_path("₹");col(c,(1,.85,.4),.10);c.fill()
    text(c,"Har mahine ₹39,757...",540,300,74,YEL,maxw=960)
    text(c,"LOAN KAM",540,430,150,WHT,maxw=960)
    text(c,"KYUN NAHI HUA?",540,570,118,WHT,maxw=980)
    person(c,470,1390,1.12,"R","worry",.3,hl=(-120,120),hr=(150,-130),look=(1,-1))
    phone(c,790,1010,.95,.12,[("EMI PAID",GRN,40),("₹39,757",INK,46),("Loan baaki:",(.45,.45,.55),30),("₹49,97,118",RED,40)])
    cap(c,["Phir","bhi","loan","kam","kyun","nahi?"],3,YEL);vignette(c,.35)
def f2(c):
    grad(c,(1,.95,.86),(.98,.84,.68));glow(c,620,900,600,(1,1,1),.6)
    c.rectangle(0,1340,W,H);fill(c,(.93,.74,.55));c.rectangle(0,1334,W,10);fill(c,(.75,.52,.35))
    text(c,"₹39,757 ki EMI mein",540,300,70,INK,shadow=0,maxw=960)
    text(c,"kiska kitna hissa?",540,395,70,(.55,.4,.3),shadow=0,maxw=960)
    cx,cy,R=640,820,270
    ell(c,cx+10,cy+22,R+16,R+12);fill(c,(0,0,0),.15)
    circ(c,cx,cy,R+18);fs(c,WHT,INK,8)
    a0=-math.pi/2;a1=a0+2*math.pi*.927
    c.move_to(cx,cy);c.arc(cx,cy,R,a0,a1);c.close_path();fs(c,RED,INK,8)
    c.move_to(cx,cy);c.arc(cx,cy,R,a1,a0+2*math.pi);c.close_path();fs(c,GRN,INK,8)
    text(c,"BYAAJ",cx-30,cy-30,74,WHT,ow=0)
    text(c,"₹36,875",cx-30,cy+50,70,WHT)
    # small slice label
    c.set_line_width(6);col(c,INK);c.move_to(cx-40,cy-R+20);c.curve_to(cx-90,cy-R-40,cx-160,cy-R-50,cx-210,cy-R-50);c.stroke()
    pill(c,cx-330,cy-R-50,"LOAN KAM: ₹2,882",40,GRN)
    person(c,190,1340,1.0,"P","explain",.3,hl=(130,-200),hr=(80,140),look=(1,0))
    cap(c,["Byaaj","bada","tukda","kha","gaya!"],1,(1,.55,.85))
def bar(c,y,lab,val,frac,k,anim=1):
    text(c,lab,110,y-62,44,INK,al="l",shadow=0)
    rr(c,110,y-30,860,64,32);fill(c,(1,1,1),.9);rr(c,110,y-30,860*frac,64,32);fill(c,k)
    text(c,val,110+860*frac-20,y+2,40,WHT,al="r",shadow=0)
def f3(c):
    grad(c,(.1,.55,.55),(.03,.28,.3));glow(c,540,700,600,(1,1,.8),.25)
    text(c,"EMI WAHI...",540,300,96,WHT,maxw=960)
    text(c,"LOAN DHEEMA!",540,420,128,YEL,maxw=980)
    rr(c,70,500,940,320,40);fill(c,(1,1,1),.16)
    text(c,"Har mahine loan kitna ghatta hai",540,550,38,WHT,shadow=0)
    bar(c,660,"Pehle","₹4,965",1.0,GRN)
    bar(c,780,"Ab","₹2,882",.58,RED)
    person(c,540,1410,.95,"R","shock",.3,hl=(-150,-150),hr=(150,-150),look=(0,-1))
    for d in(-1,1):
        for i in range(3):
            a=-math.pi/2+d*(.9+i*.3);col(c,WHT);c.set_line_width(9);c.set_line_cap(1);c.move_to(540+150*math.cos(a),950+150*math.sin(a));c.line_to(540+200*math.cos(a),950+195*math.sin(a));c.stroke()
    cap(c,["Isliye","358","EMI!"],1,YEL);vignette(c,.3)
from PIL import Image
ims=[]
for n,f in(("1",f1),("2",f2),("3",f3)):
    S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(S);f(c);S.write_to_png(f"sample{n}.png");ims.append(Image.open(f"sample{n}.png").convert("RGB"))
p=Image.new("RGB",(1620+40,960),"white")
for i,im in enumerate(ims):p.paste(im.resize((540,960)),(i*560,0))
p.save("samples_v2.png")
