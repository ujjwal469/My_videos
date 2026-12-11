import cairo,json,math,random
W,H,FPS=1080,1920,30
D=json.load(open("work/t.json"));CH=D["chunks"];LN=D["lines"];N=round(D["dur"]*FPS)
T=lambda k:CH[k]["w"][0][1]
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
def brows(c,k,t):
    col(c,INK);c.set_line_width(7);c.set_line_cap(1)
    for s in(-1,1):
        if k=="shock":c.move_to(s*14,-32);c.curve_to(s*22,-42,s*34,-42,s*42,-34)
        elif k=="sad":c.move_to(s*12,-25);c.line_to(s*40,-18)
        elif k=="angry":continue
        elif k=="think":c.move_to(s*12,-23-(10 if s>0 else 0));c.line_to(s*38,-27-(10 if s>0 else 0))
        elif k=="talk":dy=4*math.sin(t*9);c.move_to(s*12,-23+dy);c.curve_to(s*20,-29+dy,s*30,-29+dy,s*38,-23+dy)
        else:c.move_to(s*12,-23);c.curve_to(s*20,-31,s*30,-31,s*38,-23)
        c.stroke()
def face(c,k,r=68,t=0):
    brows(c,k,t);col(c,INK);bl=(t%2.7)<.1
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
    c.save();ell(c,x,y+6,80*s,16*s);col(c,INK,.18);c.fill();c.restore()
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
def poof(c,x,y,p,s=1):
    if not 0<p<1:return
    for i in range(9):
        a=i*.7;d=170*s*eo(p);circ(c,x+d*math.cos(a),y+d*math.sin(a),60*s*(1-p)+4);col(c,WHT,1-p*.5);c.fill()
def qm(c,x,y,s,t):text(c,"?",x,y,s,YEL,INK,26,rot=.1*math.sin(t*6))
def night(c,t,a=NIGHT,b=(.3,.18,.5)):
    bg(c,a,b);rd=random.Random(3)
    for i in range(26):circ(c,rd.random()*1080,220+rd.random()*800,3+2*math.sin(t*3+i));col(c,WHT,.6);c.fill()
    floor(c,(.2,.14,.36))
