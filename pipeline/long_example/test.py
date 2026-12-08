import story,time,sys
from PIL import Image,ImageDraw
from multiprocessing import Pool
def sheet(args):
    k,fs=args; tw,th=640,360; sh=Image.new("RGB",(3*tw,4*(th+20))); d=ImageDraw.Draw(sh)
    for i,(ln,f) in enumerate(fs):
        sh.paste(story.frame(f).resize((tw,th)),((i%3)*tw,(i//3)*(th+20))); d.text(((i%3)*tw+5,(i//3)*(th+20)+th+3),f"L{ln} f{f}",fill="white")
    sh.save(f"work/sheet{k:02d}.jpg",quality=85)
if __name__=="__main__":
    t=time.time(); [story.frame(q) for q in (100,3000,6000,9000)]; print("s/frame",(time.time()-t)/4,story.N)
    OFF=float(sys.argv[2]) if len(sys.argv)>2 else .96; fs=[(i,int(story.L(i)+(story.L(i+1)-story.L(i))*OFF)) for i in range(story.NL)]
    if len(sys.argv)>1 and sys.argv[1]!="all": w=set(map(int,sys.argv[1].split(","))); fs=[x for x in fs if x[0] in w]
    with Pool(2) as p: p.map(sheet,[(k,fs[a:a+12]) for k,a in enumerate(range(0,len(fs),12))])
