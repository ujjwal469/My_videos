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
E=[(0,"whoosh"),(0,"pop"),(.05,"ding"),(.3,"boing"),(.6,"pop")]
E+=[(T(2)-.05,"whoosh"),(T(2),"pop"),(T(3)-.05,"whoosh"),(T(3),"stamp")]                          # hook: bg, FREE text, Rahul 20 pulse
E+=[(T(4)-.1,"whoosh"),(T(4)-.05,"pop"),(T(4)+.1,"page"),(T(5),"pop"),(T(5)+.15,"click")]          # Rahul, calendar, phone, tag
E+=[(T(6)-.1,"whoosh"),(T(6)-.05,"page"),(T(7)+.1,"stamp")]                                        # bill 15 Dec, 1 DIN BAAD
E+=[(T(8)-.1,"whoosh"),(T(8)-.05,"pop"),(T(8)+.1,"page"),(T(8)+.8,"pop")]                          # Priya, calendar, tag
E+=[(T(9)-.1,"whoosh"),(T(9),"pluck"),(T(10)-.05,"page"),(T(10)+.6,"stamp")]                       # arrow, bill, 1 MAHINA BAAD
E+=[(T(11)-.1,"whoosh"),(T(11)-.05,"page"),(T(11)+.2,"page"),(T(12),"boing")]                      # two bills, ?
E+=[(T(13)-.1,"whoosh"),(T(13)-.05,"pop"),(T(13)+.1,"pop"),(T(14)-.05,"boom"),(T(14)+.05,"stamp")] # both, 3 JAN
E+=[(T(15)-.1,"whoosh"),(T(15)-.05,"pop"),(T(15)+.05,"boing")]                                     # KYUN, card, Gullu
E+=[(T(16)-.1,"whoosh"),(T(16)-.05,"ding"),(T(16)+.4,"ding"),(T(16)-.05,"pop")]                    # timeline bills
E+=[(T(18)-.1,"whoosh"),(T(18),"ding"),(T(18)+.3,"pop"),(T(18)+.6,"pop"),(T(18)+.2,"click")]      # 3 JAN, Priya, Rahul dots, text
E+=[(T(19)-.1,"whoosh"),(T(19)-.05,"pop"),(T(20)-.2,"pluck"),(T(20)+.25,"ding")]                   # Priya, bracket, EK HI BILL
E+=[(T(21)-.1,"whoosh"),(T(21)-.05,"drop"),(T(21)+.3,"pop"),(T(21)+.4,"chaching")]                 # bars, Priya cheer
E+=[(T(22)-.1,"whoosh"),(T(22)-.1,"page"),(T(22)-.05,"pop"),(T(22),"boing"),(T(23)-.05,"pop")]     # seekh header, card, Gullu, box
E+=[(T(24)-.1,"whoosh"),(T(24)-.05,"pop"),(T(24)+.4,"pop"),(T(25),"ding"),(T(25)+.4,"page")]       # hisaab rows, notes
E+=[(T(26)-.1,"whoosh"),(T(26)-.05,"pop"),(T(26)+.2,"click"),(T(27)-.05,"whoosh"),(T(27)-.05,"ding"),(T(28)-.05,"whoosh"),(D["dur"]-1.0,"ding")]
for t,k in E:
    x=S[k];x=x/max(1e-6,np.abs(x).max());i=int(max(0,t)*SR);b[i:i+len(x)]+=G[k]*x
m=rd("../../day01/src/assets/music.mp3")[:n];m=np.pad(m,(0,max(0,n-len(m))));m=m/max(1e-6,np.abs(m).max())
# duck: music at -24 dB under speech, -17 dB in gaps, smoothed; fade out the last 1.2 s
fr=SR//50;e=np.array([np.sqrt((v[i:i+fr]**2).mean()) for i in range(0,n,fr)]);sp=(e>.02).astype(float)
k=np.ones(15)/15;sp=np.clip(np.convolve(sp,k,"same")*1.5,0,1);g=np.repeat(.14-.08*sp,fr)[:n]
fo=int(1.2*SR);g[-fo:]*=np.linspace(1,0,fo)
mix=v+b[:n]+m*g;mix=mix*min(1,.97/np.abs(mix).max())
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((mix*32767).astype(np.int16).tobytes());print("ok",len(E))
