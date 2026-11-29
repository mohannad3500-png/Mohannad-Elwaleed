"""Join 10 compilations into one long season video and write its chapter list.
Usage: python3 scripts/make_season.py 1   (compilations 1-10)  |  2  (11-20)"""
import json, subprocess, sys
s = int(sys.argv[1]); comps = range(10 * s - 9, 10 * s + 1)
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
eps = json.load(open("launch/videos.json"))["episodes"]
lst = f"out/season/list{s}.txt"
open(lst,"w").write("".join(f"file '{__import__('os').path.abspath(f'videos/compilation_{c}.mp4')}'\n" for c in comps))
out = f"out/season/season_{s}.mp4"
subprocess.check_call(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",lst,"-c","copy","-movflags","+faststart",out])
t0, lines = 0.0, []
def ts(t):
    t = int(t); h, m, sec = t // 3600, t % 3600 // 60, t % 60
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"
for c in comps:
    t = t0
    for n in range(10 * c - 9, 10 * c + 1):
        e = eps[n - 1]; lines.append(f"{ts(t)} {e['title'].split(' | ')[0]}"); t += dur(f"videos/ep{n:02d}.mp4")
    t0 += dur(f"videos/compilation_{c}.mp4")
open(f"out/season/chapters_{s}.txt","w").write("\n".join(lines))
print(out, round(dur(out)/60,1), "min", len("\n".join(lines)), "chars of chapters")
