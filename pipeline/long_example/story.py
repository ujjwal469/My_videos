from eng import *
from stick import draw_stick
CAPS=open("work/captions.txt",encoding="utf-8").read().strip().split("\n"); LW=json.load(open("work/linewords.json"))
_w=wave.open("work/vo.wav"); N=int(_w.getnframes()/_w.getframerate()*30); _w.close()
NL=len(CAPS)
Ls=[max(0,int(round(w[0][1]*30))-2) for w in LW]+[N]
def L(i): return Ls[i]
def D(i,n=0):                      # nth word of line i
    return int(LW[i][n][1]*30)-2
def V(i,s,k=0):                    # frame where word containing s is spoken in line i
    m=[w for w in LW[i] if s.lower() in w[0].lower()]; assert len(m)>k,(i,s,CAPS[i]); return int(m[k][1]*30)-2
def st(c,x,who,pose="stand",expr="smile",f=0,s=1.3,flip=False,talk=False,look=0,y=FL,walk=False):
    return draw_stick(c,x,y,s,who,pose,expr,f,talk,flip,look,walkf=f if walk else None)
def old(c,x,pose,expr,f,s=1.3,k=1,flip=False):
    j=st(c,x,"rahul",pose,expr,f,s,flip); hx,hy=j["head"]
    c.poly([(hx-26*s,hy+20*s),(hx+26*s,hy+20*s),(hx+14*s,hy+(22+40*k)*s),(hx,hy+(22+54*k)*s),(hx-14*s,hy+(22+40*k)*s)],(235,235,240))
    for d in(-1,1): c.ell(hx+d*33*s,hy-6*s,8*s,15*s,(235,235,240))
    c.arc(hx+2*s,hy+16*s,9*s,6*s,200,340,DK,4*s)
    return j
def floor(c,col=(255,255,255,26)): c.rrect(-200,FL,W+200,FL+8,0,col)
def parts(c,f,col=(255,255,255,30),n=18):
    for i in range(n):
        x=(i*137+f*(.7+(i%3)*.4))%(W+80)-40; y=60+(i*211)%780+12*math.sin(f*.05+i); c.ell(x,y,4+(i%3)*2,4+(i%3)*2,col)
def rays(c,x,y,f,col=(255,220,120,24),n=10,r=1300):
    for i in range(n):
        a=f*.006+i*2*math.pi/n; c.poly([(x,y),(x+r*math.cos(a),y+r*math.sin(a)),(x+r*math.cos(a+.28),y+r*math.sin(a+.28))],col)
