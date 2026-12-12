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
E=[(0,"boom"),(.05,"whoosh")]+[(.15+k*1.11,"pop") for k in range(3)]
E+=[(T(1),"scratch"),(T(1)+.1,"boom"),(T(1)+.35,"pop")]
E+=[(T(2),"whoosh"),(T(2)+.2,"pop"),(T(2)+.45,"pluck"),(T(2)+.75,"stamp")]
E+=[(T(3),"whoosh"),(T(3)+.15,"page"),(T(3)+.6,"pluck")]
E+=[(T(4),"whoosh"),(T(4)+.25,"pop"),(T(6)-.15,"pop")]
E+=[(T(7),"whoosh"),(T(7)+.2,"pop"),(T(8),"pop"),(T(8)+.45,"whoosh"),(T(8)+.85,"stamp")]
E+=[(T(9),"whoosh"),(T(9)+.15,"pluck"),(T(9)+.6,"ding")]
E+=[(T(10),"whoosh"),(T(10)+.1,"drop"),(T(10)+.95,"pop")]+[(T(10)+1.2+k*.5,"click") for k in range(2)]
E+=[(T(11),"whoosh"),(T(11)+.5,"pop")]
E+=[(T(12),"whoosh")]+[(T(12)+i*.22+.05,"pop") for i in range(4)]+[(T(12)+i*.22+.25,"stamp") for i in range(4)]
E+=[(T(13),"boom"),(T(13)+.05,"whoosh")]
E+=[(T(14),"whoosh")]+[(T(14)+k/7,"click") for k in range(12)]+[(T(14)+11/7+.05,"ding")]
E+=[(T(15),"whoosh")]+[(T(15)+i*.25/3+.05,"pop") for i in range(5)]
E+=[(T(16),"whoosh")]+[(T(16)+(i*.18+1)/1.6-.05,"boing") for i in range(4)]
E+=[(T(17),"whoosh"),(T(17)+.75,"chaching"),(T(17)+.4,"pluck")]
E+=[(T(19),"whoosh"),(T(19)+.1,"page"),(T(19)+.5,"ding"),(T(20)+1.3,"whoosh"),(T(21),"whoosh"),(T(21)+.1,"pluck"),(T(21)+.3,"pop")]
E+=[(T(22),"whoosh"),(T(22)+.4,"pop"),(T(24),"boing"),(T(24)+.3,"pop")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=v+b[:n];m=m*min(1,.97/np.abs(m).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes());print("ok",len(E))
