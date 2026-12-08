import json, math, wave, functools
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import folk2d.draw as fd
from folk2d.draw import *
W, H, SS = 1920, 1080, 2
FL = 850                                  # floor y
NAVY=(28,52,88); NAVY2=(12,24,44); CREAM=(250,244,230); GOLD=(237,185,72); TEAL=(40,160,130); RED=(226,86,70); GREY=(150,162,182)
PINK=(200,80,130); BLUE=(70,140,210); INK=(30,24,28); PAPER=(248,240,220); DK=(10,16,30); PURP=(120,90,180); ORANGE=(236,140,60); BROWN=(140,92,58)
THEMES={"night":((30,56,96),(10,20,38)),"case":((58,42,40),(16,14,22)),"home":((66,46,84),(22,18,40)),"diwali":((62,30,76),(20,12,36)),"alert":((104,32,42),(28,12,22)),
        "safe":((18,84,84),(8,30,40)),"sea":((34,96,140),(8,26,54)),"gold":((92,66,30),(26,18,18)),"dark":((14,18,30),(4,6,12)),"quiz":((50,40,110),(16,14,44))}
@functools.lru_cache(None)
def bgimg(th):
    a,b=THEMES[th]; yy,xx=np.mgrid[0:540,0:960]; t=(yy/540)[...,None]
    im=np.array(a)*(1-t)+np.array(b)*t
    d=np.sqrt(((xx-480)/520)**2+((yy-230)/420)**2)[...,None]
    im=im*(1.12-0.42*np.clip(d,0,1.3))
    im+=np.random.default_rng(1).uniform(-.6,.6,im.shape)
    return Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((W*SS,H*SS),Image.BICUBIC)
class Canvas(fd.Canvas):
    def __init__(self,th="night"):
        self.img=bgimg(th).copy(); self.d=ImageDraw.Draw(self.img,"RGBA"); self.cam=(W/2,H/2,1.0)
    def _z(self,par): return self.cam[2]
    def T(self,x,y,par=1):
        cx,cy,z=self.cam; return ((W/2+(x-cx)*z)*SS,(H/2+(y-cy)*z)*SS)
    def S(self,v,par=1): return v*self.cam[2]*SS
    def paste(self,im,ox,oy):
        self.img.paste(im.convert("RGB"),(ox,oy),im.getchannel("A"))
    def glow(self,x,y,r,col,alpha=.6,par=1): 
        R=int(self.S(r)); 
        if R<4 or alpha<=0.01: return
        m=gmask().resize((2*R,2*R),Image.BILINEAR).point(lambda v:int(v*min(1,alpha)))
        px,py=self.T(x,y); self.img.paste(tuple(col[:3]),(int(px-R),int(py-R)),m)
    def dim(self,a,col=(0,0,0)):
        self.d.rectangle([0,0,W*SS,H*SS],fill=tuple(col)+(int(255*a),))
    def final(self): return self.img.reduce(2)
@functools.lru_cache(None)
def gmask():
    yy,xx=np.mgrid[-64:64,-64:64]; return Image.fromarray((np.clip(1-np.sqrt(xx**2+yy**2)/64,0,1)**2*255).astype(np.uint8))
GF="/usr/share/fonts/truetype/google-fonts/"
@functools.lru_cache(800)
def font(px,sym):
    if sym: return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",max(4,int(px*.9)))
    f=ImageFont.truetype(GF+"Lora-Variable.ttf",px); f.set_variation_by_axes([700]); return f
SYM=set("₹→✓✗←↓↑")
def runs_of(s):
    out=[];cur="";k=None
    for ch in s:
        y=ch in SYM
        if y!=k and cur: out.append((cur,k)); cur=""
        cur+=ch;k=y
    if cur: out.append((cur,k))
    return out
