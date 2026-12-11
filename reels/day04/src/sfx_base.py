import numpy as np,wave,story as s
SR=48000;rg=np.random.default_rng(5);w=wave.open("work/vo.wav");v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;n=len(v);b=np.zeros(n+SR*3)
tt=lambda L:np.arange(int(L*SR))/SR
def sw(f0,f1,L,d):t=tt(L);f=f0*(f1/f0)**(t/L);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*d)*(1-np.exp(-t*400))
def noise(L,lo,hi,env):
    t=tt(L);x=np.fft.rfft(rg.normal(size=len(t)));fr=np.fft.rfftfreq(len(t),1/SR);x[(fr<lo)|(fr>hi)]=0;y=np.fft.irfft(x,len(t));return y/np.abs(y).max()*env(t/L)
F={}
F["pop"]=lambda:sw(350,900,.12,22)
F["whoosh"]=lambda:.7*noise(.35,300,3500,lambda p:np.sin(np.pi*p)**2)
F["boing"]=lambda:(lambda t:np.sin(2*np.pi*np.cumsum(200+90*np.sin(t*55)*np.exp(-t*5)+80*t)/SR)*np.exp(-t*6))(tt(.5))
F["chomp"]=lambda:noise(.12,200,2200,lambda p:(1-p)**2)
F["ding"]=lambda:sum(np.sin(2*np.pi*f*tt(.9))*np.exp(-tt(.9)*5)*a for f,a in((1318,.6),(1976,.4),(2637,.2)))
F["cash"]=lambda:np.concatenate([.6*noise(.06,1500,7000,lambda p:1-p),F["ding"]()])
F["flip"]=lambda:.7*noise(.18,1500,8000,lambda p:p*(1-p)*4)
F["thud"]=lambda:1.1*sw(150,45,.35,9)
F["poof"]=lambda:.8*noise(.3,150,1800,lambda p:(1-p)**2)+0*tt(.3)
F["door"]=lambda:(lambda t:.35*np.sign(np.sin(2*np.pi*np.cumsum(70+45*np.sin(t*5))/SR))*np.sin(np.pi*t/.9)*np.sin(2*np.pi*620*t))(tt(.9))
F["spook"]=lambda:(lambda t:.6*np.sin(2*np.pi*np.cumsum(420+120*np.sin(t*5)+9*np.sin(t*40))/SR)*np.sin(np.pi*t/1.0))(tt(1.0))
F["swipe"]=lambda:np.concatenate([.5*noise(.2,1000,6000,lambda p:p),np.sin(2*np.pi*1400*tt(.12))*.5])
F["squeak"]=lambda:.6*sw(900,1700,.14,10)
F["lock"]=lambda:np.concatenate([.9*noise(.05,800,5000,lambda p:1-p),np.zeros(int(.04*SR)),1.0*noise(.08,300,3000,lambda p:(1-p)**2)])
F["snip"]=lambda:np.concatenate([noise(.05,2000,8000,lambda p:1-p),noise(.05,2000,8000,lambda p:1-p)])
F["stamp"]=lambda:1.0*sw(120,50,.3,12)+.4*np.pad(noise(.08,200,2000,lambda p:(1-p)),(0,int(.22*SR)))
T=s.T
E=[(.05,"ding"),(T(1)+.3,"whoosh"),(T(1)+.65,"lock"),(T(2),"pop"),(T(3),"whoosh"),(T(4)+.9,"pop"),(T(5)+.8,"pop"),(T(6),"whoosh"),
(T(7)+.2,"snip"),(T(7)+.5,"snip"),(T(7)+1.0,"flip"),(T(8)+.1,"cash"),(T(9)+.1,"pop"),(T(10)+.02,"stamp"),(T(11)+.6,"squeak"),(T(12),"boing"),(T(12)+.6,"whoosh"),
(T(14)+.9,"lock"),(T(15),"whoosh"),(T(16)+.05,"flip"),(T(16)+.4,"flip"),(T(16)+.7,"flip"),(T(17)+.4,"thud"),(T(18),"ding"),(T(19)+.1,"pop"),(T(20)+.05,"pop"),
(T(21)+.05,"pop"),(T(22)+.4,"thud"),(T(23)-.2,"squeak"),(T(23),"cash"),(T(24)+.6,"flip"),(T(26),"whoosh"),(T(27),"spook"),(T(28)+.1,"whoosh"),(T(29)+.35,"stamp"),
(T(30)+.1,"door"),(T(30)+.8,"lock"),(T(31)+.3,"thud"),(T(32),"swipe"),(T(33)+.5,"pop"),(T(34)+.6,"stamp"),(T(35),"cash"),(T(35)+.3,"pop"),(T(36)+.8,"ding")]
for t,k in E:
    x=F[k]();i=int(max(0,t)*SR);g={"whoosh":.20,"spook":.14,"door":.16,"thud":.35,"ding":.16,"cash":.18,"lock":.28,"stamp":.32,"snip":.25}.get(k,.2);b[i:i+len(x)]+=g*x/np.abs(x).max()
m=v+b[:n];pk=np.abs(m).max();m=m*min(1,.97/pk);print("peak",pk)
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes())
