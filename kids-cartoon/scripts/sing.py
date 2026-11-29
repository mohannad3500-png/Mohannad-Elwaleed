"""Tiny singing engine for Poko & Tiki sing-along songs.

Each word is voiced with Kokoro, then Praat (parselmouth) moves it onto its melody notes and
stretches it to its beats. A simple synth band plays along and doubles the tune on a bell, so
little ones can hear the melody clearly.

Song notation (one string per sung line):  "word:NOTE:beats  two-syl:NOTE,NOTE:beats,beats  ..."
  e.g. "Brush:E4:1 your:D4:1 teeth:C4:2"   "Po-ko:G4,E4:1,1"   rest: "_:-:2"
"""
import re
from functools import lru_cache
from pathlib import Path
import numpy as np, soundfile as sf, parselmouth
from parselmouth.praat import call
from kokoro_onnx import Kokoro

ROOT = Path(__file__).resolve().parent.parent
SR = 24000
_k = None
def kok():
    global _k
    if _k is None:
        _k = Kokoro(str(ROOT / "models/kokoro-v1.0.onnx"), str(ROOT / "models/voices-v1.0.bin"))
    return _k

NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
def midi(n):
    m = re.fullmatch(r"([A-G])([#b]?)(\d)", n)
    return 12 * (int(m.group(3)) + 1) + NOTE[m.group(1)] + {"#": 1, "b": -1, "": 0}[m.group(2)]
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def trim(a, thr=0.012):
    idx = np.where(np.abs(a) > thr)[0]
    return a if len(idx) == 0 else a[max(0, idx[0] - 120): idx[-1] + 240]

@lru_cache(maxsize=None)
def say(word, voice, speed):
    a, sr = kok().create(word, voice=voice, speed=speed, lang="en-us")
    assert sr == SR
    return trim(np.asarray(a, dtype=np.float64))

def voiced_span(snd):
    """Start and end of the voiced (vowel) part of a word, from Praat's pitch track."""
    p = snd.to_pitch(time_step=0.01, pitch_floor=75, pitch_ceiling=500)
    f = p.selected_array["frequency"]; ts = p.xs()
    v = np.where(f > 0)[0]
    if len(v) == 0: return 0.0, snd.duration
    return ts[v[0]], ts[v[-1]]

def sing_word(text, notes, lens, voice, transpose=0):
    """Return audio of one word sung on notes (midi list) lasting lens (seconds list)."""
    a = say(text, voice, 0.9)
    snd = parselmouth.Sound(a, SR)
    d = snd.duration; target = sum(lens)
    v0, v1 = voiced_span(snd)
    v0 = min(max(v0, 0.0), d * 0.6); v1 = max(min(v1, d), v0 + 0.03)
    man = call(snd, "To Manipulation", 0.01, 75, 500)
    # Duration: keep consonants natural, stretch the voiced middle to fill the note.
    cons = d - (v1 - v0)
    fac = max(0.35, (target - min(cons, target * 0.5)) / max(v1 - v0, 0.03))
    if target < d * 0.9: fac = target / d  # word too long for its note: squeeze evenly
    dt = call("Create DurationTier", "dt", 0, d)
    if fac == target / d:
        call(dt, "Add point", 0, fac); call(dt, "Add point", d, fac)
    else:
        for t, f in [(0, 1), (max(v0 - 0.001, 0), 1), (v0 + 0.002, fac), (v1 - 0.002, fac), (min(v1 + 0.001, d), 1), (d, 1)]:
            call(dt, "Add point", t, f)
    call([man, dt], "Replace duration tier")
    # Pitch: one flat note per syllable spread over the voiced part, gentle vibrato on long notes.
    pt = call("Create PitchTier", "pt", 0, d)
    span = v1 - v0; tot = sum(lens); t = v0
    for i, (m, l) in enumerate(zip(notes, lens)):
        seg = span * l / tot; f0 = hz(m + transpose)
        n = max(2, int(seg / 0.02))
        for j in range(n + 1):
            tt = t + seg * j / n
            real = (tt - v0) * fac  # time inside the stretched note
            vib = 0.22 * np.sin(2 * np.pi * 5.3 * real) * min(1, max(0, (real - 0.25) / 0.2)) if l > 0.45 else 0
            glide = 0 if i == 0 or j > 1 else -0.4  # small scoop into each new note
            call(pt, "Add point", tt, f0 * 2 ** ((vib + glide) / 12))
        t += seg
    call(pt, "Add point", 0, hz(notes[0] + transpose)); call(pt, "Add point", d, hz(notes[-1] + transpose))
    call([man, pt], "Replace pitch tier")
    out = call(man, "Get resynthesis (overlap-add)").values[0]
    fade = min(len(out), int(0.03 * SR))
    out[-fade:] *= np.linspace(1, 0, fade)
    return out

def parse_line(line):
    out = []
    for tok in line.split():
        w, n, b = tok.split(":")
        beats = [float(x) for x in b.split(",")]
        notes = [] if n == "-" else [midi(x) for x in n.split(",")]
        if notes and len(notes) != len(beats):
            raise ValueError(f"notes/beats mismatch in {tok}")
        out.append((w, notes, beats))
    return out
