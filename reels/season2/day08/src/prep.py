# Reel 8. Joins the eleven_v3 lines. Voice never cut or sped up: only pure silence (RMS<0.004) before a line's first sound is reduced to 0.06 s,
# and pure digital silence after its last sound to 0.08 s (no voiced sample is ever removed).
import json,re,numpy as np,wave
from lines import SEL
G=json.load(open("gen.json"));SR=48000;out=[];C=[];LS=[];t0=0.1
out.append(np.zeros(int(t0*SR),np.float32))
for k,(gi,cap,gap) in enumerate(SEL):
    w=wave.open(f"work/g{gi:02d}.wav");x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    ws=[list(a) for a in G[gi]["words"]];sp=G[gi]["sp"]
    fr=int(.01*SR);e=np.array([np.sqrt((x[j:j+fr]**2).mean()) for j in range(0,len(x)-fr,fr)])
    lead=max(0,np.argmax(e>.004)*.01-.06);last=(len(e)-np.argmax(e[::-1]>.004))*.01+.08;x=x[int(lead*SR):int(last*SR)];ws=[[a,b-lead,min(c,last)-lead] for a,b,c in ws]
    out.append(x);LS.append([sp,t0,t0+len(x)/SR]);i=0
    for ch in cap.split("|"):
        toks=[]
        for tk in ch.split(" "):
            g=re.match(r"(.*)~(\d)$",tk);n=int(g[2]) if g else 1;tx=g[1] if g else tk
            toks.append([tx,round(t0+max(0,ws[i][1]),3),round(t0+ws[i+n-1][2],3)]);i+=n
        C.append({"sp":sp,"line":k,"w":toks})
    assert i==len(ws),(k,i,len(ws))
    out.append(np.zeros(int(gap*SR),np.float32));t0+=len(x)/SR+gap
y=np.concatenate(out+[np.zeros(int(.5*SR),np.float32)]);y=y/np.abs(y).max()*.85
o=wave.open("work/vo.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((y*32767).astype(np.int16).tobytes())
json.dump(dict(dur=len(y)/SR,chunks=C,lines=LS),open("work/t.json","w"),ensure_ascii=False)
print("dur",len(y)/SR)
for k,c in enumerate(C):print(k,c["sp"],c["line"],c["w"][0][1],c["w"][-1][2]," ".join(w[0] for w in c["w"]))
