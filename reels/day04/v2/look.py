# Day 4 v2 "premium stickman" look: bigger expressive characters, clean frames, one idea per frame.
import cairo,math,random
W,H=1080,1920
INK=(.12,.11,.2);WHT=(1,1,1);YEL=(1,.8,.18);RED=(.95,.27,.3);GRN=(.18,.72,.45);BLU=(.22,.47,.98);PINK=(1,.45,.7)
SKIN=(1,.97,.93);BLUSH=(1,.55,.6);HAIR=(.2,.12,.1)
cl=lambda v,a=0.,b=1.:max(a,min(b,v))
def col(c,k,a=1):c.set_source_rgba(*k,a)
def rr(c,x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def circ(c,x,y,r):c.new_sub_path();c.arc(x,y,r,0,2*math.pi)
def ell(c,x,y,a,b):c.save();c.translate(x,y);c.scale(max(a,.1),max(b,.1));c.new_sub_path();c.arc(0,0,1,0,2*math.pi);c.restore()
def fill(c,k,a=1):col(c,k,a);c.fill()
def fs(c,f,o=INK,w=8):col(c,f);c.fill_preserve();col(c,o);c.set_line_width(w);c.stroke()
def font(c,s,b=True):c.select_font_face("Poppins",0,1 if b else 0);c.set_font_size(s)
def text(c,s,x,y,size,f=WHT,al="c",shadow=.35,ow=0,o=INK,maxw=None,rot=0):
    font(c,size);e=c.text_extents(s)
    if maxw and e.x_advance>maxw:size*=maxw/e.x_advance;font(c,size);e=c.text_extents(s)
    c.save();c.translate(x,y);c.rotate(rot);x0=-e.x_advance/2 if al=="c" else (0 if al=="l" else -e.x_advance)
    if shadow:c.move_to(x0+5,size*.35+7);c.text_path(s);col(c,(0,0,0),shadow);c.fill()
    c.move_to(x0,size*.35);c.text_path(s)
    if ow:c.set_line_join(1);col(c,o);c.set_line_width(ow);c.stroke_preserve()
    col(c,f);c.fill();c.restore();return e.x_advance
def grad(c,a,b,x0=0,y0=0,x1=0,y1=H):
    g=cairo.LinearGradient(x0,y0,x1,y1);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def glow(c,x,y,r,k,a):
    g=cairo.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*k,a);g.add_color_stop_rgba(1,*k,0);c.set_source(g);c.paint()
def vignette(c,a=.45):
    g=cairo.RadialGradient(540,900,500,540,900,1250);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,a);c.set_source(g);c.paint()
def pill(c,x,y,txt,size,bgk,fg=WHT,pad=34):
    font(c,size);e=c.text_extents(txt);w=e.x_advance+2*pad;h=size*1.7
    rr(c,x-w/2+4,y-h/2+8,w,h,h/2);fill(c,(0,0,0),.25);rr(c,x-w/2,y-h/2,w,h,h/2);fill(c,bgk);text(c,txt,x,y,size,fg,shadow=0)
def ik(a,b,L,s):
    dx,dy=b[0]-a[0],b[1]-a[1];d=math.hypot(dx,dy) or 1
    if d>2*L:k=2*L/d;b=(a[0]+dx*k,a[1]+dy*k);dx*=k;dy*=k;d=2*L
    h=math.sqrt(max(0,L*L-d*d/4));return (a[0]+dx/2-dy/d*h*s,a[1]+dy/2+dx/d*h*s),b
# ---------------- character ----------------
def face(c,k,t,look=(0,0)):
    lx,ly=look
    # cheeks
    for s in(-1,1):ell(c,s*52,28,20,12);fill(c,BLUSH,.45)
    # eyes
    for s in(-1,1):
        ex=s*34
        if k in("joy","laugh"):
            c.set_line_width(9);c.set_line_cap(1);col(c,INK);c.new_sub_path();c.arc(ex,-2,15,math.pi*1.1,math.pi*1.9);c.stroke();continue
        big=1.25 if k=="shock" else 1
        ell(c,ex,-4,16*big,20*big);fs(c,WHT,INK,6)
        circ(c,ex+lx*6,-2+ly*6,9*big);fill(c,INK);circ(c,ex+lx*6+3,-6+ly*6,3.5);fill(c,WHT)
    # brows
    c.set_line_width(9);c.set_line_cap(1);col(c,INK)
    for s in(-1,1):
        if k=="shock":c.move_to(s*18,-46);c.curve_to(s*26,-58,s*42,-58,s*50,-48)
        elif k in("worry","sad"):c.move_to(s*16,-44);c.line_to(s*48,-34)
        elif k=="think":
            dy=-10 if s>0 else 0;c.move_to(s*18,-38+dy);c.line_to(s*48,-42+dy)
        elif k=="smug":c.move_to(s*16,-36);c.line_to(s*48,-42)
        else:c.move_to(s*18,-38);c.curve_to(s*26,-48,s*40,-48,s*48,-40)
        c.stroke()
    # mouth
    if k=="talk" or k=="explain":
        o=.35+.65*abs(math.sin(t*13));ell(c,0,40,18,6+14*o);fs(c,(.55,.12,.18),INK,6)
    elif k in("joy","laugh"):
        c.move_to(-30,30);c.curve_to(-20,70,20,70,30,30);c.close_path();fs(c,(.55,.12,.18),INK,6)
        c.move_to(-22,33);c.line_to(22,33);c.line_to(18,42);c.line_to(-18,42);c.close_path();fill(c,WHT)
    elif k=="shock":ell(c,0,46,16,22);fs(c,(.55,.12,.18),INK,6)
    elif k in("worry","sad"):c.move_to(-22,48);c.curve_to(-10,36,10,36,22,48);col(c,INK);c.set_line_width(8);c.stroke()
    elif k=="think":c.move_to(-14,42);c.line_to(20,36);col(c,INK);c.set_line_width(8);c.stroke()
    else:c.move_to(-24,34);c.curve_to(-12,50,12,50,24,34);col(c,INK);c.set_line_width(8);c.stroke()
