import story as s
fr=[]
for i,(a,f) in enumerate(s.SH):
    b=s.SH[i+1][0] if i+1<len(s.SH) else s.D["dur"]
    fr+= [int((a+(b-a)*.5)*30), int((b-.08)*30)]
print(" ".join(map(str,fr)))
