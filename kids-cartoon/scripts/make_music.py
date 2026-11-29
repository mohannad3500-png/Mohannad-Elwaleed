"""Synthesises the channel's own royalty-free background music loops and sound effects (no samples, nothing licensed).
Writes public/audio/theme1.wav, theme2.wav, theme3.wav (seamless loops) and pop.wav, whoosh.wav, chime.wav."""
import numpy as np, wave
from pathlib import Path

SR = 48000
OUT = Path(__file__).resolve().parent.parent / "public/audio"
rng = np.random.default_rng(7)


def write(name, x):
    x = np.clip(x / (np.max(np.abs(x)) + 1e-9) * 0.89, -1, 1)
    st = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def pluck(f, dur, bright=0.5):
    """Karplus-Strong string, ukulele-like."""
    n = int(SR * dur); p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p) * 0.5
    out = np.empty(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.996 * (bright * buf[i % p] + (1 - bright) * buf[(i + 1) % p])
    return out * np.exp(-np.linspace(0, 3, n))


def bell(f, dur):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) + 0.15 * np.sin(2 * np.pi * f * 5.4 * t)
    return s * np.exp(-t * 4.5) * np.minimum(1, t * 400)


def bass(f, dur):
    t = np.arange(int(SR * dur)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)
    return s * np.exp(-t * 2.2) * np.minimum(1, t * 200)


def shaker(dur):
    n = int(SR * dur); x = rng.normal(0, 1, n)
    x = np.diff(np.concatenate([[0], x]))  # brighten
    return x * np.exp(-np.linspace(0, 9, n))


def add(buf, x, at):
    i = int(at * SR); j = min(len(buf), i + len(x))
    buf[i:j] += x[: j - i]


def theme(bpm, root, prog, melody, swing=0.0):
    beat = 60 / bpm; bars = len(prog); L = int(SR * beat * 4 * bars)
    mix = np.zeros(L + SR * 3)
    for b, chord in enumerate(prog):
        t0 = b * 4 * beat
        notes = [root + chord[0], root + chord[1], root + chord[2]]
        for k in range(8):  # strum on eighth notes
            tt = t0 + k * beat / 2 + (swing * beat / 2 if k % 2 else 0)
            vel = 0.55 if k % 2 == 0 else 0.35
            for j, m in enumerate(notes):
                add(mix, vel * 0.33 * pluck(hz(m + 12), beat * 1.2), tt + j * 0.012)
            add(mix, 0.05 * shaker(0.09), tt)
        add(mix, 0.55 * bass(hz(root + chord[0] - 12), beat * 2), t0)
        add(mix, 0.45 * bass(hz(root + chord[2] - 12), beat * 2), t0 + 2 * beat)
    for (bar, pos, m, ln) in melody:
        add(mix, 0.32 * bell(hz(root + 24 + m), beat * ln * 1.5), (bar * 4 + pos) * beat)
    loop = mix[:L].copy(); loop[: SR * 3] += mix[L:L + SR * 3]  # wrap tails so the loop is seamless
    return loop


I, V, vi, IV, ii = (0, 4, 7), (7, 11, 14), (9, 12, 16), (5, 9, 12), (2, 5, 9)
mel1 = [(0,0,4,1),(0,1,7,1),(0,2,9,1),(0,3,7,1),(1,0,7,1.5),(1,2,4,1),(1,3,2,1),(2,0,4,1),(2,1,9,1),(2,2,7,2),
        (3,0,5,1),(3,1,4,1),(3,2,2,2),(4,0,4,1),(4,1,7,1),(4,2,12,2),(5,0,11,1),(5,1,9,1),(5,2,7,2),(6,0,9,1),(6,1,7,1),(6,2,4,1),(6,3,2,1),(7,0,0,3)]
mel2 = [(0,0,0,0.5),(0,0.5,2,0.5),(0,1,4,1),(0,2,7,2),(1,0,9,1),(1,1,7,1),(1,2,4,2),(2,0,5,1),(2,1,4,1),(2,2,2,1),(2,3,0,1),(3,0,2,3),
        (4,0,0,0.5),(4,0.5,2,0.5),(4,1,4,1),(4,2,7,2),(5,0,12,1),(5,1,11,1),(5,2,9,2),(6,0,7,1),(6,1,5,1),(6,2,4,1),(6,3,2,1),(7,0,0,3)]
mel3 = [(0,0,7,1),(0,2,9,1),(0,3,7,1),(1,0,4,2),(1,2,2,2),(2,0,4,1),(2,1,5,1),(2,2,7,2),(3,0,9,3),
        (4,0,12,1),(4,2,9,1),(4,3,7,1),(5,0,9,2),(5,2,7,2),(6,0,5,1),(6,1,4,1),(6,2,2,1),(6,3,4,1),(7,0,0,3)]
write("theme1.wav", theme(104, 60, [I, V, vi, IV, I, V, IV, I], mel1))
write("theme2.wav", theme(96, 62, [I, vi, IV, V, I, vi, ii, V], mel2, swing=0.25))
write("theme3.wav", theme(112, 65, [I, IV, V, I, vi, IV, V, I], mel3))

t = np.arange(int(SR * 0.12)) / SR
write("pop.wav", np.sin(2 * np.pi * (500 + 2600 * t) * t) * np.exp(-t * 38) * np.minimum(1, t * 2000))
n = int(SR * 0.45); x = rng.normal(0, 1, n); env = np.sin(np.linspace(0, np.pi, n)) ** 2
y = np.convolve(x, np.ones(40) / 40, mode="same") * env
write("whoosh.wav", y)
c = sum(bell(hz(m), 0.9) * 0.6 for m in (84, 88, 91))
write("chime.wav", c)
print("music written")
