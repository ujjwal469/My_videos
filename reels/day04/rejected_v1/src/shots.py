from base import *
GRY=(.62,.66,.74);STEEL=(.45,.5,.6);ORG=(1,.55,.15);TEAL=(.1,.6,.65);BLU=(.2,.45,.95)
def safe(c,x,y,s=1,glow=0,amt=None,shut=0,chain=0,t=0):
    c.save();c.translate(x,y);c.scale(s,s)
    if glow>0:
        g=cairo.RadialGradient(0,0,40,0,0,420);g.add_color_stop_rgba(0,1,.9,.4,.7*glow);g.add_color_stop_rgba(1,1,.9,.4,0);c.set_source(g);c.paint()
    rr(c,-230,-250,460,500,36);fs(c,STEEL,w=14);rr(c,-196,-216,392,432,24);fs(c,(.25,.28,.36),w=8)
    # inside: notes
    for i in range(6):note(c,-90+(i%3)*90,120-(i//3)*70-i*6,(i-2.5)*.08,1.0)
    if amt:text(c,amt,0,-100,84,YEL,INK,18,maxw=360)
    # door (shut from 0..1 swings over the inside)
    if shut>0:
        w=392*shut;rr(c,-196,-216,w,432,24);fs(c,(.52,.57,.67),w=10)
        if shut>.9:
            circ(c,-196+w/2,0,70);fs(c,GRY,w=10);
            for k in range(8):a=k*math.pi/4+t*2;c.move_to(-196+w/2+50*math.cos(a),50*math.sin(a));c.line_to(-196+w/2+66*math.cos(a),66*math.sin(a));col(c,INK);c.set_line_width(6);c.stroke()
    if chain>0:
        for d in(-1,1):
            for k in range(9):
                q=k/8;px=lerp(-260,260,q);py=d*lerp(-200,200,q)*chain
                ell(c,px,py,30,18);col(c,(.8,.8,.85));c.set_line_width(10);c.stroke_preserve();col(c,INK);c.set_line_width(4);c.stroke()
    rr(c,-200,250,80,30,8);fs(c,INK,w=0);rr(c,120,250,80,30,8);fs(c,INK,w=0)
    c.restore()
def padlock(c,x,y,s=1,shut=1):
    if s<.02:return
    c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(1)
    sh=lerp(-60,0,shut)
    col(c,WHT);c.set_line_width(58);c.new_sub_path();c.arc(0,-60+sh,80,math.pi,0);c.stroke()
    col(c,INK);c.set_line_width(44);c.new_sub_path();c.arc(0,-60+sh,80,math.pi,0);c.stroke()
    col(c,GRY);c.set_line_width(26);c.new_sub_path();c.arc(0,-60+sh,80,math.pi,0);c.stroke()
    rr(c,-130,-70,260,210,30);fs(c,YEL,w=12);circ(c,0,20,24);col(c,INK);c.fill();c.rectangle(-9,20,18,60);c.fill()
    c.restore()
def cal(c,x,y,s=1,top="DEC",big="31",r=0,red=RED):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-180,-200,360,400,30);fs(c,WHT,w=12);rr(c,-180,-200,360,120,30);fs(c,red,w=12)
    col(c,red);c.rectangle(-174,-110,348,30);c.fill()
    text(c,top,0,-140,70,WHT,ow=0,maxw=320);text(c,big,0,70,200,INK,ow=0,maxw=320)
    for xx in(-90,90):rr(c,xx-14,-236,28,80,14);fs(c,INK,w=0)
    c.restore()
def key(c,x,y,s=1,r=0,lab="ITR"):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s)
    c.move_to(60,-26);c.line_to(330,-26);c.line_to(330,26);c.line_to(290,26);c.line_to(290,70);c.line_to(250,70);c.line_to(250,26);c.line_to(210,26);c.line_to(210,60);c.line_to(175,60);c.line_to(175,26);c.line_to(60,26);c.close_path();fs(c,YEL,w=11)
    circ(c,0,0,110);fs(c,YEL,w=12);circ(c,0,0,58);fs(c,(1,.93,.6),w=8);text(c,lab,0,0,50,INK,ow=0)
    c.restore()
