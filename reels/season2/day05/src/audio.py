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
E=[(0,"whoosh"),(0,"pop"),(.05,"ding"),(.3,"boing")]
E+=[(T(1),"whoosh"),(T(2),"stamp")]
E+=[(T(3),"whoosh"),(T(3)-.05,"pop"),(T(3)+.6,"pop"),(T(5),"whoosh"),(T(5)-.05,"drop"),(T(5)+.5,"stamp"),(T(5)+.1,"pop")]
E+=[(T(6),"whoosh"),(T(6)-.05,"pop"),(T(6)+.2,"drop"),(T(7),"scratch")]
E+=[(T(8),"whoosh"),(T(8)-.05,"pop"),(T(8)+.1,"boing"),(T(8)+.3,"pop"),(T(9),"whoosh"),(T(9)+.1,"stamp"),(T(9)+.4,"click")]
E+=[(T(10),"whoosh"),(T(10)-.05,"pop"),(T(11),"whoosh"),(T(11)+.6,"click")]+[(T(11)+.2+i*.2,"chaching" if i==0 else "pluck") for i in range(5)]
E+=[(T(12),"whoosh"),(T(12)-.05,"pop"),(T(12)+.1,"ding"),(T(13),"whoosh"),(T(13)-.05,"boom"),(T(13)+.5,"stamp")]
E+=[(T(14),"whoosh"),(T(14)-.05,"pop"),(T(14)+.5,"stamp"),(T(15),"whoosh"),(T(15)-.05,"pop"),(T(16),"whoosh"),(T(16)-.05,"pop"),(T(17),"whoosh"),(T(17)-.05,"pop"),(T(17)+.1,"boing")]
E+=[(T(18)-.1,"whoosh"),(T(18)-.1,"pop"),(T(18)+.9,"scratch"),(T(18)+1.3,"stamp"),(T(19),"whoosh"),(T(19)-.05,"boing")]
E+=[(T(20),"whoosh"),(T(20)-.05,"page"),(T(20)+.1,"pop"),(T(21),"whoosh"),(T(21)-.05,"pop"),(T(21)+.3,"ding"),(T(21)+.6,"scratch"),(T(22),"whoosh")]+[(T(22)-.05+i*.55,"pop") for i in range(3)]+[(T(23)+.2,"page")]
E+=[(T(24),"whoosh"),(T(24)-.05,"pop"),(T(24)+.1,"pluck"),(T(25),"whoosh"),(T(25)-.05,"ding"),(D["dur"]-1.0,"ding")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=rd("../../day01/src/assets/music.mp3")[:n];m=np.pad(m,(0,max(0,n-len(m))));m=m/max(1e-6,np.abs(m).max())
# duck: music at -24 dB under speech, -17 dB in gaps, smoothed; fade out the last 1.2 s
fr=SR//50;e=np.array([np.sqrt((v[i:i+fr]**2).mean()) for i in range(0,n,fr)]);sp=(e>.02).astype(float)
k=np.ones(15)/15;sp=np.clip(np.convolve(sp,k,"same")*1.5,0,1);g=np.repeat(.14-.08*sp,fr)[:n]
fo=int(1.2*SR);g[-fo:]*=np.linspace(1,0,fo)
mix=v+b[:n]+m*g;mix=mix*min(1,.97/np.abs(mix).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype(np.int16).tobytes());print("ok",len(E))
