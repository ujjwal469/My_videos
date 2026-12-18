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
E=[(0,"whoosh"),(0,"pop"),(.05,"ding"),(.3,"chaching")]
E+=[(T(2),"whoosh"),(T(2)-.05,"pop"),(T(2)+.1,"page"),(T(2)+.2,"ding")]
E+=[(T(3),"whoosh"),(T(3)-.05,"page"),(T(3),"pop"),(T(3)+.5,"stamp")]
E+=[(T(4),"whoosh"),(T(4)-.05,"boing"),(T(4)+.2,"pop")]+[(T(4)+.8+.18*i,"pluck") for i in range(3)]
E+=[(T(5),"whoosh"),(T(5)-.05,"pop"),(T(5)+.1,"ding"),(T(6),"whoosh"),(T(6)-.05,"chaching"),(T(6)+.2,"pop"),(T(6)+.6,"ding")]
E+=[(T(7),"whoosh"),(T(7)-.05,"pop"),(T(7)+.3,"pop"),(T(7)+.6,"boing")]
E+=[(T(8),"whoosh"),(T(8)-.05,"pop"),(T(8)+.1,"pop"),(T(8)+.6,"click"),(T(8)+.9,"ding")]
E+=[(T(9),"whoosh"),(T(9)+.1,"pop"),(T(9)+.3,"pop")]+[(T(9)+.5+i*.17,"click") for i in range(6)]
E+=[(T(10),"whoosh"),(T(10)-.05,"chaching"),(T(10)+.6,"page")]
E+=[(T(11),"whoosh"),(T(11)-.05,"pop"),(T(11)+.2,"boom")]
E+=[(T(12),"whoosh"),(T(12)-.05,"pop")]+[(T(12)+.4+i*.35,"chaching") for i in range(3)]
E+=[(T(13),"whoosh"),(T(13)-.05,"pop"),(T(14)+.6,"pop"),(T(15),"whoosh"),(T(15)-.05,"ding"),(T(15)+.1,"click")]
E+=[(T(16)-.3,"whoosh"),(T(16)-.35,"boing"),(T(16)+.1,"pop")]+[(T(16)+.4+i*.15,"drop") for i in range(4)]
E+=[(T(17),"whoosh"),(T(17)-.05,"pop"),(T(17)+.1,"ding"),(T(18),"whoosh"),(T(18)-.05,"pop"),(T(19)-.05,"pop"),(T(19)+.6,"pop"),(T(19)+1.3,"whoosh"),(T(19)+1.6,"pop"),(T(19)+2.4,"chaching")]
E+=[(T(20),"whoosh"),(T(20)-.05,"pop"),(T(20)+.1,"pluck"),(T(21),"whoosh"),(T(21)-.05,"ding"),(D["dur"]-1.0,"ding")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=rd("../../day01/src/assets/music.mp3")[:n];m=np.pad(m,(0,max(0,n-len(m))));m=m/max(1e-6,np.abs(m).max())
# duck: music at -24 dB under speech, -17 dB in gaps, smoothed; fade out the last 1.2 s
fr=SR//50;e=np.array([np.sqrt((v[i:i+fr]**2).mean()) for i in range(0,n,fr)]);sp=(e>.02).astype(float)
k=np.ones(15)/15;sp=np.clip(np.convolve(sp,k,"same")*1.5,0,1);g=np.repeat(.14-.08*sp,fr)[:n]
fo=int(1.2*SR);g[-fo:]*=np.linspace(1,0,fo)
mix=v+b[:n]+m*g;mix=mix*min(1,.97/np.abs(mix).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype(np.int16).tobytes());print("ok",len(E))