def person(c,x,y,s,who,k="smile",t=0,hl=(-90,150),hr=(90,150),fl=(-40,0),fr=(40,0),flip=1,rot=0,bob=0,look=(0,0),prop=None):
    c.save();ell(c,x,y+8,95*s,18*s);fill(c,(0,0,0),.2);c.restore()
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s);c.set_line_cap(1);c.set_line_join(1)
    shirt=BLU if who=="R" else PINK
    hip=(0,-200+bob);sh=(0,-380+bob)
    legs=[];arms=[]
    for q,sg in((fl,1),(fr,-1)):kn,e=ik((hip[0]+sg*-18,hip[1]),q,105,sg);legs.append(((hip[0]+sg*-18,hip[1]),kn,e))
    for q,sg in((hl,1),(hr,-1)):a=(sh[0]-sg*48,sh[1]+20);kn,e=ik(a,(a[0]+q[0],a[1]+q[1]),100,sg);arms.append((a,kn,e))
    def limbs(L,wd,k):
        col(c,k);c.set_line_width(wd)
        for a,b,e in L:c.move_to(*a);c.line_to(*b);c.line_to(*e);c.stroke()
    limbs(legs,40,WHT);limbs(legs,22,INK)
    for a,b,e in legs:ell(c,e[0]+(14 if e[0]>=0 else -14),e[1]-4,34,16);fs(c,INK,WHT,6)
    # shirt
    c.move_to(-62,sh[1]);c.curve_to(-70,sh[1]+60,-62,hip[1]-40,-56,hip[1]+12);c.line_to(56,hip[1]+12);c.curve_to(62,hip[1]-40,70,sh[1]+60,62,sh[1]);c.curve_to(30,sh[1]-22,-30,sh[1]-22,-62,sh[1]);c.close_path()
    col(c,WHT);c.set_line_width(16);c.stroke_preserve();fs(c,shirt,INK,8)
    c.move_to(-24,sh[1]-8);c.curve_to(-10,sh[1]+22,10,sh[1]+22,24,sh[1]-8);col(c,INK,.5);c.set_line_width(6);c.stroke()
    limbs(arms,40,WHT);limbs(arms,22,INK)
    for a,b,e in arms:circ(c,e[0],e[1],19);fs(c,SKIN,INK,6)
    # head
    hy=-490+bob;circ(c,0,hy,108);fill(c,WHT);circ(c,0,hy,95);fs(c,SKIN,INK,9)
    c.save();c.translate(0,hy+10);face(c,k,t,look);c.restore()
    if who=="R":
        c.move_to(-98,hy-30);c.curve_to(-94,hy-140,94,hy-140,98,hy-30);c.close_path();fs(c,BLU,INK,9)
        c.move_to(40,hy-44);c.curve_to(110,hy-52,160,hy-36,170,hy-22);c.curve_to(120,hy-24,70,hy-26,40,hy-24);c.close_path();fs(c,(.15,.35,.85),INK,8)
        circ(c,0,hy-128,10);fs(c,(.15,.35,.85),INK,5)
    else:
        circ(c,0,hy-110,48);fs(c,HAIR,INK,8)
        c.move_to(-100,hy+10);c.curve_to(-112,hy-130,112,hy-130,100,hy+10);c.curve_to(70,hy-60,20,hy-74,-10,hy-56);c.curve_to(-40,hy-70,-80,hy-50,-100,hy+10);c.close_path();fs(c,HAIR,INK,8)
        c.save();c.translate(46,hy-132)
        for d in(-1,1):c.move_to(0,0);c.line_to(d*36,-24);c.line_to(d*36,24);c.close_path();fs(c,PINK,INK,6)
        circ(c,0,0,10);fs(c,PINK,INK,5);c.restore()
    c.restore()
    return [(x+flip*s*e[0],y+s*e[1]) for a,b,e in arms]
