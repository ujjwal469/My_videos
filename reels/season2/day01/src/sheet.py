import sys,story as s
from PIL import Image
fr=[]
for i,(a,f) in enumerate(s.SH):
    b=s.SH[i+1][0] if i+1<len(s.SH) else s.D["dur"]
    fr+=[int((a+.15)*30),int((a+(b-a)*.6)*30),int((b-.1)*30)]
fr[0]=0
sh=Image.new("RGB",(9*216,((len(fr)+8)//9)*384))
for i,f in enumerate(fr):sh.paste(Image.frombuffer("RGB",(1080,1920),s.raw(f),"raw","BGRX",0,1).resize((216,384)),((i%9)*216,(i//9)*384))
sh.save(sys.argv[1]);print(len(fr))
