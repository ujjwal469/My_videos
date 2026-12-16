# Voice + soft background music (ElevenLabs Music, ducked under the voice) + SFX on every new element.
import json,numpy as np,wave,subprocess
SR=48000
D=json.load(open("work/t.json"));CH=D["chunks"];T=lambda k:CH[k]["w"][0][1]
def rd(p):
    x=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-f","s16le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout
    return np.frombuffer(x,np.int16).astype(np.float32)/32768
v=rd("work/vo.wav");n=len(v);b=np.zeros(n+SR*5,np.float32)
S={k:rd(f"sfx/{k}.wav") for k in["whoosh","pop","chaching","drop","ding","scratch","boing","page","boom","pluck","stamp","click"]}
G={"whoosh":.2,"pop":.28,"chaching":.16,"drop":.22,"ding":.15,"scratch":.16,"boing":.16,"page":.18,"boom":.2,"pluck":.18,"stamp":.2,"click":.18}
E=[(0,"whoosh"),(0,"pop"),(.05,"ding")]
E+=[(T(1),"whoosh"),(T(1)+.9,"stamp"),(T(1)+1.4,"stamp")]
E+=[(T(2),"whoosh"),(T(2)+.5,"scratch")]+[(T(2)+.8+.15*i,"pluck") for i in range(3)]
E+=[(T(3),"whoosh"),(T(3)-.05,"pop"),(T(3)+.1,"pop"),(T(3)+.5,"boing"),(T(4)-.2,"ding")]
E+=[(T(5),"whoosh"),(T(5)-.05,"pop"),(T(5)+.2,"ding"),(T(5)+.6,"click"),(T(6),"pop")]
E+=[(T(7),"whoosh"),(T(7)-.05,"page"),(T(7),"pop"),(T(8)-.1,"ding"),(T(8)+.5,"boing")]
E+=[(T(9),"whoosh"),(T(9)-.05,"pop"),(T(9)+.8,"chaching"),(T(10),"whoosh"),(T(10)-.05,"ding")]
E+=[(T(11),"whoosh")]+[(T(11)-.05+i*.14,"pop") for i in range(6)]+[(T(11)+.15+i*.14,"click") for i in range(6)]
E+=[(T(12),"whoosh"),(T(12)-.05,"pop"),(T(12)+.1,"pop"),(T(12)+.3,"page"),(T(13),"whoosh")]+[(T(13)+i*.35,"stamp") for i in range(3)]
E+=[(T(14),"whoosh"),(T(14)+.1,"page"),(T(14)+.6,"boing")]
E+=[(T(15),"whoosh"),(T(15)-.05,"pop"),(T(15),"pop")]+[(T(15)+.6+i*.5,"drop") for i in range(3)]+[(T(16)-.1,"ding")]
E+=[(T(17),"whoosh"),(T(17),"pop"),(T(17)+.2,"pop"),(T(17)+1.4,"ding"),(T(18),"whoosh"),(T(18)-.05,"pop"),(T(18)+.3,"pop"),(T(18)+1.3,"boom")]
E+=[(T(19),"whoosh"),(T(19)-.05,"pop"),(T(20),"whoosh"),(T(20)-.05,"pop"),(T(21),"whoosh"),(T(21)-.05,"pop"),(T(21)+.4,"ding"),(T(21)+.7,"click")]
E+=[(T(23),"whoosh"),(T(23)-.05,"pop"),(T(23)+.6,"pluck"),(T(24),"whoosh"),(T(24)-.05,"ding"),(D["dur"]-1.3,"ding")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=rd("../../day01/src/assets/music.mp3")[:n];m=np.pad(m,(0,max(0,n-len(m))));m=m/max(1e-6,np.abs(m).max())
# duck: music at -24 dB under speech, -17 dB in gaps, smoothed; fade out the last 1.2 s
fr=SR//50;e=np.array([np.sqrt((v[i:i+fr]**2).mean()) for i in range(0,n,fr)]);sp=(e>.02).astype(float)
k=np.ones(15)/15;sp=np.clip(np.convolve(sp,k,"same")*1.5,0,1);g=np.repeat(.14-.08*sp,fr)[:n]
fo=int(1.2*SR);g[-fo:]*=np.linspace(1,0,fo)
mix=v+b[:n]+m*g;mix=mix*min(1,.97/np.abs(mix).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype(np.int16).tobytes());print("ok",len(E))
