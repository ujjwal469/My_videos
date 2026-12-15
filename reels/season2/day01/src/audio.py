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
E=[(0,"boom"),(.05,"whoosh"),(.25,"pop"),(T(2),"ding"),(T(2)+.1,"scratch")]
E+=[(T(3),"whoosh"),(T(3)+.15,"pluck"),(T(3)+.4,"pop")]+[(T(4)+k*.12,"click") for k in range(4)]+[(T(5),"chaching")]
E+=[(T(6),"whoosh"),(T(6)+.1,"boing")]
E+=[(T(7),"whoosh"),(T(7)+.8,"ding")]+[(T(8)+k*.125,"click") for k in range(4)]+[(T(9),"drop"),(T(9)+.15,"ding")]
E+=[(T(10),"boom"),(T(10)+.05,"stamp")]
E+=[(T(12),"whoosh"),(T(12)+.1,"pop"),(T(13),"pop"),(T(13)+.35,"whoosh"),(T(13)+.6,"drop"),(T(14),"stamp")]
E+=[(T(15),"whoosh"),(T(15)+.1,"pop"),(T(16),"whoosh"),(T(16)+.5,"click"),(T(16)+.7,"pop")]
E+=[(T(17)-.4,"whoosh"),(T(17)-.3,"boing"),(T(18),"pop"),(T(19),"whoosh"),(T(19)+.2,"scratch")]
E+=[(T(20),"whoosh"),(T(20)+.1,"page"),(T(22),"stamp"),(T(23),"stamp")]
E+=[(T(24),"whoosh"),(T(24)+.6,"pluck"),(D["dur"]-1.3,"ding")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=rd("work/music.mp3")[:n];m=np.pad(m,(0,max(0,n-len(m))));m=m/max(1e-6,np.abs(m).max())
# duck: music at -24 dB under speech, -17 dB in gaps, smoothed; fade out the last 1.2 s
fr=SR//50;e=np.array([np.sqrt((v[i:i+fr]**2).mean()) for i in range(0,n,fr)]);sp=(e>.02).astype(float)
k=np.ones(15)/15;sp=np.clip(np.convolve(sp,k,"same")*1.5,0,1);g=np.repeat(.14-.08*sp,fr)[:n]
fo=int(1.2*SR);g[-fo:]*=np.linspace(1,0,fo)
mix=v+b[:n]+m*g;mix=mix*min(1,.97/np.abs(mix).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype(np.int16).tobytes());print("ok",len(E))
