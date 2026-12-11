# Joins the chosen eleven_v3 lines. Voice is never cut or sped up: only pure silence (RMS<0.004) before the first sound
# of a line is reduced to 0.06 s, and the silent dramatic pause inside line 11 is reduced to 0.9 s.
import json,re,numpy as np,wave
from lines import SEL
G=json.load(open("gen.json"));SR=48000;out=[];C=[];LS=[];t0=0.12
out.append(np.zeros(int(t0*SR),np.float32))
import os,subprocess
def rd(i):
    if not os.path.exists(f"work/g{i:02d}.wav"):
        subprocess.run(["curl","-s","-o",f"work/g{i:02d}.mp3",G[i]["url"]],check=True)
        subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",f"work/g{i:02d}.mp3","-ar","48000","-ac","1",f"work/g{i:02d}.wav"],check=True)
    w=wave.open(f"work/g{i:02d}.wav");return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
for k,e_ in enumerate(SEL):
    gi,cap,gap=e_[:3];x=rd(gi);ws=[list(w) for w in G[gi]["words"] if not w[0].endswith("]")];sp=G[gi]["sp"]
    if len(e_)>3:
        a,b=e_[3],e_[4];allw=ws;ws=allw[a:b]
        s0=(allw[a-1][2]+allw[a][1])/2 if a>0 else 0;s1=(allw[b-1][2]+allw[b][1])/2 if b<len(allw) else len(x)/SR
        if a>0:assert np.abs(x[int(s0*SR)-480:int(s0*SR)+480]).max()<.03
        x=x[int(s0*SR):int(s1*SR)];ws=[[w,s-s0,e2-s0] for w,s,e2 in ws]
    fr=int(.01*SR);e=np.array([np.sqrt((x[j:j+fr]**2).mean()) for j in range(0,len(x)-fr,fr)])
    lead=max(0,(np.argmax(e>.004))*.01-.06);x=x[int(lead*SR):];ws=[[a,b-lead,c-lead] for a,b,c in ws]
    if gi==11:
        a,b=1.75-lead,3.70-lead;seg=x[int(a*SR):int(b*SR)];assert np.abs(seg).max()<.02,np.abs(seg).max()
        cutlen=(b-a)-.9;x=np.concatenate([x[:int(a*SR)],x[int((a+cutlen)*SR):]]);ws=[[w,s-(cutlen if s>b else 0),e_-(cutlen if s>b else 0)] for w,s,e_ in ws]
    out.append(x);LS.append([sp,t0,t0+len(x)/SR]);i=0
    for ch in cap.split("|"):
        toks=[]
        for tk in ch.split(" "):
            g=re.match(r"(.*)~(\d)$",tk);n=int(g[2]) if g else 1;tx=g[1] if g else tk
            toks.append([tx,round(t0+ws[i][1],3),round(t0+ws[i+n-1][2],3)]);i+=n
        C.append({"sp":sp,"line":k,"w":toks})
    assert i==len(ws),(k,i,len(ws))
    out.append(np.zeros(int(gap*SR),np.float32));t0+=len(x)/SR+gap
y=np.concatenate(out+[np.zeros(int(.55*SR),np.float32)]);y=y/np.abs(y).max()*.85
o=wave.open("work/vo.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((y*32767).astype(np.int16).tobytes())
json.dump(dict(dur=len(y)/SR,chunks=C,lines=LS),open("work/t.json","w"),ensure_ascii=False)
print("dur",len(y)/SR)
for k,c in enumerate(C):print(k,c["sp"],c["line"],c["w"][0][1],c["w"][-1][2]," ".join(w[0] for w in c["w"]))
