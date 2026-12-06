import subprocess, re, json
tts=[l for l in open("/home/claude/v1/tts.txt",encoding="utf-8").read().split("\n") if l.strip()]
parts=[("work/p1.mp3",tts[:59]),("work/p2.mp3",tts[59:])]
def segs(path):
    out=subprocess.run(["ffmpeg","-i",path,"-af","silencedetect=noise=-38dB:d=0.10","-f","null","-"],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",out)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",out)]
    dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",path],capture_output=True,text=True).stdout)
    en=en+[dur]*(len(st)-len(en)); sg=[]; cur=0.0; gaps=[]
    for s,e in zip(st,en):
        if s-cur>0.04: sg.append([cur,s]); gaps.append(e-s)
        cur=e
    if dur-cur>0.05: sg.append([cur,dur]); gaps.append(0)
    return sg,gaps,dur
res=[];durs=[]
for path,lines in parts:
    sg,gaps,dur=segs(path); durs.append(dur)
    w=[len(l.replace(" ",""))+1.0 for l in lines]
    speech=sum(b-a for a,b in sg); rate=speech/sum(w)
    n=len(sg); K=len(lines); INF=1e18
    dp=[[INF]*(n+1) for _ in range(K+1)]; bk=[[0]*(n+1) for _ in range(K+1)]; dp[0][0]=0
    for k in range(1,K+1):
        for j in range(k,n+1):
            for i in range(max(k-1,j-12),j):
                if dp[k-1][i]>=INF: continue
                d=sg[j-1][1]-sg[i][0]; e=w[k-1]*rate
                c=((d-e)/max(e,0.6))**2*4 - (1.5*min(gaps[j-1],0.8) if k<K else 0)
                v=dp[k-1][i]+c
                if v<dp[k][j]: dp[k][j]=v; bk[k][j]=i
    j=n; out=[]
    for k in range(K,0,-1):
        i=bk[k][j]; out.append([sg[i][0],sg[j-1][1]]); j=i
    res.append(out[::-1]); print(path,n,K)
json.dump([res[0],res[1],durs],open("work/align_raw.json","w"))