def tw(s,size): return sum(font(int(size*2),k).getlength(t) for t,k in runs_of(s))/2
def X(c,s,x,y,size,col=CREAM,ol=DK,olw=None,align="c",runs=None,maxw=None):
    """text centred at x,y. runs=[(txt,col)]"""
    if size<3: return
    runs=runs or [(s,col)]
    full="".join(r[0] for r in runs)
    if maxw:
        w=tw(full,size)
        if w>maxw: size*=maxw/w
    px=max(6,int(round(c.S(size)))); parts=[(t,k,cl) for txt,cl in runs for t,k in runs_of(txt)]
    ws=[font(px,k).getlength(t) for t,k,_ in parts]; w=sum(ws)
    X0,Y0=c.T(x,y); X0-=w/2 if align=="c" else (w if align=="r" else 0); Y0+=px*.33
    sw=0 if ol is None else int(round(c.S(size*.075 if olw is None else olw)))
    if sw: 
        xx=X0
        for (t,k,_),wd in zip(parts,ws): c.d.text((xx,Y0+sw*.8),t,font=font(px,k),fill=ol,anchor="ls",stroke_width=sw,stroke_fill=ol); xx+=wd
    xx=X0
    for (t,k,cl),wd in zip(parts,ws): c.d.text((xx,Y0),t,font=font(px,k),fill=cl,anchor="ls"); xx+=wd
def pop(f,f0,d=9): return back(prog(f,f0,f0+d))
def P(f,f0,d=12): return ease_out(prog(f,f0,f0+d))
def IO(f,f0,d=20): return ease_io(prog(f,f0,f0+d))
def ent(kind,f,f0,d=11):
    t=prog(f,f0,f0+d); e=ease_out(t)
    if f<f0: return None
    return {"pop":(0,0,max(.01,back(t))),"left":(-900*(1-e),0,1),"right":(900*(1-e),0,1),"drop":(0,-700*(1-e)*(1-.15*math.sin(t*9)),1),"up":(0,450*(1-e),1),
            "zoom":(0,0,1.5-.5*e),"stamp":(0,0,1+.45*(1-e)**2)}[kind]
def T(c,s,x,y,size,col=CREAM,f=0,f0=None,kind="pop",ol=DK,maxw=None,runs=None):
    if f0 is None: return X(c,s,x,y,size,col,ol,maxw=maxw,runs=runs)
    r=ent(kind,f,f0)
    if r:
        if maxw: 
            w=tw(s,size); size=size*min(1,maxw/w)
        X(c,s,x+r[0],y+r[1],size*r[2],col,ol,runs=runs)
def rr(c,x0,y0,x1,y1,r,fill,ol=DK,w=4): c.rrect(x0,y0,x1,y1,r,fill,ol,w)
def box(c,cx,cy,w,h,fill,f=0,f0=None,kind="pop",ol=DK,r=24,ow=5):
    """box with shadow; returns (dx,dy,k) or None"""
    e=(0,0,1) if f0 is None else ent(kind,f,f0)
    if not e: return None
    x,y,k=cx+e[0],cy+e[1],e[2]; hw,hh=w/2*k,h/2*k
    c.rrect(x-hw+8,y-hh+12,x+hw+8,y+hh+12,r,(0,0,0,90))
    c.rrect(x-hw,y-hh,x+hw,y+hh,r,fill,ol,ow)
    return (x,y,k)
def pill(c,s,x,y,size,fill=GOLD,col=INK,f=0,f0=None,kind="pop",pad=34):
    w=tw(s,size)+2*pad; b=box(c,x,y,w,size*1.75,fill,f,f0,kind,r=size*.85)
    if b: X(c,s,b[0],b[1],size*min(1.0,b[2]) if b[2]<1 else size*b[2],col,None)
def rup(v):
    v=int(round(v)); s=str(abs(v))
    if len(s)>3:
        h,t=s[:-3],s[-3:]; p=[]
        while len(h)>2: p.insert(0,h[-2:]); h=h[:-2]
        if h: p.insert(0,h)
        s=",".join(p)+","+t
    return "₹"+s
