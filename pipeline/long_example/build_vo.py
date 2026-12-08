import json,subprocess,numpy as np,wave
SR=48000
def rd(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout,np.int16)
def wd(p):
    d=json.load(open(p)); d=d["words"] if isinstance(d,dict) else d
    return [(x["text"],x["start"],x["end"]) for x in d if x.get("type","word")=="word"]
caps=open("work/captions.txt").read().strip().split("\n"); vo=open("work/voice.txt").read().strip().split("\n")
NEW="""Ab jaane se pehle, teen galatfehmiyan bhi tod lete hain. | अब जाने से पहले, तीन ग़लतफ़हमियाँ भी तोड़ लेते हैं।
Pehli. Thoda udhaar baaki rakhne se, CIBIL score badhta hai. | पहली। थोड़ा उधार बाकी रखने से, CIBIL score बढ़ता है।
Galat! Score ke liye byaaj dena zaroori nahi. Bill time pe poora bharna hi, achhi aadat hai. | ग़लत! Score के लिए ब्याज देना ज़रूरी नहीं। Bill time पे पूरा भरना ही, अच्छी आदत है।
Doosri. Minimum due bhar diya, matlab udhaar chuk gaya. | दूसरी। Minimum due भर दिया, मतलब उधार चुक गया।
Galat! Aapne sirf late fee se chhutti li hai. Udhaar wahin baitha hai. | ग़लत! आपने सिर्फ़ late fee से छुट्टी ली है। उधार वहीं बैठा है।
Teesri. Reward points se, byaaj ka paisa nikal aata hai. | तीसरी। Reward points से, ब्याज का पैसा निकल आता है।
Zara hisaab lagao. ₹50,000 ke kharche pe, maan lo 1% reward mila. Yaani ₹500. | ज़रा हिसाब लगाओ। पचास हज़ार के खर्चे पे, मान लो एक percent reward मिला। यानी पाँच सौ रुपये।
Aur byaaj laga, ek hi mahine mein ₹1,660. | और ब्याज लगा, एक ही महीने में सोलह सौ साठ।
Ab batao, kisne kisko reward diya? | अब बताओ, किसने किसको reward दिया?""".split("\n")
if len(caps)==121:
    caps[107:107]=[l.split(" | ")[0] for l in NEW]; vo[107:107]=[l.split(" | ")[1] for l in NEW]
    caps[6]=caps[6].replace("₹2.45 lakh","₹2.5 lakh")
    open("work/captions.txt","w").write("\n".join(caps)+"\n"); open("work/voice.txt","w").write("\n".join(vo)+"\n")
P={k:(rd(f"work/p{k}.mp3"),wd(f"work/w{k}.json")) for k in(1,2,3)}
CUT=192.03; B=0.42
segs=[];T=0.;W=[]
def add(k,a,b):
    global T
    x,w=P[k]; y=x[int(a*SR):int(b*SR)]; segs.append(y)
    for t,s,e in w:
        if s>=a-.01 and s<b-.02: W.append((t,round(T+s-a,3),round(T+e-a,3)))
    T+=len(y)/SR
def gap(g):
    global T; segs.append(np.zeros(int(g*SR),np.int16)); T+=int(g*SR)/SR
add(1,0,len(P[1][0])/SR);gap(B);add(2,0,CUT);gap(.25);add(3,0,len(P[3][0])/SR);gap(B);add(2,CUT,len(P[2][0])/SR);gap(.9)
y=np.concatenate(segs); w=wave.open("work/vo.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(y.tobytes());w.close()
LW=[];i=0
for l in vo:
    n=len(l.split()); chunk=W[i:i+n]; assert [c[0] for c in chunk]==l.split(),(l,chunk); LW.append(chunk); i+=n
assert i==len(W)
json.dump(LW,open("work/linewords.json","w"),ensure_ascii=False)
print(T,T/60,len(vo),len(W)/T); 
g=[(round(W[j+1][1]-W[j][2],2),W[j][0],W[j][1]) for j in range(len(W)-1)]; print(sorted(g)[-5:])
