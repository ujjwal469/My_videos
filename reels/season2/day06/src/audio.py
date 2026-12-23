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
E=[(0,"whoosh"),(0,"pop"),(.05,"ding"),(.3,"boing"),(.6,"stamp")]
E+=[(T(2)-.05,"whoosh"),(T(3),"chaching")]                                   # hook bg change, ₹50,000
E+=[(T(4)-.1,"whoosh"),(T(4)-.05,"page"),(T(4),"pop"),(T(5),"stamp")]           # policy card, limit stamp
E+=[(T(6)-.05,"whoosh"),(T(6)-.05,"pop"),(T(6)+.2,"boing"),(T(7)-.05,"pop"),(T(7)+.4,"stamp")]  # two rooms, Rahul, DOUBLE
E+=[(T(8)-.1,"whoosh"),(T(8)-.05,"pop"),(T(8)+.6,"pop")]+[(T(8)+1.0+i*.25,"pluck") for i in range(3)]  # Rahul, tag, coins
E+=[(T(9)-.05,"whoosh"),(T(9)-.05,"page"),(T(9)+.5,"boing")]                  # baaki bill, ?
E+=[(T(10)-.1,"whoosh"),(T(10)-.05,"boom"),(T(11)-.05,"pop"),(T(11)+.2,"pop"),(T(12)-.05,"whoosh"),(T(12)+.1,"drop"),(T(12)+.3,"stamp")]
E+=[(T(13)-.1,"whoosh"),(T(13)-.05,"pop"),(T(13)+.2,"boing"),(T(14)-.05,"pop")]
E+=[(T(15)-.1,"whoosh"),(T(15)-.05,"page"),(T(15),"pop"),(T(16)-.05,"whoosh"),(T(16)-.05,"pop"),(T(16)+.2,"ding"),(T(16)+.55,"ding")]
E+=[(T(17)-.1,"whoosh"),(T(17)-.05,"pop"),(T(17)+.3,"pop"),(T(17)+.6,"click"),(T(18)-.05,"whoosh"),(T(18)-.05,"pop"),(T(18)+.5,"pop"),(T(18)+1.0,"ding")]
E+=[(T(19)-.1,"whoosh"),(T(19)-.05,"page"),(T(19),"pop"),(T(20)-.05,"whoosh"),(T(20),"drop"),(T(20)+.3,"scratch")]
E+=[(T(21)-.1,"whoosh"),(T(21)-.05,"pop"),(T(21)-.1,"page"),(T(22)-.1,"whoosh"),(T(22)-.05,"pop"),(T(22)-.05,"boing"),(T(23)-.1,"whoosh"),(T(23)-.05,"pop"),(T(23),"stamp")]
E+=[(T(24)-.1,"whoosh"),(T(24)-.1,"pop"),(T(24)+.35,"pop"),(T(24)+.8,"chaching"),(T(24)+1.0,"page")]
E+=[(T(25)-.1,"whoosh"),(T(25)-.05,"pop"),(T(25)+.2,"click"),(T(26)-.05,"whoosh"),(T(26)-.05,"ding"),(T(27)-.05,"whoosh"),(D["dur"]-1.0,"ding")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=rd("../../day01/src/assets/music.mp3")[:n];m=np.pad(m,(0,max(0,n-len(m))));m=m/max(1e-6,np.abs(m).max())
# duck: music at -24 dB under speech, -17 dB in gaps, smoothed; fade out the last 1.2 s
fr=SR//50;e=np.array([np.sqrt((v[i:i+fr]**2).mean()) for i in range(0,n,fr)]);sp=(e>.02).astype(float)
k=np.ones(15)/15;sp=np.clip(np.convolve(sp,k,"same")*1.5,0,1);g=np.repeat(.14-.08*sp,fr)[:n]
fo=int(1.2*SR);g[-fo:]*=np.linspace(1,0,fo)
mix=v+b[:n]+m*g;mix=mix*min(1,.97/np.abs(mix).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype(np.int16).tobytes());print("ok",len(E))
