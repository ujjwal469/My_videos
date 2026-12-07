import subprocess, re, json, numpy as np, wave
SR=48000
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","work/vo_raw.mp3","-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32767
out=subprocess.run(["ffmpeg","-i","work/vo_raw.mp3","-af","silencedetect=noise=-40dB:d=0.16","-f","null","-"],capture_output=True,text=True).stderr
st=[float(v) for v in re.findall(r"silence_start: ([\d.]+)",out)]; en=[float(v) for v in re.findall(r"silence_end: ([\d.]+)",out)]
KEEP=0.26
pieces=[]; cur=0.0; mp=[]; T=0.0
for s,e in zip(st,en):
    if s<0.05: cur=e; continue
    pieces.append((cur,s)); mp.append((cur,s,T)); T+=s-cur
    gap=min(e-s,KEEP); pieces.append(("gap",gap)); T+=gap; cur=e
dur=len(x)/SR
if dur-cur>0.02: pieces.append((cur,dur)); mp.append((cur,dur,T)); T+=dur-cur
seg=[]
for p in pieces:
    if p[0]=="gap": seg.append(np.zeros(int(p[1]*SR)))
    else: seg.append(x[int(p[0]*SR):int(p[1]*SR)])
y=np.concatenate(seg+[np.zeros(int(0.6*SR))])
w=wave.open("work/vo.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close()
def M(t):
    for a,b,T0 in mp:
        if a-1e-3<=t<=b+1e-3: return T0+min(max(t,a),b)-a
    # in a gap: map to next piece start
    for a,b,T0 in mp:
        if t<a: return T0
    return mp[-1][2]+mp[-1][1]-mp[-1][0]
L=[(0.0,3.634),(4.075,6.014),(6.223,9.532),(9.683,10.298),(10.809,14.338),(14.779,18.205),(18.588,21.177),(21.455,24.253),(24.579,27.075),(27.678,29.942),(30.383,33.367),(33.611,35.317),(35.642,38.649),(39.091,41.796),(41.912,44.211),(44.814,47.380),(47.763,50.805)]
LT=[[round(M(a),3),round(M(b),3)] for a,b in L]
json.dump(LT,open("work/lines.json","w"))
print("old",round(dur,2),"new",round(len(y)/SR,2)); print(LT)
EV={"phone":2.171,"card":2.45,"40k":8.208,"total":16.231,"min":17.45,"latefee":19.354,"byaaj":20.364,"35":22.605,"42":26.088,"ifp":28.352,"khatam":29.443,"28k":32.473,"9k":34.656,"15y":37.581,"15L":41.018,"fullbill":43.212,"more":46.173,"link":49.807,"main":10.809,"jaal":13.92}
json.dump({k:round(M(v),3) for k,v in EV.items()},open("work/events.json","w"))
