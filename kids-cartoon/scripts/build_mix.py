"""Long-form "20 minutes of stories" videos for TV viewing: mix K joins compilations 3K-2, 3K-1 and 3K
(30 stories, about 20-22 minutes, 16:9) and squeezes it under 95 MB so it can be imported from GitHub.
   Usage: python3 scripts/build_mix.py K [K ...]       writes videos/mix_K.mp4
Build a mix only after its three compilations have the upgraded look and sound."""
import subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMIT_MB = 92


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True, check=True).stdout)


for k in map(int, sys.argv[1:]):
    parts = [ROOT / f"videos/compilation_{c}.mp4" for c in range(3 * k - 2, 3 * k + 1)]
    total = sum(dur(p) for p in parts)
    audio_k = 96
    video_k = int(LIMIT_MB * 8 * 1024 / total - audio_k - 12)  # kbit/s that keeps the file under the limit
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as lst:
        lst.write("".join(f"file '{p}'\n" for p in parts))
    out = ROOT / f"videos/mix_{k}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst.name,
                    "-c:v", "libx264", "-preset", "medium", "-b:v", f"{video_k}k", "-maxrate", f"{int(video_k * 1.4)}k",
                    "-bufsize", f"{video_k * 2}k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", f"{audio_k}k",
                    "-movflags", "+faststart", str(out)], check=True)
    Path(lst.name).unlink()
    mb = out.stat().st_size / 2 ** 20
    assert mb < 99, f"{out.name} is {mb:.0f} MB, too big for GitHub"
    print(f"mix_{k}: {total / 60:.1f} min, {mb:.0f} MB, {video_k} kbit/s video")
