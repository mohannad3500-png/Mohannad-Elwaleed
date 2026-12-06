"""Long videos for TV viewing (about 30-35 minutes since the channel was verified, 16:9): joins the stories listed in launch/mixes.json
and squeezes the result under 95 MB so it can be imported from GitHub.
   Usage: python3 scripts/build_mix.py safety_1 [kindness_1 ...]      writes videos/mix_<name>.mp4
Build a mix only after its episodes have the upgraded look and sound."""
import json, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MIXES = json.loads((ROOT / "launch/mixes.json").read_text())
LIMIT_MB = 92
WIDE = ("[0:v]split=2[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:2,"
        "eq=brightness=0.04[bg];[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,fps=30,format=yuv420p[v]")


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True, check=True).stdout)


for name in sys.argv[1:]:
    parts = [ROOT / f"videos/{e}.mp4" for e in MIXES[name]["episodes"]]
    total = sum(dur(p) for p in parts)
    audio_k = 96
    video_k = int(LIMIT_MB * 8 * 1024 / total - audio_k - 12)  # kbit/s that keeps the file under the limit
    assert video_k >= 220, f"mix_{name}: {total / 60:.0f} min is too long to fit under {LIMIT_MB} MB with good quality"
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as lst:
        lst.write("".join(f"file '{p}'\n" for p in parts))
    out = ROOT / f"videos/mix_{name}.mp4"
    tmp = out.with_suffix(".part.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst.name, "-filter_complex", WIDE,
                    "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-tune", "animation", "-b:v", f"{video_k}k",
                    "-maxrate", f"{int(video_k * 1.4)}k", "-bufsize", f"{video_k * 2}k", "-c:a", "aac", "-b:a", f"{audio_k}k",
                    "-ar", "48000", "-movflags", "+faststart", str(tmp)], check=True)
    Path(lst.name).unlink()
    tmp.replace(out)
    mb = out.stat().st_size / 2 ** 20
    assert mb < 99, f"{out.name} is {mb:.0f} MB, too big for GitHub"
    print(f"mix_{name}: {total / 60:.1f} min, {mb:.0f} MB, {video_k} kbit/s video", flush=True)
