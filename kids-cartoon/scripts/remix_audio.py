"""Adds background music + sound effects under the narration of finished videos.
   Usage: python3 scripts/remix_audio.py ep75 [ep76 ...]        (episodes: rewrites videos/epNN.mp4)
          python3 scripts/remix_audio.py compilation_8           (rebuilds the compilation's audio from its 10 episode mixes)
Music: one of three original loops (public/audio/theme*.wav), ducked under the voice. SFX: a pop when each picture
appears, a whoosh between scenes. Loudness normalised to -14 LUFS (YouTube's level)."""
import json, re, subprocess, sys, wave
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SR = 48000
MIX = ROOT / "out/mix"; MIX.mkdir(parents=True, exist_ok=True)


def read_wav(p):
    with wave.open(str(p)) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).astype(np.float32) / 32767
    return a.mean(1)


def write_wav(p, x):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


SFX = {k: read_wav(ROOT / f"public/audio/{k}.wav") for k in ("pop", "whoosh", "chime")}
norm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower())


def run(*a):
    subprocess.run(a, check=True, capture_output=True)


def duration(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)


def episode_mix(eid):
    out = MIX / f"{eid}.wav"
    if out.exists():
        return out
    n = int(eid[2:])
    script = json.loads((ROOT / f"episodes/{eid}.json").read_text())
    timing = json.loads((ROOT / f"src/episodes/{eid}.timing.json").read_text())
    dur = duration(ROOT / f"out/{eid}.mp4")
    N = int(dur * SR)
    sfx = np.zeros(N + SR)

    def put(x, t, g):
        i = int(t * SR); sfx[i:i + len(x)] += g * x[: len(sfx) - i]

    for k, (sc, tm) in enumerate(zip(script["scenes"], timing["scenes"])):
        if k > 0:
            put(SFX["whoosh"], max(0, tm["start"] - 0.2), 0.35)
        for p in sc.get("props", []):
            if isinstance(p, dict):
                for it in p["items"]:
                    w = next((w for w in tm["words"] if norm(w["w"]).startswith(norm(it["word"]))), None)
                    if w:
                        put(SFX["pop"], w["s"], 0.5)
            elif p in ("sparkles", "hearts", "fireworks", "rainbow"):
                put(SFX["chime"], tm["start"] + 0.3, 0.3)
    sfx_path = MIX / f"{eid}_sfx.wav"; write_wav(sfx_path, sfx[:N])
    theme = ROOT / f"public/audio/theme{n % 3 + 1}.wav"
    voice = MIX / f"{eid}_voice.wav"
    run("ffmpeg", "-y", "-v", "error", "-i", str(ROOT / f"out/{eid}.mp4"), "-vn", "-ac", "1", "-ar", str(SR), str(voice))
    fade = max(0.0, dur - 1.5)
    run("ffmpeg", "-y", "-v", "error", "-i", str(voice), "-stream_loop", "-1", "-i", str(theme), "-i", str(sfx_path),
        "-filter_complex",
        f"[1:a]aresample={SR},pan=mono|c0=0.5*c0+0.5*c1,volume=0.22,atrim=0:{dur},afade=t=in:d=0.6,afade=t=out:st={fade}:d=1.5[m];"
        f"[0:a]asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350[md];"
        f"[v][md][2:a]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample={SR}",
        "-ac", "1", "-ar", str(SR), str(out))
    voice.unlink(); sfx_path.unlink()
    return out


def mux(video, audio):
    tmp = video.with_suffix(".tmp.mp4")
    run("ffmpeg", "-y", "-v", "error", "-i", str(video), "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-shortest", "-movflags", "+faststart", str(tmp))
    tmp.replace(video)


for target in sys.argv[1:]:
    if target.startswith("ep"):
        mux(ROOT / f"videos/{target}.mp4", episode_mix(target))
    else:
        c = int(target.split("_")[1])
        parts = [episode_mix(f"ep{i:02d}") for i in range((c - 1) * 10 + 1, c * 10 + 1)]
        lst = MIX / f"{target}.txt"; lst.write_text("".join(f"file '{p}'\n" for p in parts))
        cat = MIX / f"{target}.wav"
        run("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(cat))
        mux(ROOT / f"videos/{target}.mp4", cat)
    print("done", target, flush=True)
