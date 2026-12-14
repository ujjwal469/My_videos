# Real SFX (vidIQ library) on every new element, ~12 dB under the voice. No music.
import json,numpy as np,wave,subprocess
SR=48000
D=json.load(open("work/t.json"));CH=D["chunks"];T=lambda k:CH[k]["w"][0][1]
def rd(p):
    x=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-f","s16le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout
    return np.frombuffer(x,np.int16).astype(np.float32)/32768
v=rd("work/vo.wav");n=len(v);b=np.zeros(n+SR*5,np.float32)
S={k:rd(f"sfx/{k}.wav") for k in["whoosh","pop","chaching","drop","ding","scratch","boing","page","boom","pluck","stamp","click"]}
G={"whoosh":.22,"pop":.3,"chaching":.16,"drop":.22,"ding":.15,"scratch":.18,"boing":.16,"page":.18,"boom":.2,"pluck":.18,"stamp":.22,"click":.2}
L8=D["lines"][8][2]
E=[(0,"boom"),(.05,"whoosh"),(.2,"pop"),(.45,"pluck")]
E+=[(T(1),"whoosh")]+[(T(1)+k/3.4,"pop") for k in range(4)]+[(T(1)+3/3.4+.05,"chaching"),(T(1)+1.0,"boing"),(T(1)+1.05,"scratch")]
E+=[(T(3),"whoosh"),(T(3)+.15,"pop")]
E+=[(T(4),"whoosh"),(T(4)+.1,"pop"),(T(4)+.45,"stamp")]
E+=[(T(6),"whoosh"),(T(6)+.3,"scratch"),(T(6)+.6,"drop"),(T(6)+.9,"pop")]
E+=[(T(8),"whoosh"),(T(8)+.2,"page"),(T(9),"ding")]
E+=[(T(10),"whoosh"),(T(10)+.1,"pop"),(T(10)+.6,"pluck")]
E+=[(T(12),"whoosh"),(T(12)+.15,"pop")]
E+=[(T(13),"boom"),(T(13)+.05,"whoosh")]
E+=[(T(14),"whoosh")]+[(T(14)+i*.067+.05,"pop") for i in range(5)]+[(T(14)+.55+k*.15,"click") for k in range(6)]
E+=[(T(15),"whoosh"),(T(15)+.6,"pluck"),(T(17)-.1,"boing")]+[(T(17)+k*.25,"click") for k in range(4)]
E+=[(T(18),"whoosh"),(T(18)+.1,"pluck"),(T(20)-.2,"pop"),(T(20)+.6,"ding")]
E+=[(T(21),"whoosh"),(T(21)+.1,"page"),(T(23),"whoosh")]
E+=[(L8+.05,"whoosh"),(L8+.35,"stamp")]
E+=[(T(26),"whoosh"),(T(26)+.2,"pop")]
E+=[(T(27),"whoosh"),(T(27)+.4,"pluck")]
E+=[(T(29)+.6,"whoosh"),(T(29)+.8,"chaching")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=v+b[:n];m=m*min(1,.97/np.abs(m).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes());print("ok",len(E))
