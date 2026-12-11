# Real SFX (vidIQ library) on every new element, ~12 dB under the voice. No music.
import json,numpy as np,wave,subprocess
SR=48000
D=json.load(open("work/t.json"));CH=D["chunks"];T=lambda k:CH[k]["w"][0][1]
def rd(p):
    x=subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-f","s16le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout
    return np.frombuffer(x,np.int16).astype(np.float32)/32768
v=rd("work/vo.wav");n=len(v);b=np.zeros(n+SR*5,np.float32)
S={k:rd(f"sfx/{k}.wav") for k in["whoosh","pop","chaching","drop","ding","scratch","boing","page","boom","pluck"]}
G={"whoosh":.22,"pop":.3,"chaching":.16,"drop":.22,"ding":.15,"scratch":.18,"boing":.16,"page":.18,"boom":.2,"pluck":.18}
E=[(0,"boom"),(.05,"whoosh"),(T(1),"scratch"),(T(2),"whoosh"),(T(2)+.3,"pop"),(T(3),"whoosh")]
E+=[(T(3)+i*.12+.25,"drop") for i in range(8)]+[(T(3)+1.25,"chaching")]
E+=[(T(4),"pluck"),(T(4)+.15,"pop"),(T(7),"whoosh"),(T(7)+.35,"pop"),(T(8),"whoosh"),(T(8)+.8,"pop"),(T(10),"boing"),(T(10)+.25,"pop"),
(T(11),"whoosh"),(T(11)+.55,"page"),(T(11)+.7,"boom"),(T(12),"whoosh"),(T(12)+.2,"pop"),(T(12)+.37,"pop"),(T(12)+.53,"pop"),(T(12)+.9,"ding"),
(T(14),"whoosh"),(T(14)+.3,"pluck"),(T(15),"whoosh"),(T(15)+.4,"boom"),(T(16),"boing"),(T(16)+.6,"pop"),(T(17),"ding"),(T(17)+.5,"drop"),
(T(19),"whoosh"),(T(19)+.4,"pop"),(T(20)+.7,"chaching")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=v+b[:n];m=m*min(1,.97/np.abs(m).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes());print("ok",len(E))
