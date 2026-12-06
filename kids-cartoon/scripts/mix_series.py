"""Sound for a series episode: theme song, music under each scene (ducked under the voices) and sound effects.

Usage: python3 scripts/mix_series.py s01e01     -> public/s01e01/mix.wav
"""
import json, subprocess, sys, wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SR = 48000


def read_wav(p):
    with wave.open(str(p)) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, ch).astype(np.float32) / 32767
    a = a.mean(1)
    if sr != SR:
        a = np.interp(np.arange(0, len(a), sr / SR), np.arange(len(a)), a).astype(np.float32)
    return a


def write_wav(p, x):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


SFX = {k: read_wav(ROOT / f"public/audio/{k}.wav")
       for k in ("pop", "whoosh", "chime", "boing", "steps", "tweet", "sparkle", "sad", "tada", "swish")}
BG_THEME = {"bedroom": 5, "bedroom2": 5, "beach": 6, "classroom": 7, "street": 8, "car": 8, "bathroom": 10,
            "kitchen": 10, "home": 3, "sunset": 5, "clinic": 7, "park": 4, "parkBusy": 9}


def main(eid):
    script = json.loads((ROOT / f"series/{eid}.json").read_text())
    timing = json.loads((ROOT / f"src/series/{eid}.timing.json").read_text())
    voice_src = ROOT / f"public/{eid}/voice.wav"
    import soundfile as sf
    v, vsr = sf.read(str(voice_src), dtype="float32")
    voice = np.interp(np.arange(0, len(v), vsr / SR), np.arange(len(v)), v).astype(np.float32)
    N = int(timing["duration"] * SR) + SR
    voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]
    music = np.zeros(N, np.float32)
    sfx = np.zeros(N + SR * 3, np.float32)

    def put(buf, x, t, g):
        i = int(t * SR)
        if i >= len(buf):
            return
        n = min(len(x), len(buf) - i)
        buf[i:i + n] += g * x[:n]

    def loop(theme, secs):
        a = read_wav(ROOT / f"public/audio/theme{theme}.wav")
        n = int(secs * SR)
        return np.tile(a, n // len(a) + 1)[:n]

    def fade(a, fi=0.8, fo=1.2):
        a = a.copy()
        i, o = int(fi * SR), int(fo * SR)
        a[:i] *= np.linspace(0, 1, min(i, len(a)))[: len(a[:i])]
        a[-o:] *= np.linspace(1, 0, min(o, len(a)))[-len(a[-o:]):]
        return a

    # Cold open under quiet music, then the short theme jingle loud and bright, then the title.
    i0, i1 = timing["intro"]
    first = timing["scenes"][0]["start"]
    cold = timing.get("cold")
    if cold:
        put(music, fade(loop(7, i0 + 0.3), 0.3, 0.5), 0, 0.18)
        for ln in cold["lines"]:
            if ln.get("sfx") in SFX:
                put(sfx, SFX[ln["sfx"]], ln["s"] - 0.05, 0.35)
            if ln.get("action") == "jump" and ln.get("sfx") != "boing":
                put(sfx, SFX["boing"], ln["s"], 0.2)
        put(sfx, SFX["whoosh"], max(0, i0 - 0.2), 0.4)
    put(music, fade(loop(1, i1 - i0 + 0.4), 0.05, 0.8), i0, 0.9)
    put(sfx, SFX["sparkle"], i0 + 0.1, 0.3)
    put(music, fade(loop(2, first - i1), 0.3, 0.8), i1, 0.35)
    # Under the story: each place has its own tune; the tune carries across scenes in the same place.
    groups = []
    for sc, tm in zip(script["scenes"], timing["scenes"]):
        th = BG_THEME.get(sc["bg"], 4)
        if groups and groups[-1][0] == th:
            groups[-1][2] = tm["end"]
        else:
            groups.append([th, tm["start"] - 0.4, tm["end"]])
    for th, s, e in groups:
        put(music, fade(loop(th, e - s + 0.6)), s, 0.2)
    end_start = timing["scenes"][-1]["end"]
    put(music, fade(loop(1, timing["duration"] - end_start), 0.4, 1.5), end_start, 0.6)

    for k, (sc, tm) in enumerate(zip(script["scenes"], timing["scenes"])):
        if k > 0:
            put(sfx, SFX["swish" if k % 2 else "whoosh"], max(0, tm["start"] - 0.3), 0.3)
        span = tm["end"] - tm["start"]
        for c in sc["cast"]:
            if c["who"] == "tiki":
                put(sfx, SFX["tweet"], tm["start"] + 0.3, 0.18)
            if c.get("toX") is not None or c.get("action") == "walk":
                j = 0
                while j * 0.32 < min(span * 0.6, 4):
                    put(sfx, SFX["steps"], tm["start"] + j * 0.32, 0.15 if j % 2 else 0.11); j += 1
        for p in sc.get("props", []):
            if p in ("sparkles", "hearts", "fireworks", "rainbow", "balloon", "flowerGrow"):
                put(sfx, SFX["sparkle"], tm["start"] + 0.4, 0.2)
        for ln in tm["lines"]:
            if ln.get("sfx") in SFX:
                put(sfx, SFX[ln["sfx"]], ln["s"] - 0.05, 0.35)
            if ln.get("action") == "jump" and ln.get("sfx") != "boing":
                put(sfx, SFX["boing"], ln["s"], 0.2)
            if ln.get("mood") == "sad" and ln["who"] != "narrator":
                pass
    put(sfx, SFX["tada"], end_start + 0.3, 0.35)

    tmp = ROOT / f"out/{eid}_parts"; tmp.mkdir(parents=True, exist_ok=True)
    write_wav(tmp / "v.wav", voice); write_wav(tmp / "m.wav", music[:N]); write_wav(tmp / "s.wav", sfx[:N])
    out = ROOT / f"public/{eid}/mix.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp / "v.wav"), "-i", str(tmp / "m.wav"), "-i", str(tmp / "s.wav"),
                    "-filter_complex",
                    "[0:a]asplit=2[v][sc];[1:a][sc]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=400[md];"
                    f"[v][md][2:a]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample={SR}",
                    "-ac", "1", "-ar", str(SR), str(out)], check=True)
    for f in ("v", "m", "s"):
        (tmp / f"{f}.wav").unlink()
    print("mixed", out)


if __name__ == "__main__":
    main(sys.argv[1])
