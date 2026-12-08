import subprocess, os, sys
from multiprocessing import Pool
from folk2d.draw import W, H
import story
CH = 1500
def job(f): return story.frame(f).tobytes()
if __name__ == "__main__":
    os.makedirs("work/chunks", exist_ok=True)
    with Pool(os.cpu_count()) as pool:
        for k, a in enumerate(range(0, story.N, CH)):
            out = f"work/chunks/c{k:03d}.mp4"
            if os.path.exists(out): continue
            b = min(story.N, a + CH); tmp = out + ".part.mp4"
            p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                                  "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
            for b_ in pool.imap(job, range(a, b), chunksize=4): p.stdin.write(b_)
            p.stdin.close(); p.wait(); os.rename(tmp, out); print("chunk", k, b, flush=True)
    with open("work/chunks/list.txt", "w") as fl:
        for k in range(0, (story.N + CH - 1) // CH): fl.write(f"file 'c{k:03d}.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "work/chunks/list.txt", "-c", "copy", "work/video_noaudio.mp4"], check=True)
    print("done")
