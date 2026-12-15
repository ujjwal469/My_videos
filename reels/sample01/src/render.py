import subprocess,story as s
from multiprocessing import Pool
if __name__=="__main__":
    with Pool(2) as P:
        p=subprocess.Popen("ffmpeg -v error -nostats -y -f rawvideo -pix_fmt bgr0 -s 1080x1920 -r 30 -i - -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p work/v.mp4".split(),stdin=subprocess.PIPE)
        for a in range(0,s.N,60):
            for x in P.map(s.raw,range(a,min(s.N,a+60))):p.stdin.write(x)
        p.stdin.close();p.wait()
