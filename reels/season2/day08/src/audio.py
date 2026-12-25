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
E=[(0,"whoosh"),(0,"pop"),(.05,"ding"),(.3,"page"),(.6,"boing")]                                  # hook: bg, text, slip, Priya
E+=[(T(2)-.1,"whoosh"),(T(2)-.05,"chaching"),(T(3)-.05,"whoosh"),(T(3),"stamp")]                       # notes stack, -6,000 stamp
E+=[(T(4)-.1,"whoosh"),(T(4)-.05,"pop"),(T(4)+.05,"boom")]                                            # Priya worried, bank
E+=[(T(5)-.1,"whoosh"),(T(5)-.05,"ding"),(T(5)+.15,"drop"),(T(5)+.45,"drop")]                         # SMS, coins falling
E+=[(T(7)-.1,"whoosh"),(T(7)-.05,"pop"),(T(8)-.1,"boom")]                                             # Rahul, bank
E+=[(T(9)-.1,"whoosh"),(T(9)-.05,"page"),(T(10),"ding")]                                              # Rahul slip, tick
E+=[(T(11)-.1,"whoosh"),(T(11)-.05,"pop"),(T(11)+.1,"pop"),(T(11)+.2,"boing")]                        # both, ?
E+=[(T(13)-.1,"whoosh"),(T(13)-.05,"pop"),(T(13),"pluck"),(T(13)+.35,"scratch")]                     # Gullu, bars, limit line
E+=[(T(15)-.1,"whoosh"),(T(15)-.05,"stamp"),(T(15)+.3,"stamp")]                                       # NO CUT, CUT
E+=[(T(16)-.1,"whoosh"),(T(16)-.05,"pop"),(T(16)-.05,"click"),(T(16)+.5,"ding")]                     # Gullu, 10% box, TDS boxes
E+=[(T(17)-.1,"whoosh"),(T(17)-.05,"pop"),(T(17),"chaching"),(T(18),"stamp")]                         # Gullu, coins, cross
E+=[(T(19)-.1,"whoosh"),(T(19)-.05,"boom"),(T(19)+.1,"drop"),(T(20)-.05,"ding")]                      # sarkaar, coins, Priya ke naam
E+=[(T(21)-.1,"whoosh"),(T(21)-.05,"page"),(T(21)-.05,"pop")]                                         # tax paper, Gullu
E+=[(T(22)-.1,"whoosh"),(T(22)-.05,"page"),(T(23),"pluck"),(T(23)+.1,"pop"),(T(23)+.2,"chaching")]   # ITR, arrow, Priya, WAPAS
E+=[(T(24)-.1,"whoosh"),(T(24)-.1,"page"),(T(24)-.05,"pop"),(T(24)+.2,"click")]                       # seekh header, slip, Gullu, box
E+=[(T(25)-.1,"whoosh"),(T(25)-.1,"pop"),(T(25)+.4,"pop"),(T(26),"ding"),(T(26)+.5,"page")]           # hisaab rows, notes
E+=[(T(27)-.1,"whoosh"),(T(27)-.05,"pop"),(T(27)+.2,"click"),(T(28)-.05,"whoosh"),(T(28)-.05,"ding"),(T(29)-.05,"whoosh"),(D["dur"]-1.0,"ding")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=rd("../../day01/src/assets/music.mp3")[:n];m=np.pad(m,(0,max(0,n-len(m))));m=m/max(1e-6,np.abs(m).max())
# duck: music at -24 dB under speech, -17 dB in gaps, smoothed; fade out the last 1.2 s
fr=SR//50;e=np.array([np.sqrt((v[i:i+fr]**2).mean()) for i in range(0,n,fr)]);sp=(e>.02).astype(float)
k=np.ones(15)/15;sp=np.clip(np.convolve(sp,k,"same")*1.5,0,1);g=np.repeat(.14-.08*sp,fr)[:n]
fo=int(1.2*SR);g[-fo:]*=np.linspace(1,0,fo)
mix=v+b[:n]+m*g;mix=mix*min(1,.97/np.abs(mix).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype(np.int16).tobytes());print("ok",len(E))