def city(c,f,col=(255,255,255,16)):
    for i in range(14):
        h=160+(i*97)%260; x=i*150-40; c.rrect(x,FL-h,x+120,FL,4,col)
        for j in range(int(h//70)): 
            if (i*7+j*3)%4: c.rrect(x+24,FL-h+24+j*70,x+46,FL-h+48+j*70,3,(255,220,140,40)); c.rrect(x+72,FL-h+24+j*70,x+94,FL-h+48+j*70,3,(255,220,140,40))
def spot(c,x,y,w=300): c.poly([(x-60,-40),(x+60,-40),(x+w,y),(x-w,y)],(255,240,190,26)); c.ell(x,y,w,30,(255,240,190,30))
def step(c,n,s,f,f0):
    pill(c,f"Kadam {n}",230,120,44,GOLD,INK,f,f0,"left"); T(c,s,960,150,74,CREAM,f,f0+6,"drop",maxw=1000)

# ---------------- HOOK
def s0(c,f):
    floor(c); city(c,f)
    a,b=L(0),L(1); x=lerp(-60,420,P(f,0,34)); st(c,x,"rahul","pay" if f>30 else "stand","smile",f,1.5,walk=f<30)
    bank(c,1480,FL,1.35)
    for i in range(14):
        t=(f-20-i*6)/22
        if 0<t<1: coin(c,lerp(x+150,1480,t),lerp(590,600,t)-190*math.sin(t*math.pi),34)
    v=cnt(f,10,V(0,"चुकाए"),0,27000,100); T(c,rup(v),960,180,150,GOLD,f,2,"zoom"); T(c,"1 saal mein chukaye",960,310,58,CREAM,f,V(0,"साल"),"up")
def s1(c,f):
    floor(c); st(c,360,"rahul","headhold" if f>=V(1,"नौ") else "shrug","shock" if f>=V(1,"नौ") else "confused",f,1.6)
    t=P(f,V(1,"घटा"),18); h0=560; h=h0*(1-.18*t); rr(c,900,FL-h0,1160,FL,16,(255,255,255,24),(255,255,255),3)
    rr(c,900,FL-h,1160,FL,16,RED); X(c,"UDHAAR",1030,FL-h/2,50,CREAM)
    if f>=V(1,"नौ"): 
        T(c,"sirf ₹9,000",1560,360,92,GOLD,f,V(1,"नौ"),"stamp"); T(c,"ghata",1560,470,70,CREAM,f,V(1,"नौ")+4,"up"); arrow(c,1300,345,1185,FL-h0+50,GOLD,12,P(f,V(1,"नौ")+6))
    T(c,"Udhaar kitna ghata?",960,150,84,CREAM,f,L(1),"left")
def s2(c,f):
    spot(c,960,FL,430); floor(c)
    for i in range(16):
        t=((f-L(2))*.018+i/16)%1; note(c,960+(1 if i%2 else -1)*(640+(i%4)*70)+40*math.sin(i+f*.05),760-800*t,.8*(1-t*.6),i+f*.04,(150,200,150))
    T(c,"₹18,000",960,300,220,GOLD,f,L(2),"zoom"); T(c,"KAHAAN GAYE?",960,480,110,RED,f,V(2,"कहाँ"),"stamp")
    st(c,960,"rahul","shrug","confused",f,1.0)
# ---------------- INTRO
def s3(c,f):
    rays(c,560,420,f); floor(c)
    for i in range(12):
        a=f*.03+i*math.pi/6; coin(c,560+380*math.cos(a),560+190*math.sin(a),28)
    st(c,560,"aman","wave" if f<V(3,"देख") else "thumb","happy" if f>V(3,"told") else "smile",f,1.75,talk=f<V(3,"told")+10)
    T(c,"Main Aman",1320,230,72,CREAM,f,L(3),"right")
    for i,(s,k) in enumerate((("MONEY","money"),("SIMPLY","simply"),("TOLD","told"))): T(c,s,1320,380+i*150,140,GOLD if i!=1 else CREAM,f,V(3,k),("drop","left","stamp")[i])
def s4(c,f):
    spot(c,1230,FL-40,520); floor(c); j=st(c,360,"aman","point","smile",f,1.5,talk=True)
    e=ent("right",f,L(4),14); folder(c,1200+e[0],470,1.35,"CASE FILE","Minimum Due")
    if f>=V(4,"minimum"): web(c,1200,480,320,P(f,V(4,"minimum"),30))
    stamp(c,"RAAZ?",1390,680,96,RED,f,V(4,"राज़"),12)
    T(c,"Credit Card Minimum Due",1010,90,76,GOLD,f,V(4,"credit"),"drop")
def s5(c,f):
    floor(c); rays(c,1200,500,f,(140,190,255,16))
    c.poly([(930,330),(1490,330),(1450,FL),(970,FL)],(58,88,150),DK,6); 
    e=P(f,V(5,"credit"),16); card(c,1210,400-150*e,1.5,-.12+.03*math.sin(f*.12))
    c.poly([(970,440),(1450,440),(1425,760),(1210,FL-10),(995,760)],(74,108,176),DK,6)
    for i in range(16): c.line([(990+i*28,466),(1004+i*28,466)],GOLD,6)
    st(c,420,"aman","point","smile",f,1.5,talk=True)
    T(c,"Aapki jeb mein bhi?",500,150,80,CREAM,f,L(5),"left"); T(c,"Ye case aapka bhi!",1210,620,44,GOLD,f,V(5,"case"),"pop")
def s6(c,f):
    floor(c); city(c,f)
    for i in range(16): y=((f*7+i*173)%940)-130; card(c,(i*263)%1900,y,.42,i+f*.03,[BLUE,PINK,TEAL,PURP][i%4])
    b=box(c,960,430,1300,430,(16,28,52),f,L(6),"zoom",GOLD)
    if b[2]<1.3:
        T(c,"October 2026 mein credit card kharcha",960,300,56,CREAM,f,L(6)+8,"left"); v=2.5*P(f,V(6,"लगभग"),30); T(c,f"₹{v:.1f} lakh crore" if f>=V(6,"लगभग") else "₹ ? ? ?",960,440,150,GOLD,f,L(6)+12); T(c,"lagbhag (RBI data)",960,570,46,GREY,f,V(6,"लगभग"),"up")
def s7(c,f):
    floor(c); city(c,f); house(c,1280,FL,1.9)
    for i in range(9):
        t=((f-L(7))/40-i*.22)
        if 0<t<1: envelope(c,lerp(1000+i*110,1280,t),lerp(230,740,t),.9-.3*t,PAPER,.3*math.sin(i+f*.1))
    st(c,520,"rahul","headhold" if f>V(7,"घर") else "stand","worried",f,1.35,look=-1); T(c,"Festival ke bill, ab ghar pe!",960,130,84,GOLD,f,V(7,"bill"),"drop")
# ---------------- EXPLAIN
def s8(c,f):
    rays(c,960,400,f,(180,160,255,18)); floor(c); st(c,960,"aman","think","confused",f,1.7,talk=f<V(8,"सवाल")+14)
    for i,x in enumerate((330,1590)): T(c,"?",x,420+30*math.sin(f*.12+i*2),360,(GOLD,TEAL)[i],f,L(8)+i*8,("left","right")[i])
    T(c,"1 simple sawaal",960,130,90,CREAM,f,V(8,"simple"),"drop")
def s9(c,f):
    floor(c); rays(c,960,300,f,(180,160,255,16)); T(c,"Paisa kiska?",960,120,96,GOLD,f,V(9,"पैसा"),"stamp")
    sx=abs(math.cos(f*.06)); card(c,960,340,1.1+.05*math.sin(f*.2),.1*math.sin(f*.08))
    no,yes=V(10,"नहीं"),V(10,"Bank")
    b=box(c,430,540,480,420,(60,50,110),f,L(9),"left"); 
    if b: st(c,b[0],"rahul","shrug" if f>=no else "cheer","sad" if f>=no else "smile",f,.95,y=700); X(c,"AAPKA?",b[0],382,56,CREAM)
    b=box(c,1490,540,480,420,(60,50,110) if f<yes else (20,100,90),f,L(9)+10,"right",GOLD if f>=yes else DK)
    if b: bank(c,b[0],700,.8); X(c,"BANK KA?",b[0],382,56,CREAM)
    if f>=no: cross(c,690,330,1.4*pop(f,no))
    if f>=yes: tick(c,1750,330,1.4*pop(f,yes))
def s11(c,f):
    floor(c); e=L(11); st(c,300,"priya","pay","smile",f,1.35); shop(c,960,FL,1.3); bank(c,1620,FL,1.1)
    t=IO(f,e+6,30); bag(c,lerp(960,460,t),700-120*math.sin(t*math.pi),.9) if t>0 else 0
    k=V(11,"bank")
    for i in range(6):
        t=(f-k-i*7)/24
        if 0<t<1: coin(c,lerp(1560,1000,t),560-140*math.sin(t*math.pi),30)
    T(c,"Saamaan aap lete ho",500,160,62,CREAM,f,V(11,"सामान"),"left"); T(c,"Paise bank deta hai",1420,160,62,GOLD,f,k,"right")
def s12(c,f):
    floor(c); bank(c,360,FL,1.3); d=min(30,1+int(29*P(f,L(12),40))); cal(c,960,260,1.25,"Tareekh",str(d))
    t=IO(f,V(12,"bank"),34); st(c,1560,"priya","hold" if t>=.95 else "stand","confused" if t>=.95 else "smile",f,1.45,flip=True)
    if t>0: envelope(c,lerp(360,1290,t),lerp(560,630,t)-220*math.sin(t*math.pi),1.5,PAPER,.2*math.sin(f*.2))
def s13(c,f):
    floor(c); e=ent("drop",f,V(13,"bill"),14)
    if f>=V(13,"bill"): bill(c,1300,430+e[1],1.18,f,V(13,"पचास"),10**6)
    sh=f>=V(13,"पचास"); st(c,480,"rahul","headhold" if sh else "think","shock" if sh else "smile",f,1.6)
    if f<V(13,"bill"): envelope(c,1300,430,2.2+.1*math.sin(f*.4),PAPER,.06*math.sin(f*.5))
    T(c,"Socho, aapka bill aaya",520,140,72,CREAM,f,L(13),"left",maxw=900)
def s14(c,f):
    floor(c); hl="Total Due" if (f//10)%2 else "Minimum Due"
    if f>=L(15): hl="Total Due"
    if f>=L(16): hl="Minimum Due"
    bill(c,1300,430,1.18,f,None if f>=V(15,"total") else 10**6,V(16,"minimum"),hl=hl)
    if f<L(15): T(c,"2 number",520,330,150,GOLD,f,V(14,"दो"),"stamp"); lens(c,1300+260*math.sin(f*.1),420+120*math.cos(f*.13),110)
    elif f<L(16): T(c,"TOTAL DUE",520,230,110,RED,f,V(15,"total"),"left"); T(c,"poora udhaar",520,350,70,CREAM,f,V(15,"पूरा"),"up"); arrow(c,800,380,1020,390,RED,14,P(f,V(15,"उधार")))
    else: T(c,"MINIMUM DUE",520,230,100,TEAL,f,V(16,"minimum"),"left"); T(c,"sirf ₹2,500",520,360,92,GOLD,f,V(16,"सिर्फ़"),"stamp"); arrow(c,800,430,1020,510,TEAL,14,P(f,V(16,"सिर्फ़")))
    ex="confused" if f<L(16) else ("happy" if f>=V(16,"सिर्फ़") else "confused"); st(c,500,"rahul","cheer" if ex=="happy" else "think",ex,f,1.2)
def s17(c,f):
    floor(c); rays(c,620,420,f,(255,120,140,18)); hb=1+.07*abs(math.sin(f*.22)); j=st(c,1450,"rahul","thumb","happy",f,1.5,flip=True)
    heart(c,520,480,15*hb,RED); 
    for d in(-60,60): c.ell(520+d,450,20,26,CREAM); c.ell(520+d+6,455,9,12,DK)
    c.arc(520,490,60,46,20,160,CREAM,10)
    bubble(c,"₹2,500 bhar do,|kaam khatam!",1110,180,72,f,V(17,"ढाई"),(800,340)); T(c,"DIL",520,790,70,CREAM,f,L(17)+5,"up")
def s18(c,f):
    floor(c); q=14*math.sin(f*.8) if f<L(18)+30 else 4*math.sin(f*.3); bill(c,960+q,440,1.2,f,hl="Total Due"); T(c,"?",480,420,420,GOLD,f,L(18),"zoom"); T(c,"?",1440,420,420,RED,f,V(18,"सच"),"zoom"); st(c,1640,"rahul","shrug","confused",f,1.1,flip=True); st(c,280,"aman","think","confused",f,1.1)
def s19(c,f):
    # iceberg
    wl=330
    c.poly([(960+q[0],wl+q[1]) for q in ((-420,0),(420,0),(520,160),(380,360),(120,500),(-160,480),(-400,320),(-500,140))],(120,190,225),DK,5)
    c.poly([(960+q[0],wl+q[1]) for q in ((-420,0),(0,0),(-60,200),(-160,480),(-400,320),(-500,140))],(150,210,238))
    c.poly([(960+q[0],wl+q[1]) for q in ((-190,0),(190,0),(110,-110),(10,-190),(-90,-120))],(240,248,255),DK,5)
    pts=[(i*60-60,wl+8*math.sin(f*.12+i)) for i in range(36)]; c.poly(pts+[(W+200,FL+400),(-200,FL+400)],(20,80,150,90)); c.line(pts,(200,230,250),6)
    T(c,"Minimum Due",960,wl-60,40,TEAL,f,L(19)+4,"pop",ol=(255,255,255)); pill(c,"₹2,500: sabse chhoti rakam",1500,190,46,TEAL,CREAM,f,V(19,"सबसे"),"right")
    T(c,"Total Due ₹50,000",960,wl+190,72,DK,f,L(19)+14,"up",ol=(220,240,250))
    pill(c,"Itna bhara = bill late nahi",960,740,52,GOLD,INK,f,V(19,"late"),"up")
    x=300+30*math.sin(f*.04); c.poly([(x-110,wl-10),(x+110,wl-10),(x+80,wl+40),(x-80,wl+40)],BROWN,DK,5); st(c,x,"rahul","pointup","smile",f,.7,y=wl-8)
def s20(c,f):
    floor(c); st(c,480,"rahul","hold","worried" if f>=L(21) else "smile",f,1.5)
    c.poly([(690,400),(850,400),(850,640),(770,740),(690,640)],TEAL,CREAM,8); X(c,"MIN",770,500,48,CREAM,None); X(c,"DUE",770,560,48,CREAM,None)
    t=(f-L(20))/30
    if f<L(21):
        x=lerp(1700,900,min(1,t)) if t<1 else 900+ (t-1)*500; y=560 if t<1 else 560-(t-1)*160
        b=box(c,x,y,330,120,ORANGE); X(c,"LATE FEE",x,y,60,INK,None); T(c,"Late fee bach gayi",1080,160,90,TEAL,f,V(20,"बच"),"drop"); 
        if f>=V(20,"बच"): tick(c,500,170,1.5*pop(f,V(20,"बच")))
    else:
        k=V(21,"ब्याज"); t=P(f,k,26); x=lerp(1750,960,t); pulse=1+.05*math.sin(f*.5)
        c.ell(x+140,560,190*pulse,170*pulse,(150,30,50),DK,6)
        for d in(-60,60): c.ell(x+140+d,520,28,34,CREAM); c.ell(x+132+d,526,12,16,DK)
        c.arc(x+140,590,80,50,10,170,CREAM,12); X(c,"BYAAJ",x+140,690,56,GOLD)
        T(c,"Byaaj NAHI bachta!",1000,160,100,RED,f,V(21,"नहीं"),"stamp"); 
        if f>=V(21,"नहीं"): cross(c,430,160,1.5*pop(f,V(21,"नहीं")))
def s22(c,f):
    floor(c); e=ent("drop",f,L(22),12); y=420+e[1]; c.rrect(530,y-230,1390,y+230,8,(255,224,120),DK,5); c.ell(960,y-220,24,24,RED,DK,4)
    X(c,"Minimum Due bhara",960,y-120,60,INK,None); X(c,"Late fee",860,y-10,64,INK,None,align="r"); tick(c,930,y-10,.8); X(c,"bachi",990,y-10,60,TEAL,None,align="l")
    X(c,"Byaaj",860,y+110,64,INK,None,align="r"); cross(c,930,y+110,.8); X(c,"nahi bacha",990,y+110,60,RED,None,align="l")
    st(c,300,"priya","headhold" if f>V(22,"भूल") else "think","shock" if f>V(22,"भूल") else "confused",f,1.4); st(c,1680,"aman","point","smile",f,1.3,flip=True,talk=True)
def s23(c,f):
    floor(c); card(c,960,480,2.4,.05*math.sin(f*.06)); lens(c,960+330*math.sin((f-L(23))*.07),480+60*math.cos(f*.1),160); T(c,"Byaaj kitna?",960,120,100,GOLD,f,V(23,"ब्याज"),"drop"); st(c,320,"aman","point","smile",f,1.3,talk=True); st(c,1620,"rahul","think","confused",f,1.3,flip=True)
def s24(c,f):
    floor(c); sm=f>=L(25); k=1 if not sm else lerp(1,.42,P(f,V(25,"छोटा"),14))
    cal(c,430,420,1.6,"Har mahina","30",BLUE); T(c,"3.5%",1080,400,300*k,GOLD,f,V(24,"साढ़े"),"zoom"); X(c,"? %",1080,400,240+10*math.sin(f*.25),GREY) if f<V(24,"साढ़े") else None; 
    if not sm: T(c,"har mahine",1080,600,80,CREAM,f,V(24,"महीने"),"up"); T(c,"Aam credit card byaaj",1080,160,70,CREAM,f,L(24)+4,"left")
    else: T(c,"Chhota lagta hai na?",1080,160,84,CREAM,f,L(25),"right"); bubble(c,"Bas itna sa?",1590,320,52,f,V(25,"लगता"),(1600,500))
    st(c,1600,"rahul","shrug" if sm else "think","happy" if sm else "smile",f,1.25,flip=True)
def s26(c,f):
    floor(c); k0=V(26,"साल"); n=int(12*prog(f,k0,V(26,"बयालीस")+8)); n=max(n,1)
    for i in range(n):
        x=330+(i%4)*190; y=740-(i//4)*210; s=pop(f,k0+i*(V(26,"बयालीस")+8-k0)/12,7) if i else 1; c.rrect(x-80*s,y-85*s,x+80*s,y+85*s,16,(40,70,120),GOLD,4); X(c,f"M{i+1}",x,y-36,40,CREAM,None); X(c,"3.5%",x,y+24,56*s,GOLD,None)
    if f>=V(26,"बयालीस"): T(c,"42%",1400,360,300,RED,f,V(26,"बयालीस"),"stamp"); T(c,"saal ka",1400,560,90,CREAM,f,V(26,"बयालीस")+5,"up")
    else: T(c,f"{3.5*n:.1f}%",1400,360,220,CREAM)
    st(c,1400,"rahul","headhold" if f>=V(26,"बयालीस") else "stand","shock" if f>=V(26,"बयालीस") else "smile",f,.72)
def s27(c,f):
    a=L(27); t=prog(f,a,V(27,"इक्यावन")); hx=lambda q: 220+1300*q; hy=lambda q: 330+430*q
    c.poly([(-100,250),(0,262),(1620,800),(2100,FL),(2100,1300),(-100,1300)],(225,235,248)); c.poly([(-100,300),(1620,850),(2100,900),(2100,1300),(-100,1300)],(190,208,232))
    r=70+100*t; x=hx(t); y=262+ (x/1620)*538-r*.95; c.ell(x,y,r,r,(250,252,255),DK,6)
    for i in range(4): an=f*.12+i*1.6; c.arc(x,y,r*.7,r*.7,math.degrees(an),math.degrees(an)+40,(170,190,220),6)
    X(c,rup(100+51*t),x,y,r*.55,RED,None); st(c,130,"rahul","pay","confused",f,.8,y=285) if t<.5 else st(c,130,"rahul","headhold","shock",f,.8,y=285)
    T(c,"Byaaj pe bhi byaaj",1000,130,96,GOLD,f,V(27,"ब्याज"),"drop"); T(c,"₹100 → ₹151",1330,290,100,CREAM,f,V(27,"इक्यावन"),"stamp")
def s28(c,f):
    if (f-L(28)) in (0,1,2,6,7): c.dim(.8,(255,250,220))
    c.poly([(1000,0),(820,400),(950,400),(800,860),(1150,320),(1010,320),(1140,0)],(255,224,90),DK,6); c.glow(960,430,700,(255,230,120),.25+.15*math.sin(f*.6)); floor(c)
    T(c,"JHATKA",480,360,150,RED,f,V(28,"झटका"),"stamp"); T(c,"No. 2",480,500,100,CREAM,f,V(28,"दूसरा"),"left"); st(c,1500,"rahul","headhold","shock",f,1.5,flip=True)
    if f>V(28,"झटका")+18: pill(c,"Byaaj-free samay?",1500,200,56,GOLD,INK,f,V(28,"झटका")+20,"right")
def days(c,x,y,f,f0,off=None):
    for i in range(28):
        cx=x+(i%7)*104; cy=y+(i//7)*104; k=pop(f,f0+i*1.0,7); lit=off is None or f<off+i*1
        if k>.05: c.rrect(cx-44*k,cy-44*k,cx+44*k,cy+44*k,14,TEAL if lit else (90,40,46),DK,4); X(c,"₹0" if lit else "₹",cx,cy,34*k,CREAM,None)
def s29(c,f):
    floor(c); off=V(31,"सुविधा") if f>=L(31) else None
    days(c,960,270,f,L(29),off); pill(c,"Byaaj-free samay" if off is None or f<off else "BAND!",1272,160,58,TEAL if off is None or f<off else RED,CREAM)
    dead=off and f>=off
    st(c,420,"priya" if f<L(31) else "rahul","cheer" if V(30,"एक")<f<L(31) else ("headhold" if dead else "point"),"happy" if f<L(31) else ("shock" if dead else "confused"),f,1.5)
    if f<L(30): T(c,"Sabse achhi baat",420,190,76,GOLD,f,V(29,"सबसे"),"left")
    elif f<L(31): T(c,"Poora bill time pe",420,170,72,CREAM,f,L(30),"left"); T(c,"= ₹0 byaaj",420,290,96,GOLD,f,V(30,"रुपया"),"stamp")
    else:
        T(c,"Thoda bhi baaki?",420,170,72,CREAM,f,V(31,"थोड़ा"),"left"); stamp(c,"SUVIDHA BAND",1272,430,110,RED,f,V(31,"बंद"),-12)
def s32(c,f):
    floor(c); x=520; c.poly([(x-110,FL-260),(x+110,FL-260),(x+110,FL),(x-110,FL)],(240,246,255),DK,6); c.poly([(x-110,FL-260),(x+110,FL-260),(x+60,FL-340),(x-60,FL-340)],(210,224,245),DK,6); c.rrect(x-110,FL-200,x+110,FL-90,0,BLUE); X(c,"DOODH",x,FL-146,56,CREAM,None)
    e=ent("left",f,V(32,"card"),14)
    if e: card(c,x+260+e[0]*.5,FL-90,.8,-.1)
    r=f>=V(32,"ब्याज"); m=0 if not r else int((f-V(32,"ब्याज"))/8); meter(c,1450,420,1.7,f"₹{m*.1:.1f}" if r else "OFF",f,r)
    st(c,960,"rahul","headhold" if r else "hold","worried" if r else "smile",f,1.35); T(c,"Doodh pe bhi byaaj?",960,130,90,CREAM,f,V(32,"दूध"),"drop"); T(c,"pehle din se",1450,700,70,RED,f,V(32,"पहले"),"up")
# ---------------- why min due
def s33(c,f):
    rays(c,700,400,f,(255,255,255,14)); floor(c); st(c,620,"aman","pointup","confused",f,1.75,talk=True); T(c,"Ek minute!",620,130,100,GOLD,f,L(33),"stamp"); bubble(c,"Minimum Due|bana hi kyun?",1300,340,90,f,V(33,"minimum"),(1040,620))
def s34(c,f):
    floor(c); city(c,f); x=1330; c.rrect(x-260,FL-460,x+260,FL,10,(235,240,246),DK,6); c.rrect(x-60,FL-430,x+60,FL-310,10,RED,DK,4); c.rrect(x-14,FL-415,x+14,FL-325,2,CREAM); c.rrect(x-45,FL-384,x+45,FL-356,2,CREAM)
    for i in range(8): c.rrect(x-220+(i%4)*120,FL-280+(i//4)*100,x-150+(i%4)*120,FL-220+(i//4)*100,6,(150,200,235),DK,3)
    X(c,"HOSPITAL",x,FL-495,56,CREAM)
    ax=lerp(-300,640,P(f,V(34,"अचानक")-10,40)); c.rrect(ax-170,FL-190,ax+110,FL-40,16,CREAM,DK,5); c.poly([(ax+110,FL-150),(ax+170,FL-130),(ax+200,FL-80),(ax+200,FL-40),(ax+110,FL-40)],CREAM,DK,5); c.rrect(ax-60,FL-160,ax-30,FL-70,2,RED); c.rrect(ax-90,FL-130,ax,FL-100,2,RED)
    for d in(-100,130): c.ell(ax+d,FL-34,36,36,(30,30,36),GREY,6)
    c.ell(ax-40,FL-200,20,14,RED if (f//5)%2 else BLUE); T(c,"Achaanak kharcha!",760,150,100,RED,f,V(34,"अचानक"),"stamp")
def s35(c,f):
    floor(c); st(c,520,"rahul","shrug","sad",f,1.6); bill(c,1060,500,.9,f); x=1570; c.rrect(x-170,430,x+170,650,26,BROWN,DK,6); c.rrect(x-170,400,x+170,470,26,shade(BROWN,1.2),DK,6)
    X(c,"KHAALI",x,560,56,CREAM); T(c,"Poora bill? Mushkil",960,110,84,CREAM,f,V(35,"पूरा"),"drop")
def s36(c,f):
    rain(c,f,0,W,-40,FL,50); floor(c); k=pop(f,V(36,"छाता"),12) if f>=V(36,"छाता") else 0
    if k>.05: c.poly([(745,420),(1265,420),(1345,FL),(665,FL)],THEMES["night"][0]); 
    j=st(c,860,"rahul","pay" if k else "headhold","smile" if k>.5 else "worried",f,1.4)
    if k>.05: umbrella(c,1005,450,1.35,k)
    T(c,"Minimum Due = chhaata",960,120,90,GOLD,f,V(36,"छाता"),"drop"); pill(c,"sirf 1 mahine ki baarish",960,770,52,TEAL,CREAM,f,V(36,"बारिश"),"up") if False else pill(c,"sirf 1 mahina",1560,420,60,TEAL,CREAM,f,V(36,"महीने"),"right")
def s37(c,f):
    floor(c); umbrella(c,960,480,2.0,1,pole=75); c.rrect(800,620,1120,FL,6,(200,150,100),DK,6); c.rrect(910,690,1010,FL,6,BROWN,DK,5); b=box(c,960,655,270,50,GOLD,f,L(37)+6,"drop",r=8); X(c,"RAHUL NIWAS",960,655+(b[1]-655 if b else 0),34,INK,None) if b else 0
    st(c,400,"rahul","cheer","happy",f,1.2); st(c,1620,"aman","headhold","shock",f,1.3,flip=True); T(c,"Chhaate ko hi ghar?!",960,110,92,CREAM,f,V(37,"घर"),"stamp")
# ---------------- CASE
def board(c,f,f0):
    c.rrect(380,60,1840,800,14,(120,84,56),(70,46,30),16)
    P0=[(640,250),(1120,200),(1580,300),(820,580),(1400,590)]
    for i in range(len(P0)-1):
        t=prog(f,f0+14+i*8,f0+26+i*8); 
        if t>0: a,b=P0[i],P0[i+1]; c.line([a,(lerp(a[0],b[0],t),lerp(a[1],b[1],t))],RED,6)
    for i,(x,y) in enumerate(P0):
        k=pop(f,f0+2+i*7)
        if k<.05: continue
        c.rrect(x-130*k,y-110*k,x+130*k,y+110*k,6,PAPER,DK,4)
        if k>.8:
            if i==0: phone(c,x,y+4,.62)
            elif i==1: card(c,x,y,.75)
            elif i==2: X(c,"₹2,500",x,y-10,56,TEAL,None); X(c,"min due",x,y+46,36,INK,None)
            elif i==3: X(c,"3.5%",x,y,80,RED,None)
            else: X(c,"₹18,000",x,y-26,54,RED,None); X(c,"???",x,y+46,60,INK,None)
        c.ell(x,y-104,13,13,RED,DK,3)
def s38(c,f):
    board(c,f,L(38)); floor(c); st(c,210,"aman","point","smile",f,1.45,talk=True)
    if f>=V(38,"अठारह"): lens(c,1400+10*math.sin(f*.2),590,165); 
    stamp(c,"CASE OPEN",1200,410,100,RED,f,V(38,"खोलते"),-8) if f<V(38,"राहुल") else None
def diw(c,f):
    for i in range(13):
        x=60+i*150; y=70+30*math.sin(i*1.3); fl=.6+.4*math.sin(f*.3+i*1.7); c.glow(x,y,70,(255,190,90),.45*fl); c.ell(x,y+20,28,13,(180,90,50)); c.ell(x,y,9,15*fl,(255,220,120))
def s39(c,f):
    diw(c,f); floor(c); city(c,f); c.rrect(1080,230,1760,FL,14,(110,70,60),DK,6); c.rrect(1130,330,1710,760,12,(255,236,180),DK,6); X(c,"DIWALI SALE",1420,280,64,GOLD)
    c.glow(1420,540,260,(255,255,255),.5); phone(c,1420,530,1.35)
    t=P(f,L(39),50); love=f>=V(39,"पसंद"); st(c,lerp(-80,700,t),"rahul","cheer" if love else "stand","happy" if love else "smile",f,1.5,walk=t<.97)
    if f>=V(39,"पचास"): tagp(c,850,230,.9,"₹50,000",GOLD,f)
    if love: heart(c,520,420-20*math.sin(f*.1),3.2*pop(f,V(39,"पसंद")))
def s40(c,f):
    floor(c); diw(c,f); sw=V(40,"swipe"); hc=V(40,"card"); st(c,420,"rahul","shrug" if f<hc else "pay","sad" if f<hc else "smile",f,1.6)
    if f<hc: T(c,"Jeb: ₹0",1150,360,170,RED,f,L(40)+4,"zoom"); 
    else:
        c.rrect(980,300,1400,FL-10,30,(60,66,84),DK,6); c.rrect(1030,350,1350,500,14,(190,230,200),DK,5); X(c,"₹50,000" if f<sw+14 else "APPROVED",1190,425,56 if f<sw+14 else 46,INK,None)
        for i in range(9): c.rrect(1050+(i%3)*100,550+(i//3)*76,1120+(i%3)*100,605+(i//3)*76,10,(120,128,150),DK,3)
        c.rrect(1400,340,1440,780,6,(40,44,58),DK,4); t=IO(f,sw,12); card(c,1500,lerp(300,700,t),1,1.57)
        if f<sw: pass
        else: T(c,"SWIPE!",1640,240,110,GOLD,f,sw,"stamp")
        if f>sw+14: tick(c,1190,560,1.6*pop(f,sw+14))
def s41(c,f):
    floor(c); bill(c,1240,440,1.15,f,hl="Minimum Due" if f>=V(41,"minimum") else None); k=V(41,"ढाई"); st(c,440,"rahul","pay","smile",f,1.6)
    for i in range(5):
        t=(f-k-i*5)/20
        if 0<t<1: coin(c,lerp(620,960,t),lerp(560,540,t)-160*math.sin(t*math.pi),36)
    T(c,"₹2,500 bhar diye",520,170,86,GOLD,f,k,"left"); 
    if f>k+30: tick(c,1500,540,1.3*pop(f,k+30))
def s42(c,f):
    floor(c); a=V(42,"साढ़े"); b=V(43,"सोलह"); 
    v=50000-2500*P(f,L(42),20); 
    if f>=b: v=47500+1660*P(f,L(45),24) if f>=L(45) else 47500
    tank(c,960,FL-6,420,600,v-30000,24000,RED,f=f); X(c,rup(round(v/10)*10),960,500,92,CREAM)
    X(c,"UDHAAR",960,200,60,CREAM)
    if f<L(43): T(c,"Bacha udhaar",420,230,70,CREAM,f,L(42),"left"); T(c,"₹47,500",420,350,120,GOLD,f,a,"stamp"); arrow(c,1380,300,1380,620,TEAL,18,P(f,L(42),20)); T(c,"-₹2,500",1640,460,80,TEAL,f,L(42)+6,"right")
    elif f<L(45):
        T(c,"1 mahine ka byaaj",420,230,66,CREAM,f,V(43,"महीने"),"left"); T(c,"+₹1,660",420,360,130,RED,f,b,"stamp")
        for i in range(4):
            t=((f-b)/26-i*.3)
            if f>=b and 0<t%1.3<1: coin(c,960+(i-1.5)*50,lerp(60,320,ease_in(t%1.3)),26)
        st(c,1560,"rahul","headhold" if f>=b else "think","shock" if f>=b else "confused",f,1.3,flip=True)
    else: T(c,"Udhaar wapas",420,230,74,CREAM,f,V(45,"फिर"),"left"); T(c,"₹49,160!",420,360,120,RED,f,V(45,"उनचास"),"stamp"); arrow(c,1400,620,1400,300,RED,18,P(f,V(45,"फिर"),20)); st(c,1610,"rahul","shrug","sad",f,1.3,flip=True)
    if f<L(43): st(c,420,"rahul","thumb","happy",f,1.1)
    elif f>=L(45): st(c,420,"aman","point","neutral",f,1.1)
    else: st(c,420,"aman","point","neutral",f,1.1,talk=True)
def s44(c,f):
    # night: Rahul asleep, 55 rupees a day leaks
    c.ell(240,180,80,80,(245,240,210)); c.ell(210,160,72,72,(13,17,28)); floor(c); c.rrect(160,640,820,FL-40,20,BROWN,DK,6); c.rrect(160,600,820,690,30,(200,210,235),DK,5); c.rrect(330,570,820,700,40,(90,110,180),DK,5)
    c.ell(250,580,52,52,(30,52,84),CREAM,7); c.line([(222,580),(242,584)],CREAM,5); c.line([(258,584),(278,580)],CREAM,5); c.poly([(205,560),(296,560),(285,520),(215,520)],(60,150,210))
    for i in range(3): t=(f*.015+i/3)%1; X(c,"Z",320+90*t+i*12,500-180*t,40+30*t,CREAM)
    n=min(12,max(0,int((f-V(44,"पचपन"))/5)+1)) if f>=V(44,"पचपन") else 0
    for i in range(12):
        x=1000+(i%4)*200; y=340+(i//4)*150; on=i<n; c.rrect(x-84,y-60,x+84,y+60,14,(120,30,44) if on else (40,48,72),DK,4); X(c,f"Din {i+1}",x,y-28,30,CREAM,None); X(c,"₹55" if on else "-",x,y+20,48,GOLD if on else GREY,None)
    T(c,"Roz ₹55 byaaj",1300,160,92,RED,f,V(44,"पचपन"),"stamp"); T(c,"Bina kuch khareede!",1300,770,64,GOLD,f,V(44,"बिना"),"up")
def s46(c,f):
    floor(c); st(c,300,"aman","pointup","smile",f,1.35,talk=True); lens(c,480,330,80)
    for x,lab,val,h,col,f0 in((860,"Jeb se gaye","₹2,500",500,TEAL,V(46,"जेब")),(1400,"Udhaar ghata","₹840",168,RED,V(47,"घटा"))):
        hh=h*P(f,f0,18); 
        if f>=f0: rr(c,x-150,FL-hh,x+150,FL,16,col); T(c,val,x,FL-hh-80,104,GOLD,f,V(46,"ढाई") if x<1000 else V(47,"आठ"),"stamp"); T(c,lab,x,FL-80,42,CREAM,f,f0+4,"up",maxw=270)
        else: rr(c,x-150,FL-40,x+150,FL,10,(255,255,255,20),(255,255,255),2)
    if f>=V(47,"आठ"): T(c,"Baaki ₹1,660 byaaj!",1440,330,74,CREAM,f,V(47,"आठ")+10,"right")
    T(c,"Dhyaan se dekho",960,110,80,CREAM,f,L(46),"drop") if f<L(47) else None
def s48(c,f):
    floor(c); k=V(49,"पानी") if f>=L(49) else 10**9; lv=.62+.04*math.sin(f*.07); x=960
    if f>=k: c.poly([(x-40,60),(x+40,60),(x+26+6*math.sin(f*.4),420),(x-26,420)],(110,190,240)); 
    c.poly([(x-230,330),(x+230,330),(x+170,760),(x-170,760)],(150,160,180),DK,7); w=170+60*lv; yy=760-430*lv; c.poly([(x-w,yy+6*math.sin(f*.15)),(x+w,yy-6*math.sin(f*.15)),(x+165,752),(x-165,752)],(80,160,225)); c.arc(x,330,232,200,180,360,(200,206,220),10)
    X(c,"UDHAAR KI BAALTI",x,610,44,CREAM,maxw=340)
    hole=V(48,"छेद"); 
    if f>=hole:
        for sx in(-1,1):
            c.ell(x+sx*120,725,20,20,(20,30,50))
            for i in range(10): t=((f*.05+i/10)%1); c.ell(x+sx*(130+150*t),725+120*t*t,13,16,(226,90,80))
    T(c,"Chhed wali baalti",960,66,78,CREAM,f,hole,"drop") if f<L(49) else T(c,"Aapka payment",440,180,72,(140,210,250),f,k,"left")
    if f>=L(49) and f>=V(49,"ब्याज"): T(c,"BYAAJ",470,690,90,RED,f,V(49,"ब्याज"),"stamp"); T(c,"BYAAJ",1450,690,90,RED,f,V(49,"ब्याज")+5,"stamp")
    st(c,300,"rahul","pay","worried" if f>=V(49,"ब्याज") else "confused",f,1.2) if f<L(49) else (st(c,1700,"rahul","headhold","worried",f,1.2,flip=True))
def s50(c,f):
    m=2 if f<L(51) else 3; a=L(50) if m==2 else L(51); floor(c); sx=abs(math.cos((1-P(f,a,12))*math.pi/2)); cal(c,420,400,1.8*max(.1,sx),"Mahina",str(m),(BLUE,PURP)[m-2],150)
    p=V(50,"minimum") if m==2 else V(51,"वही"); q=V(50,"ब्याज") if m==2 else V(51,"कहानी")
    for lab,val,y,col,f0,kd in(("Minimum due bhara","-₹2,458" if m==2 else "-₹2,417",250,TEAL,p,"up"),("Byaaj laga","+₹1,635" if m==2 else "+₹1,607",470,RED,q,"right")):
        b=box(c,1250,y,960,170,(20,34,62),f,f0,kd,col)
        if b: X(c,lab,b[0]-430,y,56,CREAM,None,align="l"); X(c,val,b[0]+430,y,72,col if col!=RED else (255,130,110),None,align="r")
    T(c,"Udhaar: "+("₹48,340" if m==2 else "₹47,530"),1250,690,90,GOLD,f,q+10,"up"); 
    if f<p: st(c,1250,"rahul","pay","neutral",f,1.5)
def s52(c,f):
    floor(c); pu=f<V(52,"फिर"); sh=3*math.sin(f*.9); x=1180; c.ell(x+sh*(not pu),FL-230,260,235,(110,104,116),DK,8)
    for q in((-90,-60,40),(70,40,56),(20,-140,30)): c.ell(x+q[0],FL-230+q[1],q[2],q[2]*.7,(90,84,96))
    X(c,"UDHAAR",x,FL-250,86,CREAM); X(c,"₹47,530",x,FL-160,60,GOLD)
    st(c,770+6*math.sin(f*.5),"rahul","pay" if not pu else "thumb","worried" if not pu else "smile",f,1.5)
    if pu: bubble(c,"Main to time pe|bhar raha hoon!",560,210,60,f,V(52,"मैं"),(740,450))
    else: T(c,"Hilta kyun nahi?",960,120,100,RED,f,V(52,"हिलता"),"stamp"); [c.line([(930-i*30,FL-120+i*20),(890-i*30,FL-140+i*20)],CREAM,6) for i in range(3)]; X(c,"uff!",640,360,64,CREAM)
def s53(c,f):
    floor(c); late=f>=L(54); no=f>=V(54,"पुराना") if late else False; mt=f>=L(55)
    st(c,400,"rahul","cheer" if not no else "headhold","happy" if not no else "shock",f,1.5)
    k=pop(f,V(53,"जूते")) if f>=V(53,"जूते") else 0
    if not mt:
        c.rrect(760,700,1240,FL,6,(120,84,56),DK,5)
        if k: shoe(c,960,650-10*abs(math.sin(f*.15)),1.35*k,BLUE); shoe(c,1080,660,1.35*k,shade(BLUE,.85))
        if f>=V(53,"जूते"): tagp(c,1000,330,.85,"₹2,000",GOLD,f) if not late else None
        if not k: X(c,"?",1000,560,200+10*math.sin(f*.2),GOLD)
        if not late: T(c,"Naye joote, card se!",1060,130,84,CREAM,f,V(53,"card"),"drop")
        else:
            pill(c,"Byaaj-free samay milega?",880,190,50,TEAL if not no else GREY,CREAM,f,V(54,"ब्याज"),"left")
            if no: cross(c,880,190,1.5*pop(f,V(54,"पुराना"))); bill(c,1600,430,.85,f); stamp(c,"BAAKI",1600,430,90,RED,f,V(54,"बाकी"),-14)
    else:
        shoe(c,900,FL-60,1.3); v=2000*.035/30*(f-V(55,"meter"))/30 if f>=V(55,"meter") else 0; meter(c,1350,420,2,f"₹{max(0,v):.1f}",f); T(c,"Joote ka meter bhi chalu!",1060,130,84,RED,f,V(55,"meter"),"stamp")
def s56(c,f):
    floor(c); x=960; c.rrect(x-420,FL-70,x+380,FL-10,24,(50,54,68),DK,6)
    for i in range(8): xx=x-400+((i*100-f*9)%760); c.rrect(xx,FL-66,xx+46,FL-48,6,(110,116,136))
    c.line([(x+330,FL-60),(x+380,FL-480)],(160,166,184),22); c.rrect(x+250,FL-560,x+520,FL-450,14,(30,36,50),GREY,5); X(c,"0 km" if f>=V(56,"पहुँचे") else "DAUDO!",x+385,FL-505,56,RED if f>=V(56,"पहुँचे") else TEAL,None)
    st(c,x-40,"rahul","pay","worried",f,1.4,y=FL-70,walk=True)
    for i in range(5): t=(f*.04+i/5)%1; c.ell(x-100-90*t,FL-420+60*t+i*14,7,10,(140,200,250))
    T(c,"Paseena poora...",440,270,80,(140,200,250),f,V(56,"पसीना"),"left"); T(c,"par pahunche kahin nahi",1150,110,76,GOLD,f,V(56,"पहुँचे"),"drop"); T(c,"Treadmill",440,380,60,CREAM,f,V(56,"treadmill"),"left")
def s57(c,f):
    floor(c); st(c,330,"rahul","thumb" if f<L(58) else "headhold","smile" if f<L(58) else "shock",f,1.5); b=box(c,1180,430,1180,600,PAPER,f,L(57),"up")
    if b:
        y=b[1]; X(c,"1 SAAL KA HISAAB",1180,y-220,72,NAVY,None); c.line([(680,y-160),(1680,y-160)],RED,5)
        if f>=V(57,"सत्ताईस")-4: X(c,"Kul bhare",700,y-60,64,INK,None,align="l"); X(c,rup(cnt(f,V(57,"सत्ताईस")-4,V(57,"सत्ताईस")+18,0,27000,100)),1660,y-60,88,TEAL,None,align="r")
        if f>=V(58,"बाकी"): X(c,"Udhaar baaki",700,y+80,64,INK,None,align="l")
        if f>=V(58,"चालीस"): X(c,rup(cnt(f,V(58,"चालीस"),V(58,"चालीस")+16,50000,40800,100)),1660,y+80,100,RED,None,align="r"); X(c,"shuru mein tha ₹50,000",1180,y+210,50,GREY,None)
def s59(c,f):
    floor(c); spot(c,960,FL,600); k=V(59,"सीधा"); t=P(f,k,20); x0,x1=260,1660; xm=x0+(x1-x0)*9/27
    if t<.02: rr(c,x0,380,x1,560,24,TEAL); X(c,"₹27,000 diye",960,470,90,CREAM)
    else:
        g=20*t; rr(c,x0,380,xm-g,560,24,TEAL); rr(c,xm+g,380-30*t,x1,560+30*t,24,RED); X(c,"₹9,000",(x0+xm)/2-10,445,70,CREAM); X(c,"udhaar ghata",(x0+xm)/2-10,515,42,CREAM); X(c,"₹18,000",(xm+x1)/2,440,120,GOLD); X(c,"BYAAJ",(xm+x1)/2,540,64,CREAM)
    T(c,"₹18,000 gaye kahaan?",960,180,104,CREAM,f,L(59),"drop"); st(c,960,"aman","point" if t>.5 else "shrug","smile",f,.85); st(c,350,"rahul","headhold" if t>.5 else "think","shock" if t>.5 else "confused",f,.85)
def s60(c,f):
    no=V(60,"नहीं"); folder(c,960,490,1.4,"CASE FILE","Rahul ke ₹18,000"); 
    stamp(c,"SOLVED?",960,490,170,TEAL if f<no else GREY,f,L(60),-12)
    if f>=no: 
        c.dim(.22+.18*abs(math.sin(f*.25)),(150,10,20)); t=P(f,no,8); c.line([(540,690),(lerp(540,1380,t),lerp(690,290,t))],RED,30); T(c,"ASLI KHATRA BAAKI HAI",960,100,96,GOLD,f,V(60,"असली"),"stamp")
    floor(c); st(c,250,"rahul","cheer" if f<no else "headhold","happy" if f<no else "shock",f,1.2); st(c,1680,"aman","thumb" if f<no else "pointup","smile" if f<no else "worried",f,1.2,flip=True)
# ---------------- DADAJI
def room(c,f):
    c.rrect(1380,120,1720,430,10,(40,60,110),(160,110,70),12); c.ell(1620,200,34,34,(245,240,210)); c.line([(1550,120),(1550,430)],(160,110,70),8)
    c.rrect(160,160,420,360,8,(190,150,100),(120,80,50),10); X(c,"Ghar",290,260,64,(110,60,40),None); floor(c)
def s61(c,f):
    room(c,f); t=P(f,0+L(61),50); x=lerp(-60,760,t); st(c,x,"rahul","hold","sad",f,1.5,walk=t<.97); 
    if t>0: envelope(c,x+90,FL-220,.8)
    c.rrect(1180,FL-150,1480,FL,30,(130,60,70),DK,5); c.rrect(1180,FL-330,1240,FL,20,(130,60,70),DK,5); st(c,1340,"dadaji","wave","happy",f,1.5,flip=True); T(c,"Dadaji",1180,330,64,TEAL,f,L(61)+16,"drop")
def s62(c,f):
    floor(c); bill(c,1180,430,1.25,f,warn=f>=V(62,"छोटी")); p=f>=V(62,"उंगली"); j=st(c,520,"dadaji","think" if f<V(62,"और") else "point","neutral",f,1.7,look=1)
    if f>=V(62,"bill"): t=P(f,V(62,"bill"),24); lens(c,lerp(1500,1130,t),lerp(200,685,t),120)
    if p: arrow(c,720,690,960,690,GOLD,16,P(f,V(62,"उंगली")))
    T(c,"Chashma theek!",520,160,64,TEAL,f,V(62,"चश्मा"),"left") if f<V(62,"और") else T(c,"Ye chhoti line?",520,160,76,GOLD,f,V(62,"छोटी"),"left")
def s63(c,f):
    room(c,f); st(c,560,"dadaji","pointup","worried",f,1.7,talk=True); st(c,1360,"rahul","shrug","confused",f,1.6,flip=True); bubble(c,"Beta, ye warning|padhi thi?",900,200,76,f,L(63),(640,420))
def s64(c,f):
    floor(c); w=f>=L(65); b=box(c,960,400,1240,520,PAPER,f,L(64),"drop",GOLD); y=b[1]
    pill(c,"RBI ka niyam",960,y-230,60,NAVY,GOLD)
    c.poly([(440,y+60),(540,y+60),(490,y-40)],GOLD,DK,6); X(c,"!",490,y+30,70,INK,None)
    X(c,"Bill pe chetavni zaroori:",960,y-110,56,INK,None) if f>=V(64,"चेतावनी") else X(c,"Bank ko bill pe...",960,y-110,56,GREY,None)
    if w:
        for i,(s,k) in enumerate((("Har mahine sirf minimum bhara",L(65)),("to udhaar mahino, ya",V(65,"उधार")),("SAALON tak chalega!",V(65,"सालों")))): T(c,s,1030,y+10+i*84,60 if i<2 else 78,INK if i<2 else RED,f,k,("left","right","stamp")[i],ol=None)
    else:
        for i in range(3): c.rrect(620,y-10+i*70,1400-i*120,y+14+i*70,8,(220,208,180))
    st(c,170,"dadaji","point","neutral",f,1.15,talk=f<V(64,"है")); st(c,1740,"rahul","headhold" if w and f>V(65,"सालों") else "think","shock" if w and f>V(65,"सालों") else "confused",f,1.25,flip=True)
def s66(c,f):
    floor(c); bill(c,960,430,1.25,f,hl="Minimum Due" if f>=V(66,"amount") else None,warn=f<V(66,"पर"))
    if f<V(66,"पर"): arrow(c,560,690,700,690,RED,14,P(f,L(66)+8)); T(c,"Line yahin hai",400,600,64,RED,f,L(66),"left")
    else:
        k=V(66,"due",0)
        for d in(-1,1): ex=960+d*480; c.ell(ex,360,130,86,CREAM,DK,6); ly=390 if f<k else 400; c.ell(ex-d*50,ly,44,44,(60,100,150)); c.ell(ex-d*50,ly,20,20,DK)
        T(c,"Amount",470,560,70,TEAL,f,V(66,"amount"),"left"); T(c,"Due date",1440,560,70,GOLD,f,k,"right")
        if f>=k: c.rrect(800,724,1120,790,14,(255,214,110,90),GOLD,6)
    st(c,1770,"priya","think","confused",f,1.1,flip=True); st(c,150,"rahul","think","confused",f,1.1)
def s67(c,f):
    room(c,f); st(c,1300,"rahul","shrug","confused",f,1.8,flip=True,talk=True); st(c,560,"dadaji","think","neutral",f,1.6); bubble(c,"Saalon tak?",860,220,90,f,V(67,"सालों"),(1200,400)); T(c,"KYUN?",1650,600,130,RED,f,V(67,"क्यों"),"stamp")
def s68(c,f):
    floor(c); st(c,270,"dadaji","point","smile",f,1.45,talk=f<L(69)); rows=[("Mahina 1","₹2,500",520,L(69),V(69,"ढाई")),("1 saal baad","₹2,000",416,L(70),V(70,"दो")),("5 saal baad","₹900",188,L(71),V(71,"नौ"))]
    T(c,"Udhaar chhota, to minimum bhi chhota",1060,130,66,GOLD,f,V(68,"minimum"),"drop")
    if f<L(69):
        s=1.15-.45*P(f,V(68,"छोटा"),40); c.rrect(1080-260*s,480-200*s,1080+260*s,480+200*s,24,TEAL,DK,6); X(c,"MINIMUM DUE",1080,450,56*s,CREAM); X(c,"↓ chhota",1080,450+90*s,70*s,GOLD)
    else:
        for i,(lab,val,h,a,b) in enumerate(rows):
            x=760+i*360; hh=h*P(f,a,16)
            if f>=a: rr(c,x-120,FL-hh,x+120,FL,16,(TEAL,BLUE,PURP)[i]); X(c,lab,x,FL-50,44,CREAM,maxw=210); T(c,val,x,FL-hh-60,76,GOLD,f,b,"stamp")
        for i in range(2):
            if f>=rows[i+1][3]+8: x=760+i*360; arrow(c,x+145,FL-rows[i][2]-45,x+225,FL-rows[i+1][2]-75,RED,10,P(f,rows[i+1][3]+8))
def s72(c,f):
    r=f>=V(72,"पर")
    if not r:
        floor(c); st(c,700,"rahul","cheer","happy",f,1.6); x=1180; y=300+40*math.sin(f*.08); 
        c.poly([(x-130,y+90),(x-60,y-60),(x+90,y-120),(x+140,y-70),(x+40,y+50)],(240,246,255),DK,5); c.line([(x-190,y+150),(x+120,y-95)],(170,180,200),7); T(c,"Bojh halka?",960,120,100,TEAL,f,V(72,"हल्का"),"drop")
    else:
        c.poly([(860,300),(1060,300),(1800,FL+60),(120,FL+60)],(64,66,78)); 
        for i in range(9): t=((i/9+(f*.012))%1)**2; yy=300+570*t; w=6+30*t; c.poly([(960-w/2,yy),(960+w/2,yy),(960+w*.7,yy+10+50*t),(960-w*.7,yy+10+50*t)],GOLD)
        for i in range(6): x=200+i*320; c.poly([(x-260,300),(x+260,300),(x,170)],(40,46,76))
        st(c,960,"rahul","stand","sad",f,1.0,y=FL-60,walk=True); T(c,"Chhoti kist = LAMBA karz",960,110,96,RED,f,V(72,"छोटी"),"stamp"); pill(c,"15 saal?",1500,360,44,GOLD,INK) if False else None
def s73(c,f):
    floor(c); rays(c,960,430,f,(200,180,255,18)); x=960; c.ell(x,430,270,270,CREAM,DK,12)
    for k in range(12): a=k*math.pi/6; c.line([(x+230*math.cos(a),430+230*math.sin(a)),(x+252*math.cos(a),430+252*math.sin(a))],INK,10)
    a=f*.32; c.line([(x,430),(x+200*math.sin(a),430-200*math.cos(a))],INK,12); a=f*.05; c.line([(x,430),(x+130*math.sin(a),430-130*math.cos(a))],RED,16); c.ell(x,430,18,18,INK)
    T(c,"Andaaza lagao!",960,100,84,GOLD,f,L(73),"drop")
    T(c,"₹50,000",420,240,90,CREAM,f,V(73,"पचास"),"left"); T(c,"chukane mein kitna samay?",960,770,64,CREAM,f,V(73,"कितना"),"up") if f<L(74) else None
    no=f>=L(75)
    if f>=L(74):
        for i,(s,x,k) in enumerate((("2 saal?",420,L(74)),("5 saal?",1500,V(74,"पाँच")))): 
            b=box(c,x,430,400,180,PURP,f,k,("left","right")[i],GOLD); 
            if b: X(c,s,b[0],430,90,CREAM)
    st(c,250,"aman","think","confused",f,.95); st(c,1680,"rahul","think","confused",f,.95,flip=True)
def s75(c,f):
    k=V(75,"पंद्रह"); sh=8*math.sin(f*2)*(1-prog(f,k,k+14)) if f>=k else 0; rays(c,960,380,f,(255,90,80,26)); floor(c)
    if f<k: T(c,"NAHI!",960,380,260,CREAM,f,L(75),"stamp")
    else: T(c,"15 SAAL!",960+sh,360+sh,300,GOLD,f,k,"stamp")
    st(c,500,"rahul","headhold","shock",f,1.0); st(c,1420,"aman","shrug","worried",f,1.0,flip=True)
def s76(c,f):
    floor(c); ol=V(76,"राहुल"); k=P(f,V(76,"बाल"),20)
    phone(c,1180,480 if f<V(76,"कबाड़") else 600,1.7,f>=V(76,"कबाड़")); 
    if f>=V(76,"कबाड़"): c.rrect(980,720,1380,FL,14,(120,126,140),DK,6); X(c,"KABAAD",1180,785,64,CREAM)
    if f<ol: st(c,520,"rahul","shrug","sad",f,1.6)
    else: old(c,520,"shrug","sad",f,1.6,k)
    y=1+int(14*prog(f,L(76),L(77))); cal(c,1620,300,1.2,"Saal",str(y),PURP); T(c,"2 saal baad... 10 saal baad...",760,130,70,CREAM,f,L(76),"left",maxw=1000) if f<ol else T(c,"Baal bhi safed!",700,130,86,GOLD,f,V(76,"सफ़ेद"),"drop")
def s77(c,f):
    floor(c); house(c,1500,FL,1.5); old(c,900,"headhold" if f>V(77,"तब") else "hold","sad",f,1.6)
    for i in range(5):
        t=((f-L(77))/36-i*.3)
        if 0<t<1: envelope(c,lerp(-100,820,t),lerp(200+i*50,560,t)-60*math.sin(t*3.1),1.1,PAPER,.2*math.sin(f*.2+i))
    bubble(c,"Phir se bill?!",1080,220,76,f,V(77,"तब"),(930,400))
def s78(c,f):
    floor(c); t=L(79)
    if f<t:
        k=V(78,"एक"); T(c,"Kul kharcha?",960,160,100,CREAM,f,L(78),"drop"); v=cnt(f,V(78,"लगभग"),k+26,50000,144000,1000)
        if f>=V(78,"लगभग"): X(c,rup(v),960,400,240+10*math.sin(f*.3),RED)
        else: T(c,"?",960,400,300,GOLD,f,L(78)+6)
        st(c,400,"rahul","headhold","shock",f,1.0); phone(c,1500,680,.9)
    else:
        st(c,1290,"rahul","pay" if f>=V(79,"पैसे") else "hold","sad",f,1.3) if f<V(79,"तीन") else None
        phone(c,420,430,1.5); X(c,"1 liya",420,690,70,CREAM); arrow(c,620,430,820,430,GOLD,18,P(f,V(79,"पैसे")))
        for i in range(3):
            k=pop(f,V(79,"तीन")+i*6)
            if k>.05: phone(c,1000+i*290,430,1.5*k)
        T(c,"paise diye ~3 ke!",1290,690,90,RED,f,V(79,"तीन")+16,"stamp"); T(c,"Ye to hadd hai",960,120,84,CREAM,f,L(79),"left")
def s80(c,f):
    floor(c); st(c,360,"aman","pointup","neutral",f,1.5,talk=True); tagp(c,860,430,1.1,"BYAAJ",(255,150,130),f); X(c,"+",1180,440,160,CREAM); k=V(80,"अठारह"); 
    if f>=k: tagp(c,1510,430,1.2*pop(f,k),"18% GST",GOLD,f)
    else: X(c,"?",1480,430,200,GOLD)
    T(c,"GST to joda hi nahi!",960,130,90,CREAM,f,V(80,"GST"),"drop"); T(c,"Asli kharcha aur bhi zyada",1190,680,68,RED,f,V(80,"अलग"),"up")
# ---------------- ESCAPE
def s81(c,f):
    floor(c); st(c,560,"rahul","headhold","worried",f,1.5); web(c,560,550,300); c.rrect(1330,300,1640,FL,8,(255,236,170) if f>V(81,"निकलें") else BROWN,DK,10); c.glow(1480,580,420,(255,230,140),.35 if f>V(81,"निकलें") else 0)
    X(c,"EXIT",1485,250,70,TEAL); arrow(c,900,600,1260,600,GOLD,20,P(f,V(81,"निकलें"),24)); T(c,"Jaal se nikle kaise?",960,120,96,GOLD,f,V(81,"जाल"),"stamp"); st(c,1100,"aman","point","smile",f,.9) if False else None
def s82(c,f):
    rays(c,460,450,f,(255,140,200,18)); floor(c); t=P(f,L(82),26); st(c,lerp(-80,460,t),"priya","wave","happy",f,1.75,walk=t<.95); T(c,"PRIYA",460,200,100,PINK,f,V(82,"प्रिया"),"drop")
    for i,(k,x) in enumerate(((V(82,"phone"),930),(V(82,"card"),1270),(V(82,"पचास"),1620))):
        e=ent(("drop","up","pop")[i],f,k)
        if e:
            y=470+e[1]
            if i==0: phone(c,x,y,1.4)
            elif i==1: card(c,x,y,1.2,-.1)
            else: bill(c,x,y,.8*e[2],f)
    T(c,"Sab kuch same!",1270,160,80,CREAM,f,V(82,"पचास")+8,"right")
def s83(c,f):
    floor(c); st(c,560,"priya","shrug","sad",f,1.7); bill(c,1250,430,1.2,f,hl="Total Due"); 
    if f>=V(83,"नहीं"): cross(c,1250,390,3*pop(f,V(83,"नहीं")))
    T(c,"Poora bill? Nahi ho paaya",510,150,76,CREAM,f,V(83,"पूरा"),"left",maxw=780)
def s84(c,f):
    rays(c,620,400,f,(255,200,90,20)); floor(c); z=f>=V(84,"मैं"); st(c,620,"priya","pointup" if z else "think","angry" if z else "neutral",f,1.8,talk=z)
    if z: bubble(c,"Kist kabhi ghatne|nahi doongi!",1300,220,78,f,V(84,"मैं"),(960,420)); lock(c,1300,620,1.5*pop(f,V(84,"घटने")))
    else: bulb(c,1300,640,1+.06*math.sin(f*.2)); T(c,"Ek ZID",1300,360,200,GOLD,f,V(84,"ज़िद"),"stamp")
def s85(c,f):
    floor(c); mx=[2500,2041,1667,1361,1111,907]; 
    for i in range(6):
        x=640+i*210; h=440; k=P(f,L(85)+i*5,12); rr(c,x-76,FL-h*k,x+76,FL,12,PINK); X(c,"₹2,500",x,FL-h*k-36,44,GOLD) if k>.8 else None
        m=V(85,"कम"); hm=440*mx[i]/2500
        if f>=V(85,"bill"): c.rrect(x-76,FL-hm*P(f,V(85,"bill")+i*3,12),x+76,FL,12,(16,60,60,170),CREAM,4)
    st(c,300,"priya","thumb","happy",f,1.5); T(c,"Har mahine PAKKE ₹2,500",1060,120,88,GOLD,f,V(85,"पक्के"),"stamp"); pill(c,"Bill kam maange, phir bhi",1160,250,48,TEAL,CREAM,f,V(85,"चाहे"),"right")
def curve(kind,n=183):
    b=50000.;o=[b]
    for m in range(n):
        if kind=="min": p=max(200,.05*b)
        else: p=kind
        b=max(0,b-min(b,p)); b*=1.035; o.append(b if b>1 else 0)
    return o
CU={k:curve(k) for k in("min",2500,5000)}
def s86(c,f):
    x0,x1,y0,y1=300,1720,FL-60,220; c.line([(x0,y1),(x0,y0),(x1,y0)],CREAM,6); X(c,"Udhaar",x0,y1-46,44,CREAM); 
    for yr in(3,6,9,12,15): x=lerp(x0,x1,yr*12/183); c.line([(x,y0),(x,y0+14)],CREAM,4); X(c,f"{yr} saal",x,y0+44,40,CREAM)
    def pl(k,col,t):
        pts=[(lerp(x0,x1,m/183),lerp(y0,y1,v/50000)) for m,v in enumerate(CU[k])]; n=max(2,int(len(pts)*t)); 
        e=next((i for i,v in enumerate(CU[k]) if v<=0),len(pts)); pts=pts[:min(n,e+1)]
        if len(pts)>1: c.line(pts,col,12); c.ell(*pts[-1],16,16,col,CREAM,4)
    pl("min",RED,IO(f,L(86),V(86,"कर्ज़")-L(86)+10))
    if f>=V(86,"कर्ज़"): X(c,"Rahul: 15 saal",1380,y0-110,56,(255,150,130))
    k=V(86,"सिर्फ़")
    if f>=k: 
        n=33; t=P(f,k,26); pts=[(lerp(x0,x1,m/183),lerp(y0,y1,v/50000)) for m,v in enumerate(CU[2500][:34])]; pts=pts[:max(2,int(34*t))]; c.line(pts,PINK,14); c.ell(*pts[-1],18,18,PINK,CREAM,4)
        T(c,"Priya: 33 mahine!",1040,300,100,GOLD,f,V(86,"तैंतीस"),"stamp"); st(c,1600,"priya","cheer","happy",f,.9,y=620) if False else None
    T(c,"Nateeja?",1040,130,84,CREAM,f,L(86),"drop")
def s87(c,f):
    d=f>=V(87,"फ़र्क"); floor(c)
    for y,who,lab,t,col in((430,"priya","Priya",P(f,L(87),70),PINK),(740,"rahul","Rahul",P(f,L(87),200)*.35,BLUE)):
        c.rrect(140,y+6,1780,y+26,10,(255,255,255,40)); c.rrect(1690,y-260,1700,y+10,2,CREAM); c.poly([(1700,y-260),(1790,y-230),(1700,y-200)],col,DK,3); x=lerp(280,1560,t); st(c,x,who,"cheer" if t>.98 else "pay","happy" if who=="priya" else "worried",f,.85,y=y+6,walk=t<.98)
        X(c,lab,170,y-200,50,CREAM,align="l")
    T(c,"Start dono ka: ₹2,500",960,110,80,CREAM,f,V(87,"ढाई"),"drop") if not d else T(c,"Priya ki kist ruki nahi!",960,110,92,GOLD,f,V(87,"प्रिया"),"stamp")
def s88(c,f):
    floor(c); hi=f>=L(89); st(c,420,"priya","think" if not hi else "cheer","confused" if not hi else "happy",f,1.65); k=V(88,"पाँच")
    if not hi: T(c,"Agar har mahine",1200,200,80,CREAM,f,L(88),"left"); T(c,"₹5,000?",1200,400,220,GOLD,f,k,"zoom"); [note(c,900+i*200,650+16*math.sin(f*.1+i),1.2,.1*math.sin(f*.05+i)) for i in range(4)]
    else:
        confetti(c,f) if f>=V(89,"साफ़") else None
        n=int(12*prog(f,L(89),V(89,"साफ़")))
        for i in range(12): x=860+(i%6)*170; y=290+(i//6)*160; c.rrect(x-70,y-64,x+70,y+64,14,TEAL if i<n else (40,60,70),DK,4); X(c,f"M{i+1}",x,y-24,36,CREAM,None); tick(c,x,y+24,.6) if i<n else None
        T(c,"1 saal mein SAAF!",1280,130,96,GOLD,f,V(89,"साफ़"),"stamp"); T(c,"Byaaj: lagbhag ₹10,000",1280,660,76,CREAM,f,V(89,"ब्याज"),"up")
def s90(c,f):
    rays(c,960,420,f,(120,255,200,18)); floor(c); z=V(90,"zero"); st(c,420,"priya","thumb","happy",f,1.6); bill(c,960,470,1.05,f); 
    if f>=V(90,"पूरा"): stamp(c,"POORA PAID",960,470,84,TEAL,f,V(90,"पूरा"),-14)
    T(c,"Sabse sasta raasta",960,80,70,CREAM,f,V(90,"सस्ता"),"drop") if f<z else T(c,"Byaaj = ₹0",1580,360,88,GOLD,f,z,"stamp")
    T(c,"0%",1580,560,180,TEAL,f,z+6,"pop")
def s91(c,f):
    floor(c); c.rrect(955,180,965,FL,2,GOLD); phone(c,480,390,1.3); phone(c,1440,390,1.3); T(c,"Wahi phone",960,100,80,CREAM,f,L(91),"drop"); st(c,800,"priya","cheer","happy",f,1.1) if f>=V(91,"पचास") else st(c,800,"priya","stand","smile",f,1.1); st(c,1120,"rahul","headhold" if f>=V(91,"लाख") else "stand","shock" if f>=V(91,"लाख") else "neutral",f,1.1,flip=True)
    if f>=V(91,"पचास"): tagp(c,480,750,1.1*pop(f,V(91,"पचास")),"₹50,000",(120,220,180),f)
    if f>=V(91,"लाख"): tagp(c,1440,750,1.1*pop(f,V(91,"लाख")),"₹1,44,000",(255,140,120),f)
# ---------------- CIBIL
def s92(c,f):
    floor(c); v=.82+.04*math.sin(f*.2); gauge(c,1180,640,400,v,f); st(c,360,"aman","think","confused",f,1.6,talk=True); T(c,"CIBIL score girta hai?",1000,130,92,GOLD,f,V(92,"CIBIL"),"drop"); T(c,"?",1700,300,240,CREAM,f,V(92,"गिरता"),"stamp"); bubble(c,"Sab poochhte hain",620,330,44,f,V(92,"सब"),(420,400)) if f<V(92,"क्या") else None
def s93(c,f):
    floor(c); cal(c,760,380,1.8,"Due Date","20",TEAL,130); k=V(93,"भर"); 
    if f>=k: tick(c,930,640,1.7*pop(f,k))
    st(c,320,"rahul","thumb","smile",f,1.4); b=box(c,1430,380,680,320,(20,60,70),f,V(93,"आम"),"right",TEAL)
    if b: X(c,"Time pe minimum",b[0],310,62,CREAM,None); T(c,"= late nahi",1430,430,90,GOLD,f,V(93,"late"),"stamp"); X(c,"(aam taur pe)",b[0],510,38,GREY,None)
def s94(c,f):
    spot(c,960,FL,400); floor(c); a=f*.12; x,y=1000,400; c.ell(x,y,150,150,(170,176,190),DK,8)
    for q in(0,math.pi/2): c.line([(x-100*math.cos(a+q),y-100*math.sin(a+q)),(x+100*math.cos(a+q),y+100*math.sin(a+q))],(60,64,76),28)
    T(c,"Par ek PECH hai!",960,130,110,RED,f,V(94,"पेच"),"stamp"); st(c,500,"aman","pointup","worried",f,1.5,talk=True); T(c,"!",1400,420,300,GOLD,f,L(94)+8,"zoom")
def s95(c,f):
    floor(c); fl=0 if f<V(95,"उधार") else 50/60*P(f,V(95,"उधार"),26); x0,y0,x1,y1=560,240,1360,740; c.rrect(x0,y0,x1,y1,40,(30,46,84),CREAM,8)
    if fl>.02: 
        top=y1-8-(y1-y0-16)*fl; pts=[(x0+10+i*(x1-x0-20)/20,top+7*math.sin(f*.15+i)) for i in range(21)]; c.poly(pts+[(x1-10,y1-30),(x1-34,y1-9),(x0+34,y1-9),(x0+10,y1-30)],RED)
    c.rrect(x0+70,y0+150,x0+170,y0+230,10,GOLD,DK,4); pill(c,"Limit ₹60,000",960,y0,52,GOLD,INK,f,V(95,"limit"),"drop"); T(c,"Udhaar ₹50,000",960,610,76,CREAM,f,V(95,"पचास"),"stamp")
    if f>=L(96): T(c,"80%+ bhari!",960,430,120,GOLD,f,V(96,"अस्सी"),"stamp")
    st(c,300,"aman","point","smile",f,1.3,talk=True); st(c,1640,"rahul","headhold" if f>=L(96) else "think","worried" if f>=L(96) else "neutral",f,1.3,flip=True)
def s97(c,f):
    floor(c); m=f>=L(98); hit=V(98,"सीधी") if m else 10**9; v=.8-.18*P(f,V(97,"दबाव"),20); 
    if f>=hit: v-=.36*P(f,hit,14)
    gauge(c,960,650,410,v+.01*math.sin(f*.4),f); T(c,"Score pe dabaav",1080,130,90,GOLD,f,V(97,"score"),"drop") if not m else T(c,"Minimum bhi chook gaye?",1080,120,84,RED,f,V(98,"minimum"),"drop")
    st(c,260,"rahul","headhold" if m else "shrug","shock" if f>=hit else "worried",f,1.5)
    if m and f>=V(98,"late"): pill(c,"Late fee bhi",1660,330,44,ORANGE,INK,f,V(98,"late"),"right")
    if f>=hit: pill(c,"Seedhi chot",1660,450,44,RED,CREAM,f,hit,"right")
    if not m: arrow(c,1560,300,1470,480,RED,14,P(f,V(97,"दबाव")))
def s99(c,f):
    floor(c); x=1250; c.rrect(x-210,FL-560,x+210,FL,20,(70,86,120),DK,7); c.rrect(x-150,FL-500,x+150,FL-340,10,(170,220,240),DK,5); X(c,"ATM",x,FL-420,90,NAVY,None); c.rrect(x-120,FL-250,x+120,FL-215,6,DK)
    k=V(99,"cash"); cash=f>=k
    for i in range(3):
        t=((f-k)/26-i*.35)
        if cash and t>0: note(c,x,FL-232+min(1,t)*110,1.1,0)
    if f>=V(99,"आग"): fire(c,640,FL,1.5*pop(f,V(99,"आग"),14),f); 
    g=V(99,"घी"); 
    if f>=g: c.poly([(560,250),(720,250),(700,360),(580,360)],GOLD,DK,5); X(c,"GHEE",640,305,46,INK,None); [c.ell(640+10*math.sin(i),370+((f*9+i*50)%250),12,18,(255,220,100)) for i in range(5)]
    T(c,"Ek aur galti!",960,130,96,RED,f,V(99,"गलती"),"stamp") if not cash else T(c,"Card se CASH nikaalna",960,130,96,RED,f,k,"stamp"); st(c,300,"aman","pointup","worried",f,1.2); st(c,1640,"rahul","pay","smile" if not cash else "happy",f,1.3,flip=True)
def s100(c,f):
    floor(c); run=f>=V(100,"ब्याज",1); meter(c,1390,400,1.8,f"₹{max(0,(f-V(100,'ब्याज',1)))*.7:.0f}" if run else "₹0",f,run); st(c,360,"rahul","headhold" if run else "shrug","shock" if run else "sad",f,1.5)
    pill(c,"Byaaj-free samay",780,220,48,GREY,INK,f,V(100,"ब्याज"),"left"); 
    if f>=V(100,"नहीं"): cross(c,780,220,1.4*pop(f,V(100,"नहीं")))
    T(c,"Byaaj usi din se",1390,690,70,RED,f,V(100,"उसी"),"up"); pill(c,"+ Fees alag",760,420,58,ORANGE,INK,f,V(100,"fees"),"pop"); note(c,760,600,1.5,.1*math.sin(f*.1))
# ---------------- STEPS
def s101(c,f):
    rays(c,500,420,f,(120,255,200,14)); floor(c); st(c,330,"aman","thumb" if f>V(101,"घबराओ") else "point","happy" if f>V(101,"घबराओ") else "smile",f,1.5,talk=True); T(c,"Ghabrao mat!",1150,140,104,GOLD,f,V(101,"घबराओ"),"stamp")
    for i in range(5):
        k=ent("up",f,V(101,"पाँच")+i*6)
        if k: x=700+i*240; y=FL-120-i*85; rr(c,x-105,y+k[1],x+105,FL+k[1],14,(TEAL,BLUE,PURP,PINK,ORANGE)[i]); X(c,str(i+1),x,y+52+k[1],84,CREAM)
    if f<V(101,"पाँच"): st(c,1150,"rahul","headhold","worried",f,1.2); web(c,1150,620,250)
def s102(c,f):
    floor(c); step(c,1,"Card ko aaraam do",f,L(102)); c.rrect(700,560,1300,FL-40,24,BROWN,DK,6); c.rrect(700,540,1300,660,30,(200,210,235),DK,5); card(c,1000,490,1.5,.03*math.sin(f*.06)); c.rrect(760,540,1300,680,40,(90,110,180),DK,5)
    for d in(-50,50): c.arc(1000+d,470,22,16,0,180,CREAM,7)
    for i in range(3): t=(f*.015+i/3)%1; X(c,"Z",1180+100*t,430-160*t,44+30*t,CREAM)
    k=V(102,"नया"); st(c,360,"priya","thumb","smile",f,1.3)
    if f>=k: bag(c,1600,560,1.5); cross(c,1690,470,1.5*pop(f,V(102,"बंद"))); T(c,"Naya kharcha band",1580,740,50,CREAM,f,k,"up")
def s103(c,f):
    floor(c); step(c,2,"Auto-pay check karo",f,L(103)); sw=V(103,"उसे"); phone(c,960,540,2.35,col=(236,242,248)); c.rrect(826,285,1094,800,20,(236,242,248)); X(c,"AUTO-PAY",960,340,50,NAVY,None)
    for i,(s,on) in enumerate((("Minimum Due",f<sw),("Total Due",f>=sw))):
        y=470+i*160; col=RED if i==0 else TEAL; c.rrect(836,y-60,1084,y+60,16,(255,255,255) if not on else mix(col,(255,255,255),.6),col if on else GREY,5); X(c,s,960,y-18,36,INK,None,maxw=215); c.ell(960,y+26,18,18,(255,255,255),col,5); c.ell(960,y+26,10,10,col) if on else None
    st(c,420,"priya","point" if f>=sw else "think","happy" if f>=sw else "confused",f,1.4); T(c,"Minimum pe set?",1480,420,70,RED,f,V(103,"minimum"),"right") if f<sw else T(c,"Total Due pe!",1480,600,90,GOLD,f,V(103,"total"),"stamp")
    if f>=V(103,"total"): tick(c,1480,440,2*pop(f,V(103,"total")))
def s104(c,f):
    floor(c); step(c,3,"Kist pakki rakho",f,L(104)); lock(c,1000,470,2.0+.05*math.sin(f*.2)); X(c,"₹2,500",1000,700,90,GOLD); k=V(104,"घटने"); st(c,420,"priya","pointup","angry" if f<k else "smile",f,1.5); 
    if f>=k: arrow(c,1480,330,1480,640,RED,22,P(f,k)); cross(c,1480,470,1.5*pop(f,V(104,"मत"))); T(c,"ghatne mat do",1480,740,54,CREAM,f,k,"up")
def s105(c,f):
    floor(c); step(c,4,"Bank se poochho",f,L(105)); bank(c,400,FL,1.1); st(c,840,"rahul","think" if f<V(105,"EMI") else "thumb","confused" if f<V(105,"EMI") else "smile",f,1.3,flip=True)
    b=box(c,1170,420,330,190,(120,34,48),f,V(105,"उधार"),"left"); 
    if b: X(c,"Card udhaar",b[0],385,48,CREAM,None); X(c,"zyada byaaj",b[0],455,42,GOLD,None)
    arrow(c,1350,420,1425,420,GOLD,16,P(f,V(105,"कम"))); b=box(c,1590,420,330,190,(18,100,90),f,V(105,"EMI"),"right",GOLD)
    if b: X(c,"EMI",b[0],385,70,CREAM,None); X(c,"kam byaaj",b[0],455,42,GOLD,None)
    if f>=V(105,"fees"): pill(c,"Fees + byaaj pehle jaano",1330,690,52,ORANGE,INK,f,V(105,"fees"),"up")
def s106(c,f):
    floor(c); step(c,5,"Sabse mehenga pehle",f,L(106)); k=V(106,"पहले"); hit=f>=k
    for i,(s,w,col) in enumerate((("Card 42%",760,RED),("Personal loan 15%",600,ORANGE),("Home loan 8%",460,TEAL))):
        y=330+i*180; t=IO(f,k+4,26) if i==0 and hit else 0; b=box(c,1180+1400*t,y+200*t*t,w,130,col,f,L(106)+8+i*6,"right"); 
        if b: X(c,s,b[0],b[1],60,CREAM,None)
    st(c,420+(330*P(f,k-6,10) if f>=k-6 else 0)*(0.3),"priya","pay" if hit else "think","angry" if hit else "neutral",f,1.5); X(c,"(udaaharan ke rate)",1500,800,34,GREY,None)
    if hit: T(c,"PEHLE YE!",700,330,80,GOLD,f,k,"stamp") if f>k+20 else None
# ---------------- MYTHS
def balloons(c,f,popped=0,at=None):
    for i in range(3):
        if i<popped: continue
        x=700+i*400; y=400+18*math.sin(f*.07+i*2); c.line([(x,y+150),(x+14*math.sin(f*.1),FL)],CREAM,4); c.ell(x,y,130,150,(RED,BLUE,PURP)[i],DK,6); X(c,str(i+1),x,y,130,CREAM); c.ell(x-46,y-60,22,32,(255,255,255,120))
def myth(c,f,n,a,b,k,txt,fact,fx=None):
    """balloon with the myth, popped at k, then fact"""
    floor(c); col=(RED,BLUE,PURP)[n-1]; done=f>=k; pill(c,f"Galatfehmi {n}",240,110,44,GOLD,INK,f,a,"left")
    if not done:
        s=1+.03*math.sin(f*.2); e=ent("up",f,a); x,y=1100,400+e[1]; c.line([(x,y+260),(x+20*math.sin(f*.1),FL)],CREAM,5); c.ell(x,y,470*s,280*s,col,DK,7); c.ell(x-230,y-190,60,26,(255,255,255,110))
        for i,l in enumerate(txt): X(c,l,x,y+(i-(len(txt)-1)/2)*92,74,CREAM,maxw=820)
        st(c,330,"rahul","thumb","happy",f,1.4)
    else:
        for i in range(14):
            t=prog(f,k,k+16); an=i*.45; r=120+700*ease_out(t)
            if t<1: c.poly([(1100+r*math.cos(an),400+r*.6*math.sin(an)),(1130+r*math.cos(an),430+r*.6*math.sin(an)),(1090+r*math.cos(an),440+r*.6*math.sin(an))],col)
        stamp(c,"GALAT!",1100,220,140,RED,f,k,-6)
        for i,(l,fk) in enumerate(fact): T(c,l,1100,470+i*120,80,(CREAM,GOLD)[i%2],f,fk,("left","stamp")[i%2],maxw=960)
        st(c,330,"rahul","shrug","confused",f,1.2); st(c,1790,"aman","point","smile",f,1.0,flip=True)
def s107(c,f):
    floor(c); rays(c,960,400,f,(200,180,255,16)); balloons(c,f); T(c,"3 Galatfehmiyan",1060,120,96,GOLD,f,V(107,"तीन"),"drop"); st(c,300,"aman","point","smile",f,1.5,talk=True)
def s108(c,f): myth(c,f,1,L(108),L(109),L(109),["Thoda udhaar baaki rakho,","CIBIL badhega"],[("Byaaj dena zaroori nahi",V(109,"ब्याज")),("Poora bill, time pe!",V(109,"bill"))])
def s110(c,f): myth(c,f,2,L(110),L(111),L(111),["Minimum due bhara,","udhaar chuk gaya"],[("Sirf late fee se chhutti",V(111,"late")),("Udhaar wahin baitha hai!",V(111,"उधार"))])
def s112(c,f):
    if f<L(113): myth(c,f,3,L(112),0,10**9,["Reward points se","byaaj nikal aata hai"],[]); return
    floor(c); pill(c,"Galatfehmi 3",240,110,44,GOLD,INK); T(c,"Zara hisaab lagao",960,120,80,CREAM,f,L(113),"drop") if f<L(115) else None
    k1,k2=V(113,"पाँच"),V(114,"सोलह") if f>=L(114) else 10**9; w=IO(f,k2,20)*.22 if f>=k2 else (-.12*IO(f,k1,14) if f>=k1 else 0)
    cx,cy=960,330; dx,dy=430*math.cos(w),430*math.sin(w); c.line([(cx,cy),(cx,FL)],(200,180,140),16); c.line([(cx-dx,cy-dy),(cx+dx,cy+dy)],GOLD,14); c.poly([(cx-90,FL),(cx+90,FL),(cx,FL-70)],(200,180,140),DK,4)
    for sg,lab,val,col,kk in((-1,"Reward","₹500",TEAL,k1),(1,"Byaaj","₹1,660",RED,k2)):
        x,y=cx+sg*dx,cy+sg*dy; c.line([(x,y),(x-110,y+170)],CREAM,4); c.line([(x,y),(x+110,y+170)],CREAM,4); c.poly([(x-160,y+170),(x+160,y+170),(x+100,y+215),(x-100,y+215)],(180,160,120),DK,4)
        if f>=kk: r=70 if sg<0 else 110; k=pop(f,kk); c.ell(x,y+165-r*.8*k,r*k*1.3,r*.8*k,col,DK,5); X(c,val,x,y+165-r*.8,50*k if sg<0 else 64*k,CREAM,None); X(c,lab,x,y+265,56,CREAM)
        else: X(c,"?",x,y+110,80,GREY)
    if f<L(114): T(c,"1% of ₹50,000",960,225,60,GOLD,f,V(113,"एक"),"pop")
    if f>=L(115): T(c,"Kisne kisko reward diya?",1040,110,84,GOLD,f,V(115,"किसने"),"stamp")
    st(c,220,"priya","think" if f<L(115) else "shrug","confused",f,1.2); st(c,1700,"rahul","thumb" if f<k2 else "headhold","smile" if f<k2 else "shock",f,1.2,flip=True)
# ---------------- TEST
def s116(c,f):
    rays(c,960,420,f,(220,200,255,22)); floor(c); T(c,"AAPKA TEST",960,320,190,GOLD,f,L(116),"stamp"); st(c,480,"aman","point","smile",f,1.2,talk=True); st(c,1440,"priya","cheer","happy",f,1.2,flip=True); bulb(c,960,640,1.2)
def s117(c,f):
    floor(c); bill(c,620,440,1.1,f,V(117,"बीस"),10**6,tot="₹20,000",mn="₹1,000"); k=V(117,"बारह"); x=1320; c.rrect(x-230,400,x+230,700,34,BROWN,DK,7); 
    if f>=k: [note(c,x-110+i*110,390-60*pop(f,k+i*4),1.3,.15*(i-1)) for i in range(3)]
    c.rrect(x-240,430,x+240,710,34,shade(BROWN,1.15),DK,7); T(c,"₹12,000",x,570,104,GOLD,f,k,"stamp"); T(c,"Aapke paas",x,200,70,CREAM,f,V(117,"आपके"),"right"); st(c,1690,"priya","think","confused",f,1.2,flip=True); st(c,180,"aman","point","smile",f,1.0); T(c,"Bill",620,64,50,CREAM,f,L(117),"drop") if False else None
def s118(c,f):
    floor(c); ans=f>=V(119,"सही") if f>=L(119) else False; confetti(c,f,24) if ans and f>=V(119,"बारह") else None; T(c,"Aap kya bharoge?" if not ans else "Byaaj sirf bache ₹8,000 pe",960,130,92,CREAM if not ans else GOLD,f,L(118) if not ans else (V(119,"ब्याज") if f>=V(119,"ब्याज") else 10**9),"drop")
    if ans and f<V(119,"ब्याज"): T(c,"Sahi jawaab!",960,130,100,GOLD,f,L(119),"stamp")
    for i,(s,x,k,kd) in enumerate((("A   ₹1,000",560,V(118,"minimum"),"left"),("B   ₹12,000",1360,V(118,"बारह"),"right"))):
        good=ans and i==1 and f>=V(119,"बारह"); bad=ans and i==0 and f>=V(119,"बारह"); b=box(c,x,400,660,240,TEAL if good else ((70,60,80) if bad else (70,60,150)),f,k,kd,GOLD if good else DK)
        if b: X(c,s,b[0],370,100 if i else 90,CREAM,None); X(c,"minimum due" if i==0 else "jitna ho sake",b[0],460,48,GREY if bad else GOLD,None)
        if good: tick(c,1705,290,1.3*pop(f,V(119,"बारह")))
        if bad: cross(c,905,290,1.3*pop(f,V(119,"बारह")))
    if not ans and f>V(118,"पूरे"): 
        pass
    st(c,560,"rahul","think" if not ans else "shrug","confused",f,1.0); st(c,1360,"priya","think" if not ans else "cheer","confused" if not ans else "happy",f,1.0,flip=True)
    c.arc(960,680,90,90,-90,-90+360*(1-prog(f,L(118),L(119))),GOLD,18) if not ans else T(c,"B",960,690,160,GOLD,f,V(119,"बारह"),"zoom")
def s120(c,f):
    floor(c); st(c,320,"aman","point","smile",f,1.4)
    for x,lab,val,h,col,k in((880,"₹1,000 bhara","₹665",520,RED,L(120)),(1400,"₹12,000 bhara","₹280",219,TEAL,V(120,"दो"))):
        if f>=k: hh=h*P(f,k,18); rr(c,x-160,FL-hh,x+160,FL,16,col); T(c,val,x,FL-hh-62,100,GOLD,f,k,"pop"); X(c,lab,x,FL-50,40,CREAM)
        else: rr(c,x-160,FL-30,x+160,FL,10,(255,255,255,24),(255,255,255),2)
    T(c,"Mahine ka byaaj",1140,100,66,CREAM,f,L(120),"drop"); T(c,"aadhe se kam!",1440,430,84,GOLD,f,V(120,"आधे"),"stamp")
def s121(c,f):
    floor(c); rays(c,420,400,f,(255,255,255,10)); cut=f>=L(122); fin=f>=V(122,"लापरवाही") if cut else False
    st(c,420,"dadaji","pointup","smile",f,1.6,talk=True)
    if not cut:
        k=V(121,"चाकू"); t=IO(f,k,16); x,y=1080,440
        card(c,x,y,1.8,-.1) if t<.5 else None
        if t>=.5: c.poly([(820,470),(1180,380),(1200,430),(1180,470)],(220,226,236),DK,6); c.rrect(1180,385,1430,465,20,BLUE,DK,6); c.rrect(1220,405,1290,445,6,GOLD)
        T(c,"Card = chaaku",1080,160,100,GOLD,f,k,"stamp"); T(c,"Dadaji ki baat",1080,160,80,CREAM,f,L(121),"drop") if f<k else None; st(c,1660,"rahul","think","confused",f,1.3,flip=True)
    else:
        a=abs(math.sin(f*.25)) if not fin else .0; c.rrect(780,690,1400,740,10,(200,150,100),DK,5); c.rrect(820,740,850,FL,2,BROWN,DK,4); c.rrect(1330,740,1360,FL,2,BROWN,DK,4); 
        for i in range(5): c.ell(850+i*70,672,34,28,ORANGE,DK,4); c.ell(850+i*70,672,16,12,(255,190,110))
        c.poly([(960,560-110*a),(1250,540-110*a),(1250,590-110*a),(970,610-110*a)],(220,226,236),DK,5); c.rrect(1250,535-110*a,1440,592-110*a,18,BLUE,DK,5)
        if not fin: T(c,"Sambhaal ke = sabzi",1080,160,88,TEAL,f,V(122,"सब्ज़ी"),"left"); st(c,1640,"rahul","pay","smile",f,1.3,flip=True)
        else: T(c,"Laaparwaahi = ungli!",1080,160,88,RED,f,V(122,"उंगली"),"stamp"); j=st(c,1640,"rahul","headhold","shock",f,1.3,flip=True); T(c,"Aah!",1500,420,76,RED,f,V(122,"उंगली"),"pop")
def s123(c,f):
    floor(c); st(c,230,"aman","point","smile",f,1.35,talk=True); T(c,"Poori kahaani, 3 line mein",1080,110,80,CREAM,f,L(123),"drop")
    for i,(s,u,k,col) in enumerate((("Minimum due = late fee bachi,","byaaj nahi",V(124,"minimum"),RED),("Poora bill time pe =","credit card dost",V(125,"पूरा"),TEAL),("Phans gaye? Kist","ghatne mat do",V(126,"फँस"),PINK))):
        y=270+i*215; t=prog(f,k,k+10); sx=abs(math.cos((1-ease_out(t))*math.pi/2)) if f>=k else 0
        if f<k: c.rrect(520,y-90,1720,y+90,24,(255,255,255,14),(255,255,255),2); X(c,str(i+1),600,y,90,GREY); continue
        c.rrect(1120-600*sx,y-90,1120+600*sx,y+90,24,col,DK,5); 
        if sx>.6: X(c,str(i+1),600,y,100,CREAM); X(c,s,1170,y-34,54,CREAM,maxw=960); X(c,u,1170,y+36,64,(255,226,130))
def s127(c,f):
    floor(c); k=V(127,"total"); mi=f>=V(127,"minimum") and f<k; bill(c,960,490,1.12,f,hl="Minimum Due" if mi else ("Total Due" if f>=k else None)); 
    for d in(-1,1): ex=960+d*540; c.ell(ex,370,140,92,CREAM,DK,6); ly=372 if f>=k else (400 if mi else 340); c.ell(ex-d*56,ly,46,46,(60,100,150)); c.ell(ex-d*56,ly,22,22,DK)
    if mi or f>=k: cross(c,1215,592,1.1*pop(f,V(127,"नहीं"))) if f>=V(127,"नहीं") else None
    if f>=k: tick(c,1215,447,1.1*pop(f,k)); T(c,"TOTAL DUE pe nazar!",960,85,74,GOLD,f,k,"drop")
    st(c,240,"priya","point","smile",f,1.1); st(c,1680,"rahul","point","smile",f,1.1,flip=True)
def s128(c,f):
    floor(c); k=V(128,"comment"); b=box(c,1120,400,1100,480,PAPER,f,L(128),"right"); x=b[0]
    if f<k-20: X(c,"Aapke card ka",x,280,70,INK,None); X(c,"mahine ka byaaj?",x,370,70,INK,None); X(c,f"{[2.5,3,3.5,3.75][(f//8)%4]}% ?",x,520,130,RED,None)
    else:
        X(c,"Comments",x-460,220,50,GREY,None,align="l"); c.ell(x-450,340,44,44,PINK,DK,4); s="Mera byaaj ___ % hai"; n=int(len(s)*prog(f,k-14,k+26)); c.rrect(x-370,290,x+470,390,40,(230,224,206),DK,3); X(c,s[:n]+("|" if (f//8)%2 else ""),x-330,340,56,INK,None,align="l"); heart(c,x-420,520,2.6); X(c,"Bill dekho, phir likho",x+20,520,60,NAVY,None)
    st(c,320,"aman","point" if f<k else "thumb","smile",f,1.5,talk=True)
def s129(c,f):
    rays(c,960,400,f,(255,220,120,22)); floor(c); confetti(c,f,30); folder(c,960,300,1.05,"CASE FILE","Minimum Due"); stamp(c,"CASE CLOSED",960,300,110,TEAL,f,L(129),-10)
    for i,(w,x,p) in enumerate((("rahul",190,"wave"),("priya",430,"cheer"),("dadaji",1490,"wave"),("aman",1730,"thumb"))): st(c,x,w,p,"happy",f,1.1,flip=i>1)
    b=V(129,"video"); pill(c,"Sirf jaankari ke liye, financial advice nahi",960,620,42,(16,28,52),CREAM,f,b,"up"); T(c,"Money Simply Told",960,760,90,GOLD,f,V(129,"मिलते"),"pop") 

SC=[(0,s0,"night"),(1,s1,"alert"),(2,s2,"dark"),(3,s3,"night"),(4,s4,"case"),(5,s5,"home"),(6,s6,"night"),(7,s7,"diwali"),(8,s8,"quiz"),(9,s9,"quiz"),(11,s11,"safe"),(12,s12,"night"),(13,s13,"home"),(14,s14,"night"),(17,s17,"home"),(18,s18,"alert"),(19,s19,"sea"),(20,s20,"night"),(22,s22,"case"),(23,s23,"case"),(24,s24,"night"),(26,s26,"alert"),(27,s27,"sea"),(28,s28,"dark"),(29,s29,"safe"),(31,s29,"alert"),(32,s32,"home"),(33,s33,"quiz"),(34,s34,"night"),(35,s35,"home"),(36,s36,"night"),(37,s37,"safe"),
 (38,s38,"case"),(39,s39,"diwali"),(40,s40,"diwali"),(41,s41,"night"),(42,s42,"night"),(44,s44,"dark"),(45,s42,"alert"),(46,s46,"case"),(48,s48,"sea"),(50,s50,"night"),(51,s50,"home"),(52,s52,"case"),(53,s53,"home"),(54,s53,"safe"),(55,s53,"alert"),(56,s56,"night"),(57,s57,"case"),(59,s59,"dark"),(60,s60,"case"),
 (61,s61,"home"),(62,s62,"case"),(63,s63,"home"),(64,s64,"night"),(66,s66,"case"),(67,s67,"home"),(68,s68,"night"),(72,s72,"gold"),(73,s73,"quiz"),(75,s75,"alert"),(76,s76,"case"),(77,s77,"diwali"),(78,s78,"alert"),(79,s78,"night"),(80,s80,"gold"),(81,s81,"dark"),(82,s82,"home"),(83,s83,"night"),(84,s84,"gold"),(85,s85,"safe"),(86,s86,"night"),(87,s87,"case"),(88,s88,"home"),(89,s88,"safe"),(90,s90,"safe"),(91,s91,"night"),
 (92,s92,"quiz"),(93,s93,"safe"),(94,s94,"dark"),(95,s95,"night"),(97,s97,"case"),(98,s97,"alert"),(99,s99,"dark"),(100,s100,"alert"),(101,s101,"safe"),(102,s102,"home"),(103,s103,"night"),(104,s104,"gold"),(105,s105,"safe"),(106,s106,"case"),(107,s107,"quiz"),(108,s108,"home"),(109,s108,"safe"),(110,s110,"night"),(111,s110,"alert"),(112,s112,"home"),(113,s112,"case"),(116,s116,"quiz"),(117,s117,"night"),(118,s118,"quiz"),(120,s120,"safe"),(121,s121,"home"),(123,s123,"night"),(127,s127,"case"),(128,s128,"home"),(129,s129,"gold")]
CUT=[L(a) for a,_,_ in SC]
# sentence-level caption chunks timed on the spoken words
def chunks(i):
    import re
    w=CAPS[i].split(); ws=LW[i]; t0,t1=ws[0][1],ws[-1][2]
    out=[];cur=[]
    for x in w:
        cur.append(x)
        if len(cur)>=7 or (x[-1] in ".,?!" and len(cur)>=3): out.append(cur);cur=[]
    if cur:
        if out and len(cur)<=2 and len(out[-1])+len(cur)<=8: out[-1]+=cur
        else: out.append(cur)
    # match phrase ends by punctuation order in both versions where possible
    cp=[k for k,x in enumerate(w) if x[-1] in ".,?!"]; vp=[k for k,x in enumerate(ws) if x[0][-1] in ".,?!।"]
    pos=0;res=[]
    def vt(ci):                                        # time where caption word ci starts
        if ci==0: return t0
        if ci-1 in cp and len(cp)==len(vp): return ws[min(len(ws)-1,vp[cp.index(ci-1)]+1)][1]
        # interpolate inside the punctuation segment
        a=0;va=0;b=len(w);vb=len(ws)
        if len(cp)==len(vp):
            for p,q in zip(cp,vp):
                if p+1<=ci: a,va=p+1,q+1
                else: b,vb=p+1,q+1; break
        j=va+(ci-a)*(vb-va)/max(1,b-a); return ws[min(len(ws)-1,int(round(j)))][1]
    for o in out: res.append([vt(pos)," ".join(o)]); pos+=len(o)
    return [(t,(res[k+1][0] if k+1<len(res) else t1),s) for k,(t,s) in enumerate(res)]
CH=[x for i in range(NL) for x in chunks(i)]
CH=[(a,min(b+.6,CH[k+1][0]) if k+1<len(CH) else b+1,s) for k,(a,b,s) in enumerate(CH)]
def caption(c,f):
    t=(f+2)/30
    for a,b,s in CH:
        if a<=t<b:
            X(c,"",960,965,60,CREAM,DK,6,runs=[(w+(" " if k<len(s.split())-1 else ""),GOLD if any(ch.isdigit() for ch in w) else CREAM) for k,w in enumerate(s.split())],maxw=1640); return
def frame(f):
    k=max(i for i,x in enumerate(CUT) if x<=f); ln,fn,th=SC[k]; s0_=CUT[k]; s1_=CUT[k+1] if k+1<len(CUT) else N
    c=Canvas(th)
    i=max(j for j in range(NL) if L(j)<=f); p=prog(f,L(i),L(i+1)); z=1+.045*(ease_io(p) if (i%2==0) else 1-ease_io(p)); c.cam=(W/2,460,z); c.cam=(W/2,460+ (80/1.0),z) if False else (W/2,H/2,z)
    parts(c,f); fn(c,f)
    d=f-s0_
    if k and d<4: c.dim(.35*(1-d/4),(255,250,235))
    c.cam=(W/2,H/2,1.0)
    c.d.rectangle([0,905*SS,W*SS,1025*SS],fill=(6,10,20,120))
    if not(3<=ln<=3): X(c,"Money Simply Told",1890,32,26,(200,206,220),None,align="r")
    caption(c,f); return c.final()