def laptop(c,x,y,s=1,scr=(.35,.75,1),lab=None):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-170,-230,340,230,18);fs(c,INK,WHT,9);rr(c,-150,-212,300,192,8);fs(c,scr,w=0)
    if lab:text(c,lab,0,-116,54,WHT,INK,10,maxw=270)
    c.move_to(-210,0);c.line_to(210,0);c.line_to(240,34);c.line_to(-240,34);c.close_path();fs(c,GRY,w=9);c.restore()
def desk(c,y=1060):
    rr(c,90,y,900,40,10);fs(c,(.6,.36,.22),w=10);col(c,INK);c.set_line_width(14);c.move_to(150,y+40);c.line_to(150,1290);c.move_to(930,y+40);c.line_to(930,1290);c.stroke()
def slip(c,x,y,s=1,r=0,title="SALARY",amt="₹6 LAKH",k=(.85,.95,1)):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-200,-140,400,280,20);fs(c,k,w=11);text(c,title,0,-80,52,INK,ow=0)
    for i in range(2):col(c,(.6,.6,.7));rr(c,-150,-30+i*36,300,14,7);c.fill()
    text(c,amt,0,92,74,RED,WHT,10,maxw=360);c.restore()
def scissors(c,x,y,s=1,o=.5,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.set_line_cap(1)
    for d in(-1,1):
        c.save();c.rotate(d*o*.5);c.move_to(0,0);c.line_to(240,-d*10);c.line_to(250,d*4);c.line_to(0,d*22);c.close_path();fs(c,GRY,w=9)
        circ(c,-90,d*55,46);col(c,RED);c.set_line_width(26);c.stroke_preserve();col(c,INK);c.set_line_width(6);c.stroke();c.restore()
    circ(c,0,0,12);fs(c,INK,w=0);c.restore()
def stamp(c,x,y,s,txt,k=RED,r=-.12,w=560,h=200,size=130):
    if s<.02:return
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);rr(c,-w/2,-h/2,w,h,26);col(c,WHT);c.fill_preserve();col(c,k);c.set_line_width(18);c.stroke()
    rr(c,-w/2+20,-h/2+20,w-40,h-40,16);c.set_line_width(5);c.stroke();text(c,txt,0,0,size,k,ow=0,maxw=w-70);c.restore()
def calc(c,x,y,s=1,disp="?"):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-150,-210,300,420,30);fs(c,(.3,.32,.42),w=12);rr(c,-118,-180,236,100,12);fs(c,(.7,.95,.75),w=7);text(c,disp,0,-130,64,INK,ow=0,maxw=210)
    for i in range(9):rr(c,-112+(i%3)*80,-50+(i//3)*80,64,60,12);fs(c,WHT if i!=8 else ORG,w=6)
    c.restore()
def confetti(c,t,n=40,seed=1):
    rd=random.Random(seed)
    for i in range(n):
        x=(rd.random()*1080+math.sin(t*2+i)*40)%1080;y=(rd.random()*1600+t*(260+rd.random()*200))%1500+150
        c.save();c.translate(x,y);c.rotate(t*3+i);col(c,[YEL,RED,BLU,GRN,PUR,WHT][i%6]);c.rectangle(-12,-6,24,12);c.fill();c.restore()
def spot(c,x,y,r=420,a=.85):
    c.save();col(c,INK,a);c.rectangle(0,0,W,H);c.new_sub_path();c.arc(x,y,r,0,2*math.pi);c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.fill();c.restore()
def sofa(c,x=540,y=1290):
    rr(c,x-360,y-230,720,140,40);fs(c,(.55,.3,.75),w=10);rr(c,x-380,y-120,760,120,30);fs(c,(.65,.4,.85),w=10)
    for d in(-1,1):rr(c,x+d*360-50,y-180,100,180,30);fs(c,(.5,.25,.7),w=10)
def friend(c,x,y,s=1,*a,f="smile",t=0,**k):return man(c,x,y,s,*a,f=f,t=t,cap=ORG,**k)
def client(c,x,y,s=1,*a,f="smile",t=0,**k):
    h=man(c,x,y,s,*a,f=f,t=t,cap=None,**k)
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,-330);c.line_to(-16,-300);c.line_to(0,-220);c.line_to(16,-300);c.close_path();fs(c,BLU,w=6);c.restore();return h
