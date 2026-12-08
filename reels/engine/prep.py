import json,re,subprocess,numpy as np,wave
err=subprocess.run("ffmpeg -i work/raw.wav -af silencedetect=noise=-38dB:d=0.22 -f null -",shell=True,capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",err)];en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",err)]
w=wave.open("work/raw.wav");SR=48000;x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
cuts=[]
for a,b in zip(st,en):
    keep=.28
    if 39<a<39.1 or 47.4<a<47.6: keep=.55
    if a>62: keep=b-a
    if b-a>keep: cuts.append((a+keep*.6,b-keep*.4))
out=[];pos=0;n8=int(.008*SR)
for a,b in cuts:
    seg=x[int(pos*SR):int(a*SR)].copy(); seg[-n8:]*=np.linspace(1,0,n8)
    if out: seg[:n8]*=np.linspace(0,1,n8)
    out.append(seg);pos=b
out.append(x[int(pos*SR):]);y=np.concatenate(out)
def m(t):
    r=t
    for a,b in cuts: r-=max(0,min(t,b)-a) if t>a else 0
    return r
y=np.concatenate([y,np.zeros(int(.9*SR),np.float32)])*.82
o=wave.open("work/vo.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((y*32767).astype(np.int16).tobytes())
W=json.load(open("work/words.json"))["words"]
cap="""Tumne ₹30,000~2 ka phone liya|par diye lagbhag ₹33,800!~4|Baaki paise 3 bhoot kha gaye|Aur teesre ko to|tum jaante bhi nahi!|Welcome to Day 1 of 50 days|Money Simply Told|Dukaan mein awaaz aayi|"Bas ₹2,750~3 mahina!"|Tumne socha,|itna to de dunga|Card diya...|aur peeche darwaza khula|Pehla bhoot: BYAAJ|18 percent maano|to saal mein ₹3,000~2 kha gaya|Ise to tum jaante the|Par wo akela|nahi aaya tha|Doosra bhoot:|PROCESSING FEE|GST ke saath ₹235~3|Chhota tha,|dikha hi nahi|Par sabse chaalaak|abhi chhupa hai|Teesra bhoot...|byaaj par bhi GST!|Tumne byaaj diya,|phir us byaaj par|tax bhi!|₹540~3 gayab!|Par ek sawal se|teeno pakde jaate hain|Card dene se pehle poochna|"Sab milakar,|total kitna dena padega?"|Ye us dost ko bhejo|jo phone EMI par|lene wala hai|Bhoot se pehle|tum pahuncho!"""
i=0;C=[]
for ch in cap.split("|"):
    toks=[]
    for tk in ch.split(" "):
        g=re.match(r"(.*)~(\d)$",tk);n=int(g[2]) if g else 1;tx=g[1] if g else tk
        toks.append([tx,round(m(W[i]["start"]),3),round(m(W[i+n-1]["end"]),3)]);i+=n
    C.append(toks)
print(i,len(W),"dur",len(y)/SR)
json.dump(dict(dur=len(y)/SR,chunks=C),open("work/t.json","w"))
for k,c in enumerate(C): print(k,c[0][1],c[-1][2]," ".join(t[0] for t in c))
