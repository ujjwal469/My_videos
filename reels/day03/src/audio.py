import numpy as np,wave,story as s
exec(open('sfx_base.py').read().split('T=s.T')[0].split('import numpy as np,wave,story as s')[1])
T=s.T
E=[(.05,"ding"),(T(1)+.1,"cash"),(T(2)+.2,"whoosh"),(T(2)+.45,"lock"),(T(3),"pop"),(T(4),"whoosh"),(T(5),"pop"),(T(6)+.2,"flip"),(T(7)+.6,"boing"),(T(8),"pop"),(T(9),"squeak"),(T(10)+.4,"pop"),(T(11)+.3,"whoosh"),(T(12)+.8,"lock"),(T(13)+.3,"snip"),(T(13)+.5,"thud"),(T(14),"whoosh"),(T(15),"thud"),(T(16),"ding"),(T(17)+.5,"flip"),(T(18),"pop"),(T(19)+.1,"pop"),(T(20),"spook"),(T(21)+1.2,"swipe"),(T(22),"stamp"),(T(23)+.45,"poof"),(T(24),"door"),(T(24)+.6,"lock"),(T(25),"pop"),(T(26),"swipe"),(T(27),"cash"),(T(27)+.5,"ding")]
for t,k in E:
    x=F[k]();i=int(max(0,t)*SR);g={"whoosh":.18,"spook":.12,"door":.14,"thud":.3,"ding":.14,"cash":.16,"lock":.25,"stamp":.3,"snip":.22,"poof":.2}.get(k,.18);b[i:i+len(x)]+=g*x/np.abs(x).max()
m=v+b[:n];pk=np.abs(m).max();m=m*min(1,.97/pk);print("peak",pk)
o=wave.open("work/mix.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes())
