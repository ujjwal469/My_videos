import json, subprocess, numpy as np, wave
raw=json.load(open("work/align_raw.json")); p1,p2,durs=raw[0],raw[1],raw[2]
SR=48000
def load(p):
    x=subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout
    return np.frombuffer(x,np.int16).astype(np.float32)/32767
a1,a2=load("work/p1.mp3"),load("work/p2.mp3")
lines=[(a,b,0) for a,b in p1]+[(a,b,1) for a,b in p2]
GAP=0.0; HEAD=0.3; TAIL=1.5  # no pauses between sections (channel rule)
SECT={8,12,30,40,59,81,106,113,126,141,148}
# cut points in each part: section starts inside a part -> midpoint of silence before it
out=[np.zeros(int(HEAD*SR))]; offs=[]; t=HEAD
segs=[]  # (part, s0, s1)
cuts={0:[0.0],1:[0.0]}
for i,(a,b,p) in enumerate(lines):
    if i in SECT and i!=59:
        prev=lines[i-1]; cuts[p].append((prev[1]+a)/2)
for p,arr,d in ((0,a1,durs[0]),(1,a2,durs[1])):
    cs=cuts[p]+[d]
    for k in range(len(cs)-1):
        segs.append((p,cs[k],cs[k+1]))
final=[]; T=HEAD; mapping=[]
for j,(p,s0,s1) in enumerate(segs):
    if j>0: out.append(np.zeros(int(GAP*SR))); T+=GAP
    arr=a1 if p==0 else a2
    out.append(arr[int(s0*SR):int(s1*SR)]); mapping.append((p,s0,s1,T)); T+=s1-s0
out.append(np.zeros(int(TAIL*SR))); T+=TAIL
vo=np.concatenate(out)
w=wave.open("work/vo.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(vo,-1,1)*32767).astype(np.int16).tobytes()); w.close()
LT=[]
for a,b,p in lines:
    for (pp,s0,s1,T0) in mapping:
        if pp==p and s0-1e-6<=a<s1:
            LT.append([round(T0+a-s0,3),round(T0+min(b,s1)-s0,3)]); break
json.dump(LT,open("work/lines.json","w"))
print(len(LT), "total", len(vo)/SR)
