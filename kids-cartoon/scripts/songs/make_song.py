"""Build a Poko & Tiki sing-along song: sung vocals, band, word timings and the picture script.

Usage: python3 scripts/songs/make_song.py song01 [song02 ...]   (or "all")
Writes public/<id>/voice.wav, src/episodes/<id>.timing.json and episodes/<id>.json,
so the song renders with the same Episode component as the stories.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE))
import sing
from songs import SONGS

SR = 48000
LEAD, DOUBLE = "af_heart", "af_bella"
CHORDS = {"C": (0, [0, 4, 7]), "F": (5, [5, 9, 12]), "G": (7, [7, 11, 14]), "Am": (9, [9, 12, 16]),
          "Dm": (2, [2, 5, 9]), "Em": (4, [4, 7, 11]), "G7": (7, [7, 11, 14, 17])}
rng = np.random.default_rng(7)


def up(a):  # 24 kHz voice to 48 kHz
    x = np.arange(len(a) * 2) / 2
    return np.interp(x, np.arange(len(a)), a)


def env(n, a=0.005, d=3.0):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t * d)


def add(buf, at, sig):
    i = int(at * SR)
    if i < 0: sig, i = sig[-i:], 0
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i]


def keys(m, dur, gain):  # soft piano
    n = int(dur * SR); t = np.arange(n) / SR; f = sing.hz(m)
    s = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.6 for k in range(1, 6))
    return gain * s * env(n, 0.004, 4.5)


def bell(m, dur, gain):  # bright glockenspiel that doubles the tune
    n = int((dur + 0.6) * SR); t = np.arange(n) / SR; f = sing.hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 6)
    return gain * s * env(n, 0.002, 3.2)


def marimba(m, dur, gain):  # woody mallet for the playful songs
    n = int(dur * SR); t = np.arange(n) / SR; f = sing.hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t * 18)
    return 1.3 * gain * s * env(n, 0.002, 7.0)


def bass(m, dur, gain):
    n = int(dur * SR); t = np.arange(n) / SR; f = sing.hz(m)
    s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)
    return gain * s * env(n, 0.01, 2.5)


def kick(gain):
    n = int(0.25 * SR); t = np.arange(n) / SR
    return gain * np.sin(2 * np.pi * (50 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 14)


def clap(gain):
    n = int(0.18 * SR); t = np.arange(n) / SR
    x = np.diff(rng.standard_normal(n + 1))
    return gain * x * np.exp(-t * 22) * 0.35


def shaker(gain):
    n = int(0.06 * SR); t = np.arange(n) / SR
    x = np.diff(np.diff(rng.standard_normal(n + 2)))
    return gain * x * np.exp(-t * 60) * 0.15


def reverb(x, wet=0.16, length=1.3, decay=0.35):
    n = int(length * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t / decay); ir[: int(0.012 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2))
    L = 1 << int(np.ceil(np.log2(len(x) + n)))
    y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)[: len(x)]
    return x + wet * y


def build(song):
    sid, bpm = song["id"], song["bpm"]; b = 60 / bpm
    lines = []
    for key in song["order"]:
        toks, ch = song["lines"][key]
        parsed = sing.parse_line(toks); chords = ch.split()
        beats = sum(sum(x[2]) for x in parsed)
        assert beats == 8 and len(chords) == 2, f"{sid}/{key}: {beats} beats, {len(chords)} chords"
        lines.append((parsed, chords))
    intro, outro = 8, 8
    total_beats = intro + 8 * len(lines) + outro
    dur = total_beats * b + 1.5
    voc = np.zeros(int(dur * SR)); dbl = np.zeros_like(voc); band = np.zeros_like(voc); bel = np.zeros_like(voc)
    chord_seq = [lines[0][1][0], "G"] + [c for _, cs in lines for c in cs] + ["C", "C"]
    # Band: piano on every beat, bass on 1 and 3, kick 1/3, clap 2/4, shaker on eighths.
    for bar, c in enumerate(chord_seq):
        root, tri = CHORDS[c]
        for beat in range(4):
            t0 = (bar * 4 + beat) * b
            last = bar == len(chord_seq) - 1
            if last and beat > 0: continue
            hold = 4 * b if last else b * 0.95
            soft, inst = song.get("soft"), marimba if song.get("keys") == "marimba" else keys
            if soft and beat in (1, 3) and not last:  # lullaby: gentle broken chord, no drums
                add(band, t0, keys(60 + tri[beat // 2 + 1], b * 1.9, 0.04)); continue
            for nt in tri: add(band, t0, inst(48 + nt, (2 * b if soft and not last else hold), 0.05 if beat else 0.065))
            if beat in (0, 2): add(band, t0, bass(36 + root, 2 * b if not last else 4 * b, 0.16 if soft else 0.22))
            if beat in (0, 2) and not soft: add(band, t0, kick(0.42))
            if beat in (1, 3) and not last and not soft: add(band, t0, clap(0.22))
            if not last and not soft:
                add(band, t0, shaker(0.5)); add(band, t0 + b / 2, shaker(0.35))
    words, line_spans = [], []
    t = intro * b
    for parsed, _ in lines:
        l0 = t
        for w, notes, beats in parsed:
            span = sum(beats) * b
            if notes:
                text = w.replace("~", "").strip(",.!?")
                lens = [x * b * (0.93 if x >= 1 else 0.88) for x in beats]
                lead = up(sing.sing_word(text, notes, lens, LEAD))
                pre = min(0.07, 0.25 * len(lead) / SR)  # let the first consonant start just before the beat
                add(voc, t - pre * 0.6, lead)
                add(dbl, t - pre * 0.6 + 0.014, up(sing.sing_word(text, notes, lens, DOUBLE)))
                tt = t
                for m, x in zip(notes, beats):
                    add(bel, tt, bell(m + 12, x * b, 0.06)); tt += x * b
                words.append({"w": w.replace("~", ""), "s": round(t, 3), "e": round(t + span * 0.9, 3)})
            t += span
        line_spans.append((l0, t))
    # Intro: the bell plays the first line's tune as a cue.
    tt = 0
    for w, notes, beats in lines[0][0]:
        for m, x in zip(notes, beats):
            add(bel, tt, bell(m + 12, x * b, 0.07)); tt += x * b
        if not notes: tt += sum(beats) * b
    v = voc / (np.max(np.abs(voc)) + 1e-9); d = dbl / (np.max(np.abs(dbl)) + 1e-9)
    mix = reverb(0.62 * v + 0.26 * d) + 0.75 * band + bel
    mix /= np.max(np.abs(mix)) + 1e-9
    out_dir = ROOT / "public" / sid; out_dir.mkdir(parents=True, exist_ok=True)
    raw = out_dir / "raw.wav"; sf.write(raw, (mix * 0.8).astype(np.float32), SR)
    subprocess.check_call(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                           "-ar", "48000", str(out_dir / "voice.wav")])
    raw.unlink()
    # Picture script and timing: each scene holds a run of lines.
    scenes, tscenes, li = [], [], 0
    song_end = total_beats * b + 0.8
    for k, sc in enumerate(song["scenes"]):
        span = line_spans[li: li + sc["lines"]]
        start = 0.0 if k == 0 else span[0][0]
        end = song_end if k == len(song["scenes"]) - 1 else line_spans[li + sc["lines"]][0]
        ws = [w for w in words if start <= w["s"] < end]
        props = []
        for p in sc.get("props", []):
            props.append({"kind": "icons", "items": [{"icon": it["icon"], "word": it["word"].replace("~", "")} for it in p["items"]]})
        cast = [dict(c, bpm=bpm) for c in sc["cast"]]
        scenes.append({"bg": sc["bg"], "cast": cast, "props": props, "text": " ".join(w["w"] for w in ws)})
        tscenes.append({"start": round(start, 3), "end": round(end, 3), "words": ws})
        li += sc["lines"]
    assert li == len(lines), f"{sid}: scenes cover {li} of {len(lines)} lines"
    json.dump({"id": sid, "title": song["title"], "scenes": scenes}, open(ROOT / "episodes" / f"{sid}.json", "w"), indent=1)
    json.dump({"duration": round(song_end, 3), "scenes": tscenes}, open(ROOT / "src/episodes" / f"{sid}.timing.json", "w"))
    print(sid, f"{song_end:.1f}s", len(words), "words")


if __name__ == "__main__":
    ids = sys.argv[1:]
    for s in SONGS:
        if "all" in ids or s["id"] in ids:
            build(s)
