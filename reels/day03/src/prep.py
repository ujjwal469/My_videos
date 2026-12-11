import json,re,subprocess,numpy as np,wave
from lines import L,B
SR=48000;GAP={0:.25,1:.3};out=[];C=[];LS=[];t0=0.0
for k,(sp,u,ws,cap,dur) in enumerate(L):
    f=f"work/l{k:02d}.wav"
    subprocess.run(["curl","-s","-o",f"work/l{k:02d}.mp3",B+u],check=True)
    subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i",f"work/l{k:02d}.mp3","-ar","48000","-ac","1",f],check=True)
    w=wave.open(f);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    out.append(x);LS.append([sp,t0,t0+len(x)/SR])
    i=0
    for ch in cap.split("|"):
        toks=[]
        for tk in ch.split(" "):
            g=re.match(r"(.*)~(\d)$",tk);n=int(g[2]) if g else 1;tx=g[1] if g else tk
            toks.append([tx,round(t0+ws[i][0],3),round(t0+ws[i+n-1][1],3)]);i+=n
        C.append({"sp":sp,"line":k,"w":toks})
    assert i==len(ws),(k,i,len(ws))
    g=GAP.get(k,.08);out.append(np.zeros(int(g*SR),np.float32));t0+=len(x)/SR+g
y=np.concatenate(out+[np.zeros(int(.7*SR),np.float32)])
y=y/np.abs(y).max()*.85
o=wave.open("work/vo.wav","wb");o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((y*32767).astype(np.int16).tobytes())
json.dump(dict(dur=len(y)/SR,chunks=C,lines=LS),open("work/t.json","w"),ensure_ascii=False)
print("dur",len(y)/SR)
for k,c in enumerate(C):print(k,c["sp"],c["line"],c["w"][0][1],c["w"][-1][2]," ".join(w[0] for w in c["w"]))
