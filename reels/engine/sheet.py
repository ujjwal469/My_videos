import sys,cairo,story as s
from PIL import Image
fs=[int(a) for a in sys.argv[2:]];sh=Image.new("RGB",(7*270,((len(fs)+6)//7)*480))
for i,f in enumerate(fs):sh.paste(Image.frombuffer("RGB",(1080,1920),s.raw(f),"raw","BGRX",0,1).resize((270,480)),((i%7)*270,(i//7)*480))
sh.save(sys.argv[1])