def cnt(f,f0,f1,a,b,step=10): return round(lerp(a,b,ease_out(prog(f,f0,f1)))/step)*step
def stamp(c,s,x,y,size,col,f,f0,ang=-10):
    r=ent("stamp",f,f0,9)
    if not r: return
    px=int(size*SS); ft=font(px,False); w=int(ft.getlength(s)); pad=int(px*.35)
    im=Image.new("L",(w+2*pad,int(px*1.25)+2*pad),0); d=ImageDraw.Draw(im); d.rounded_rectangle([6,6,im.width-7,im.height-7],px//4,outline=255,width=max(6,px//11))
    d.text((im.width/2,im.height/2),s,font=ft,fill=255,anchor="mm")
    fill=Image.new("L",im.size,0); ImageDraw.Draw(fill).rounded_rectangle([6,6,im.width-7,im.height-7],px//4,fill=255)
    k=r[2]*c.cam[2]; im0size=(int(im.width*k),int(im.height*k)); im=im.resize(im0size,Image.BILINEAR).rotate(-ang,expand=True,resample=Image.BICUBIC)
    px_,py_=c.T(x,y); 
    sh=im.point(lambda v:int(v*.5)); c.img.paste(DK,(int(px_-im.width/2)+8,int(py_-im.height/2)+12),sh)
    
    fm=fill.resize(im0size,Image.BILINEAR).rotate(-ang,expand=True).point(lambda v:int(v*.82)); c.img.paste(DK,(int(px_-im.width/2),int(py_-im.height/2)),fm)
    c.img.paste(col,(int(px_-im.width/2),int(py_-im.height/2)),im)
# ------------- props
def coin(c,x,y,r):
    if r<3: return
    c.ell(x,y,r,r,(226,170,60),DK,3); c.ell(x,y,r*.74,r*.74,GOLD); X(c,"₹",x,y,r*1.05,(120,80,20),None)
def note(c,x,y,s=1,a=0,col=(150,200,150)):
    ca,sa=math.cos(a),math.sin(a); R=lambda px,py:(x+(px*ca-py*sa)*s,y+(px*sa+py*ca)*s)
    c.poly([R(-60,-30),R(60,-30),R(60,30),R(-60,30)],col,DK,3); c.ell(*R(0,0),15*s,15*s,shade(col,.75))
def card(c,x,y,s=1,a=0,col=(70,110,190)):
    ca,sa=math.cos(a),math.sin(a); R=lambda px,py:(x+(px*ca-py*sa)*s,y+(px*sa+py*ca)*s)
    Q=lambda x0,y0,x1,y1:[R(x0,y0),R(x1,y0),R(x1,y1),R(x0,y1)]
    c.poly(Q(-122,-78,122,78),DK); c.poly(Q(-116,-72,116,72),col); c.poly(Q(-116,-72,116,-30),shade(col,1.15)); c.poly(Q(-116,-38,116,-14),(20,26,44))
    c.poly(Q(-92,4,-48,38),GOLD); 
    for i in range(4): c.poly(Q(-92+i*46,50,-58+i*46,58),(220,228,240))
    c.ell(*R(84,38),16*s,16*s,(240,240,240,150))
def phone(c,x,y,s=1,broken=False,col=(90,160,220)):
    c.rrect(x-70*s,y-130*s,x+70*s,y+130*s,20*s,(36,38,48),(210,216,230),4*s)
    c.rrect(x-58*s,y-112*s,x+58*s,y+112*s,10*s,col if not broken else (60,70,84)); c.ell(x,y-98*s,6*s,6*s,(20,20,30))
    if broken: 
        for p in ([(-58,-60),(-10,-20),(20,30),(58,60)],[(-10,-20),(30,-80)],[(20,30),(-30,90)],[(-10,-20),(-50,30)]): c.line([(x+a*s,y+b*s) for a,b in p],(200,210,220),4*s)
    else:
        for i in range(6): c.rrect(x-46*s+(i%3)*34*s,y+30*s+(i//3)*34*s,x-22*s+(i%3)*34*s,y+54*s+(i//3)*34*s,6*s,(250,250,255,190))
        c.poly([(x-58*s,y-40*s),(x+58*s,y-100*s),(x+58*s,y-60*s),(x-58*s,y)],(255,255,255,40))
def bank(c,x,y,s=1,name="BANK"):
    c.rrect(x-170*s,y-190*s,x+170*s,y,4,(190,196,210),DK,4)
    for i in range(4): c.rrect(x-140*s+i*80*s,y-180*s,x-100*s+i*80*s,y-20*s,4,(230,234,242),DK,3)
    c.poly([(x-200*s,y-190*s),(x+200*s,y-190*s),(x,y-300*s)],(150,160,184),DK,4); c.rrect(x-190*s,y-22*s,x+190*s,y,3,(150,160,184),DK,4)
    c.rrect(x-110*s,y-236*s,x+110*s,y-184*s,8,NAVY,DK,3); X(c,name,x,y-210*s,36*s,GOLD,None)
def shop(c,x,y,s=1,name="DUKAAN"):
    c.rrect(x-170*s,y-240*s,x+170*s,y,6,(160,110,80),DK,4); c.rrect(x-140*s,y-150*s,x+20*s,y-40*s,6,(255,226,150),DK,4); c.rrect(x+50*s,y-150*s,x+130*s,y,6,(90,60,50),DK,4)
    for i in range(6): c.poly([(x-190*s+i*63*s,y-240*s),(x-127*s+i*63*s,y-240*s),(x-127*s+i*63*s,y-180*s),(x-190*s+i*63*s,y-180*s)],RED if i%2 else CREAM,DK,3)
    c.rrect(x-120*s,y-300*s,x+120*s,y-240*s,8,NAVY,DK,4); X(c,name,x,y-270*s,36*s,GOLD,None)
def house(c,x,y,s=1,col=(230,200,150)):
    c.rrect(x-130*s,y-160*s,x+130*s,y,4,col,DK,4); c.poly([(x-165*s,y-155*s),(x+165*s,y-155*s),(x,y-270*s)],RED,DK,4); c.rrect(x-30*s,y-95*s,x+30*s,y,4,BROWN,DK,4)
    for d in(-85,85): c.rrect(x+(d-26)*s,y-120*s,x+(d+26)*s,y-75*s,4,(255,230,150),DK,3)
def envelope(c,x,y,s=1,col=PAPER,a=0):
    ca,sa=math.cos(a),math.sin(a); R=lambda px,py:(x+(px*ca-py*sa)*s,y+(px*sa+py*ca)*s)
    c.poly([R(-70,-45),R(70,-45),R(70,45),R(-70,45)],col,DK,4); c.line([R(-70,-45),R(0,8),R(70,-45)],DK,4); c.ell(*R(0,8),13*s,13*s,RED,DK,2)
def bag(c,x,y,s=1,col=PINK):
    c.arc(x,y-60*s,32*s,40*s,180,360,CREAM,7*s); c.poly([(x-60*s,y-60*s),(x+60*s,y-60*s),(x+70*s,y+60*s),(x-70*s,y+60*s)],col,DK,4)
def cal(c,x,y,s,top,big,col=RED,size=110):
    c.rrect(x-130*s,y-120*s,x+130*s,y+130*s,18*s,PAPER,DK,4); c.rrect(x-130*s,y-120*s,x+130*s,y-50*s,18*s,col,DK,4); X(c,top,x,y-86*s,40*s,CREAM,None,maxw=230*s); X(c,big,x,y+40*s,size*s,INK,None,maxw=230*s)
    for d in(-70,70): c.rrect(x+(d-8)*s,y-140*s,x+(d+8)*s,y-105*s,6*s,(200,204,214),DK,3)
def tick(c,x,y,s=1,col=TEAL):
    if s<.05:return
    c.ell(x,y,44*s,44*s,col,CREAM,5*s); c.line([(x-20*s,y),(x-5*s,y+17*s),(x+22*s,y-18*s)],(255,255,255),10*s)
def cross(c,x,y,s=1,col=RED):
    if s<.05:return
    c.ell(x,y,44*s,44*s,col,CREAM,5*s)
    for a in(1,-1): c.line([(x-17*s,y-17*s*a),(x+17*s,y+17*s*a)],(255,255,255),10*s)
def lens(c,x,y,r,a=.8):
    c.line([(x+r*math.cos(a),y+r*math.sin(a)),(x+2*r*math.cos(a),y+2*r*math.sin(a))],(60,44,36),r*.24); c.ell(x,y,r,r,(200,230,255,50)); c.arc(x,y,r,r,0,360,GOLD,r*.13); c.arc(x,y,r*.75,r*.75,200,250,(255,255,255),r*.07)
def arrow(c,x0,y0,x1,y1,col=GOLD,w=12,t=1):
    if t<.03:return
    x1,y1=lerp(x0,x1,t),lerp(y0,y1,t); a=math.atan2(y1-y0,x1-x0); L=w*3.2
    c.line([(x0,y0),(x1-L*.6*math.cos(a),y1-L*.6*math.sin(a))],col,w); c.poly([(x1,y1),(x1-L*math.cos(a-.5),y1-L*math.sin(a-.5)),(x1-L*math.cos(a+.5),y1-L*math.sin(a+.5))],col)
def bubble(c,s,x,y,size,f,f0,tail=(0,1),fill=PAPER,col=INK):
    """speech bubble; tail = point the tail tip is at (absolute)"""
    k=pop(f,f0)
    if k<.02:return
    lines=s.split("|"); w=max(tw(l,size) for l in lines)/2+44; h=len(lines)*size*.68+26
    w*=k;h*=k; bx=clamp(tail[0],x-w*.6,x+w*.6); by=y+h if tail[1]>y else y-h
    c.poly([(bx-26*k,by-(4 if tail[1]>y else -4)),(bx+26*k,by-(4 if tail[1]>y else -4)),(lerp(bx,tail[0],.8),lerp(by,tail[1],.8))],fill)
    c.rrect(x-w,y-h,x+w,y+h,36*k,fill)
    for i,l in enumerate(lines): X(c,l,x,y+(i-(len(lines)-1)/2)*size*1.3*k,size*k,col,None)
def folder(c,x,y,s,title="CASE FILE",sub="",op=0.0):
    c.poly([(x-300*s,y-200*s),(x-120*s,y-200*s),(x-90*s,y-165*s),(x+300*s,y-165*s),(x+300*s,y+200*s),(x-300*s,y+200*s)],(196,150,86),DK,5)
    if op>0: c.rrect(x-270*s,y-140*s-120*s*op,x+270*s,y+160*s,6,PAPER,DK,3)
    c.poly([(x-300*s,y-130*s+170*s*op),(x+300*s,y-130*s+170*s*op),(x+300*s+20*s*op,y+200*s),(x-300*s-20*s*op,y+200*s)],(222,178,108),DK,5)
    if op<.5: X(c,title,x,y-30*s,64*s,(110,50,36),None,maxw=540*s); X(c,sub,x,y+60*s,50*s,INK,None,maxw=540*s)
def bill(c,x,y,s,f=10**6,f_tot=None,f_min=None,warn=None,tot="₹50,000",mn="₹2,500",hl=None):
    c.rrect(x-230*s+10,y-300*s+14,x+230*s+10,y+300*s+14,16,(0,0,0,90)); c.rrect(x-230*s,y-300*s,x+230*s,y+300*s,14*s,PAPER,DK,4)
    c.rrect(x-230*s,y-300*s,x+230*s,y-222*s,14*s,NAVY,DK,4); X(c,"Credit Card Bill",x,y-261*s,42*s,GOLD,None)
    for i in range(3): c.rrect(x-190*s,y-190*s+i*30*s,x-40*s-i*20*s,y-178*s+i*30*s,4,(206,198,180)); c.rrect(x+110*s,y-190*s+i*30*s,x+190*s,y-178*s+i*30*s,4,(206,198,180))
    for yy,lab,val,f0,col in((-40,"Total Due",tot,f_tot,RED),(90,"Minimum Due",mn,f_min,TEAL)):
        on=f0 is None or f>=f0; g=1 if hl==lab else 0
        if g: c.rrect(x-212*s,y+(yy-64)*s,x+212*s,y+(yy+54)*s,14*s,(255,214,110),GOLD,6*s)
        else: c.rrect(x-205*s,y+(yy-58)*s,x+205*s,y+(yy+48)*s,12*s,(255,250,236),(210,200,176),3)
        if on: 
            k=1 if f0 is None else pop(f,f0); X(c,lab,x,y+(yy-30)*s,32*s,INK,None); X(c,val,x,y+(yy+16)*s,58*s*k,col,None)
        else: X(c,"?",x,y+(yy-4)*s,60*s,(200,190,170),None)
    for i in range(2): c.rrect(x-190*s,y+(190+i*26)*s,x+(150-i*60)*s,y+(200+i*26)*s,3,RED if warn else (206,198,180))
    X(c,"Due Date: 20",x,y+262*s,30*s,INK,None)
def tank(c,x,y,w,h,v,vmax,col=RED,lab=True,f=0):
    c.rrect(x-w/2,y-h,x+w/2,y,24,(255,255,255,30),CREAM,6)
    hh=(h-16)*v/vmax; top=y-8-hh
    pts=[(x-w/2+9+i*(w-18)/16,top+5*math.sin(f*.2+i*.9)) for i in range(17)]
    c.poly(pts+[(x+w/2-9,y-12),(x-w/2+9,y-12)],col)
    c.line([(x-w/2+26,y-h+30),(x-w/2+26,y-60)],(255,255,255,90),8)
def gauge(c,x,y,r,v,f=0):
    """score dial v 0..1"""
    cols=[RED,ORANGE,GOLD,(150,190,80),TEAL]
    for i in range(5): c.arc(x,y,r,r,180+36*i+1,180+36*(i+1)-1,cols[i],r*.24)
    a=math.pi*(1+v); c.line([(x,y),(x+r*.78*math.cos(a),y+r*.78*math.sin(a))],CREAM,14); c.ell(x,y,24,24,CREAM,DK,4)
    X(c,"300",x-r*.88,y+36,34,GREY,None); X(c,"900",x+r*.88,y+36,34,GREY,None)
def meter(c,x,y,s,val,f,run=True):
    c.rrect(x-170*s,y-110*s,x+170*s,y+110*s,20*s,(40,44,56),(200,200,210),5*s); c.rrect(x-140*s,y-60*s,x+140*s,y+60*s,10*s,(14,20,16),DK,4); X(c,val,x,y,74*s,(255,90,70),None)
    c.ell(x-130*s,y-86*s,10*s,10*s,RED if run and (f//8)%2 else (90,30,30)); X(c,"BYAAJ METER",x+10*s,y-84*s,28*s,GOLD,None)
def umbrella(c,x,y,s,k=1,col=PURP,pole=250):
    R=230*s*k; pts=[(x+R*math.cos(math.radians(a)),y-R*.62*math.sin(math.radians(a))) for a in range(0,181,6)]
    n=5
    c.poly(pts+[(x-R+2*R*j/(n*4),y-(abs(math.sin(j/4*math.pi))*R*.08)) for j in range(n*4+1)],col,DK,4)
    for q in(-.5,0,.5): c.line([(x,y-R*.62),(x+q*R*.9,y-4)],shade(col,.75),4)
    c.line([(x,y-R*.62),(x,y+pole*s)],(210,180,140),10*s); (pole>200) and c.arc(x-26*s,y+pole*s,26*s,26*s,0,180,(210,180,140),10*s)
def rain(c,f,x0,x1,y0,y1,n=40):
    for i in range(n):
        x=x0+(i*97%int(x1-x0)); y=y0+((f*22+i*131)%int(y1-y0)); c.line([(x,y),(x-8,y+34)],(150,190,240,170),4)
def bulb(c,x,y,s): c.glow(x,y,150*s,(255,220,120),.5); c.ell(x,y,48*s,48*s,(255,224,120),DK,4); c.rrect(x-24*s,y+42*s,x+24*s,y+76*s,6,GREY,DK,3)
def fire(c,x,y,s,f):
    for k,(col,q) in enumerate((((230,80,40),1),(ORANGE,.72),((255,220,110),.42))):
        pts=[]
        for i in range(13):
            a=math.pi*i/12; h=(1.0+.55*math.sin(a)**2*(1+.25*math.sin(f*.5+i*1.7+k)))*q; pts.append((x-110*s*q*math.cos(a),y-150*s*h*math.sin(a)))
        c.poly(pts,col)
    c.glow(x,y-60*s,260*s,(255,140,50),.25)
def web(c,x,y,r,t=1,col=(190,200,220,150)):
    n=10
    for i in range(n): a=2*math.pi*i/n; c.line([(x,y),(x+r*t*math.cos(a),y+r*t*math.sin(a))],col,4)
    for q in(.3,.55,.8,1): 
        if q<=t+.05: c.line([(x+r*q*min(1,t)*math.cos(2*math.pi*i/n),y+r*q*min(1,t)*math.sin(2*math.pi*i/n)) for i in range(n+1)],col,4)
def shoe(c,x,y,s,col=BLUE):
    c.poly([(x-90*s,y-70*s),(x-30*s,y-70*s),(x-10*s,y-30*s),(x+60*s,y-12*s),(x+96*s,y+16*s),(x+96*s,y+30*s),(x-92*s,y+30*s)],col,DK,4); c.rrect(x-96*s,y+26*s,x+100*s,y+48*s,10*s,CREAM,DK,4)
    for i in range(3): c.line([(x-18*s+i*20*s,y-40*s+i*10*s),(x-2*s+i*20*s,y-22*s+i*6*s)],CREAM,5*s)
def heart(c,x,y,s,col=RED):
    pts=[(x+s*16*math.sin(t)**3,y-s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in [i*2*math.pi/40 for i in range(40)]]
    c.poly(pts,col,DK,5); 
def lock(c,x,y,s,col=GOLD):
    c.arc(x,y-50*s,50*s,60*s,180,360,(200,204,214),20*s); c.rrect(x-75*s,y-50*s,x+75*s,y+70*s,14*s,col,DK,5); c.ell(x,y,16*s,16*s,DK); c.rrect(x-6*s,y,x+6*s,y+36*s,3,DK)
def tagp(c,x,y,s,txt,col=GOLD,f=0):
    a=.06*math.sin(f*.1); R=lambda px,py:(x+(px*math.cos(a)-py*math.sin(a))*s,y+(px*math.sin(a)+py*math.cos(a))*s)
    c.poly([R(-40,-90),R(40,-90),R(190,-40),R(190,60),R(-190,60),R(-190,-40)],col,DK,5); c.ell(*R(0,-66),11*s,11*s,DK); X(c,txt,*R(0,8),76*s,INK,None,maxw=350*s)
def confetti(c,f,n=40):
    for i in range(n):
        x=(i*173+13)%W; y=(f*(5+i%5)+i*97)%900-40; c.rrect(x,y,x+14,y+24,3,[GOLD,TEAL,PINK,BLUE,RED][i%5])
