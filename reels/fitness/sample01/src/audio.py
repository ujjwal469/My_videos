# Voice + soft ducked music (reused) + SFX on every new element. Fitness sample 01.
import json,numpy as np,wave,subprocess
SR=48000
D=json.load(open("work/t.json"));CH=D["chunks"];T=lambda k:CH[k]["w"][0][1]
def rd(p):
    x=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-f","s16le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout
    return np.frombuffer(x,np.int16).astype(np.float32)/32768
v=rd("work/vo.wav");n=len(v);b=np.zeros(n+SR*5,np.float32)
S={k:rd(f"sfx/{k}.wav") for k in["whoosh","pop","chaching","drop","ding","scratch","boing","page","boom","pluck","stamp","click"]}
G={"whoosh":.2,"pop":.28,"chaching":.16,"drop":.22,"ding":.15,"scratch":.16,"boing":.16,"page":.18,"boom":.2,"pluck":.18,"stamp":.2,"click":.18}
E=[(0,"whoosh"),(0,"pop"),(T(2)-.05,"boing")]
E+=[(T(3)-.1,"whoosh"),(T(3)-.1,"pop"),(T(3),"pop"),(T(3)+.4,"ding")]
E+=[(T(4)-.35,"whoosh"),(T(4)-.3,"drop")]+[(T(4)+.4+i*.3,"pluck") for i in range(3)]
E+=[(T(6)-.25,"whoosh"),(T(6)-.2,"pop"),(T(7),"pop"),(T(7)+.1,"click")]
E+=[(T(8)-.15,"whoosh"),(T(8)-.1,"pop"),(T(9),"page")]+[(T(9)+i*.12,"click") for i in range(7)]
E+=[(T(10)-.1,"whoosh"),(T(10)-.05,"pop"),(T(10)+.1,"boing"),(T(10)+.5,"ding")]
E+=[(T(12)-.15,"whoosh"),(T(12)-.1,"pop"),(T(13),"pop"),(T(13)+.5,"ding")]
E+=[(T(14)-.1,"whoosh")]+[(T(14)+i*.22+.5,"drop") for i in range(8)]+[(T(15)-.1,"boom"),(T(15),"pop"),(T(16)-.1,"pop")]
E+=[(T(17)-.25,"whoosh"),(T(17)-.2,"boing"),(T(17),"pop")]
E+=[(T(18)-.15,"whoosh"),(T(18)-.1,"pop"),(T(18)+.2,"page"),(T(20)-.05,"pop"),(T(20),"click")]
E+=[(T(21)-.25,"whoosh"),(T(21)-.2,"page"),(T(21)+.6,"ding"),(T(21)+1.8,"ding")]
E+=[(T(24)-.2,"whoosh"),(T(24)-.15,"pop"),(T(24),"pluck"),(D["dur"]-.8,"ding")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=rd("../../../season2/day01/src/assets/music.mp3")[:n];m=np.pad(m,(0,max(0,n-len(m))));m=m/max(1e-6,np.abs(m).max())
fr=SR//50;e=np.array([np.sqrt((v[i:i+fr]**2).mean()) for i in range(0,n,fr)]);sp=(e>.02).astype(float)
k=np.ones(15)/15;sp=np.clip(np.convolve(sp,k,"same")*1.5,0,1);g=np.repeat(.14-.08*sp,fr)[:n]
fo=int(1.2*SR);g[-fo:]*=np.linspace(1,0,fo)
mix=v+b[:n]+m*g;mix=mix*min(1,.97/np.abs(mix).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype(np.int16).tobytes());print("ok",len(E))
