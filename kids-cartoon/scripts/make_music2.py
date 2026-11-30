"""Second set of the channel's own synthesised music (no samples, nothing licensed) and richer sound effects.
Writes public/audio/theme4.wav ... theme10.wav (seamless 8-bar loops, each with its own instruments and feel)
and boing.wav, steps.wav, tweet.wav, sparkle.wav, sad.wav, tada.wav, swish.wav.
  theme4  Marimba Morning   - marimba arpeggios, light kick and clap
  theme5  Kalimba Lullaby   - slow kalimba over a soft pad (bedtime / night stories)
  theme6  Island Steel      - steel drum tune with a bouncy bass (beach stories)
  theme7  Toy Parade        - toy piano march with claps (school stories)
  theme8  Tiptoe Pizzicato  - plucked strings, careful and curious (safety stories)
  theme9  Whistle Walk      - whistled tune over ukulele (park and outdoor stories)
  theme10 Bubble Bounce     - marimba with bubbly blips (bath and kitchen stories)
"""
import numpy as np, wave
from pathlib import Path

SR = 48000
OUT = Path(__file__).resolve().parent.parent / "public/audio"


def write(name, x):
    x = np.clip(x / (np.max(np.abs(x)) + 1e-9) * 0.89, -1, 1)
    st = np.stack([x, x], 1)
    with wave.open(str(OUT / name), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
T = lambda d: np.arange(int(SR * d)) / SR
att = lambda t, a=0.004: np.minimum(1, t / a)


def lowpass(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")


# ---------- instruments ----------
def marimba(f, d):
    t = T(d); return (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*4*f*t)*np.exp(-t*30)) * np.exp(-t*7) * att(t)

def kalimba(f, d):
    t = T(d); return (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*25) + 0.1*np.sin(2*np.pi*2.01*f*t)) * np.exp(-t*3.2) * att(t)

def toypiano(f, d):
    t = T(d); return (np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*2*f*t) + 0.35*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*12)) * np.exp(-t*5) * att(t)

def steel(f, d):
    t = T(d); bend = 1 + 0.012*np.exp(-t*40)
    return (np.sin(2*np.pi*f*bend*t) + 0.5*np.sin(2*np.pi*2*f*t) + 0.25*np.sin(2*np.pi*3*f*t)*np.exp(-t*8)) * np.exp(-t*4) * att(t, 0.006)

def pizz(f, d):
    t = T(d); s = sum(np.sin(2*np.pi*f*k*t)/k*np.exp(-t*(6+3*k)) for k in range(1, 6)); return s * att(t, 0.003)

def whistle(f, d):
    t = T(d); vib = 1 + 0.006*np.sin(2*np.pi*5.5*t)*np.minimum(1, t*4)
    ph = 2*np.pi*np.cumsum(f*vib)/SR
    breath = lowpass(np.random.default_rng(3).normal(0, 1, len(t)), 6) * 0.04
    env = np.minimum(1, t/0.05) * np.minimum(1, np.maximum(0, (d - t))/0.08)
    return (np.sin(ph) + breath) * env

def uke(f, d, rng):
    n = int(SR*d); p = max(2, int(SR/f)); buf = rng.uniform(-1, 1, p)*0.5; out = np.empty(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = 0.996*(0.5*buf[i % p] + 0.5*buf[(i+1) % p])
    return out * np.exp(-np.linspace(0, 3, n))

def pad(f, d):
    t = T(d); s = sum(np.sin(2*np.pi*f*r*t + r) for r in (0.996, 1.0, 1.004, 2.0)) / 4
    return s * np.minimum(1, t/0.6) * np.minimum(1, np.maximum(0, d - t)/0.6)

def bass(f, d):
    t = T(d); return (np.sin(2*np.pi*f*t) + 0.2*np.sin(4*np.pi*f*t)) * np.exp(-t*2.5) * att(t, 0.01)

def kick(d=0.25):
    t = T(d); return np.sin(2*np.pi*np.cumsum(50 + 90*np.exp(-t*30))/SR) * np.exp(-t*14)

def clap(rng, d=0.18):
    t = T(d); x = rng.normal(0, 1, len(t)); x = x - lowpass(x, 8)
    env = sum(np.exp(-np.maximum(0, t - o)*60)*(t >= o) for o in (0, 0.01, 0.02)) / 3
    return x * env * 0.8

def shaker(rng, d=0.08):
    x = np.diff(np.concatenate([[0], rng.normal(0, 1, int(SR*d))])); return x * np.exp(-np.linspace(0, 9, len(x)))

def blip(f, d=0.12):
    t = T(d); return np.sin(2*np.pi*np.cumsum(f*(1 + 1.5*t/d))/SR) * np.exp(-t*25) * att(t)


def add(buf, x, at):
    i = int(at*SR); j = min(len(buf), i + len(x)); buf[i:j] += x[:j-i]


# ---------- composition helpers ----------
I, ii, iii, IV, V, vi = (0, 4, 7), (2, 5, 9), (4, 7, 11), (5, 9, 12), (7, 11, 14), (9, 12, 16)
SCALE = [0, 2, 4, 5, 7, 9, 11, 12, 14, 16]


def make_melody(prog, seed, rhythm):
    """A singable 8-bar tune: bars 1-2 a motif, 3-4 an answer, 5-6 the motif again, 7-8 home to the root."""
    rng = np.random.default_rng(seed)
    def phrase(bars, end_root=False):
        notes = []
        for b in bars:
            chord = prog[b]; pos = 0.0
            for k, ln in enumerate(rhythm):
                tones = [c % 12 for c in chord]
                if k == 0:
                    m = chord[rng.integers(0, 3)] % 12 + (12 if rng.random() < 0.3 else 0)
                else:
                    m = int(rng.choice(SCALE)) if rng.random() < 0.35 else tones[rng.integers(0, 3)] + (12 if rng.random() < 0.25 else 0)
                notes.append((b, pos, m, ln)); pos += ln
        if end_root:
            notes = [n for n in notes if n[0] != bars[-1]] + [(bars[-1], 0, 0, 3)]
        return notes
    a = phrase([0, 1]); b = phrase([2, 3]); a2 = [(bb + 4, p, m, l) for (bb, p, m, l) in a]; c = phrase([6, 7], end_root=True)
    return a + b + a2 + c


def theme(bpm, root, prog, lead, lead_oct, seed, rhythm, comp, drums, lead_gain=0.32):
    rng = np.random.default_rng(seed)
    beat = 60/bpm; bars = len(prog); L = int(SR*beat*4*bars); mix = np.zeros(L + SR*4)
    for b, chord in enumerate(prog):
        t0 = b*4*beat; notes = [root + c for c in chord]
        comp(mix, t0, beat, notes, rng)
        add(mix, 0.5*bass(hz(root + chord[0] - 12), beat*1.8), t0)
        add(mix, 0.4*bass(hz(root + chord[2] - 24 + 12), beat*1.8), t0 + 2*beat)
        drums(mix, t0, beat, rng)
    for (bar, pos, m, ln) in make_melody(prog, seed, rhythm):
        add(mix, lead_gain*lead(hz(root + lead_oct + m), beat*ln*1.4), (bar*4 + pos)*beat)
    loop = mix[:L].copy(); loop[:SR*4] += mix[L:L + SR*4]
    k = int(SR*0.004); loop[:k] *= np.linspace(0, 1, k); loop[-k:] *= np.linspace(1, 0, k)
    return loop


def arp(inst, gain=0.18, oct=12):
    def f(mix, t0, beat, notes, rng):
        pat = [0, 1, 2, 1, 0, 1, 2, 1]
        for k in range(8): add(mix, gain*inst(hz(notes[pat[k]] + oct), beat*0.9), t0 + k*beat/2)
    return f

def blocks(inst, gain=0.12, oct=12, hits=(0, 1.5, 2, 3)):
    def f(mix, t0, beat, notes, rng):
        for h in hits:
            for j, n in enumerate(notes): add(mix, gain*inst(hz(n + oct), beat*0.8), t0 + h*beat + j*0.008)
    return f

def pads(mix, t0, beat, notes, rng):
    for n in notes: add(mix, 0.12*pad(hz(n), beat*4.2), t0)
    for k in range(4): add(mix, 0.12*kalimba(hz(notes[k % 3] + 12), beat*2), t0 + k*beat)

def strum(mix, t0, beat, notes, rng):
    for k in range(4):
        for j, n in enumerate(notes): add(mix, (0.16 if k % 2 == 0 else 0.1)*uke(hz(n + 12), beat*1.1, rng), t0 + k*beat + j*0.012)

def pizz_comp(mix, t0, beat, notes, rng):
    for k in range(8):
        if k in (0, 3, 4, 6): add(mix, 0.25*pizz(hz(notes[k % 3]), beat*0.6), t0 + k*beat/2)

def bubbles_comp(mix, t0, beat, notes, rng):
    arp(marimba, 0.16)(mix, t0, beat, notes, rng)
    for k in range(4): add(mix, 0.07*blip(hz(notes[rng.integers(0, 3)] + 24 + rng.integers(0, 3)*2)), t0 + (k + rng.random()*0.5)*beat)

def kit(kickp=(0, 2), clapp=(1, 3), shake=True, g=1.0):
    def f(mix, t0, beat, rng):
        for p in kickp: add(mix, 0.35*g*kick(), t0 + p*beat)
        for p in clapp: add(mix, 0.12*g*clap(rng), t0 + p*beat)
        if shake:
            for k in range(8): add(mix, (0.05 if k % 2 else 0.03)*g*shaker(rng), t0 + k*beat/2)
    return f

none = lambda mix, t0, beat, rng: None
soft = kit(kickp=(0,), clapp=(), shake=True, g=0.6)

write("theme4.wav", theme(108, 60, [I, vi, IV, V, I, vi, IV, I], marimba, 24, 41, [1, 1, 1, 1], arp(marimba), kit()))
write("theme5.wav", theme(72, 65, [I, IV, I, V, vi, IV, V, I], kalimba, 24, 52, [2, 1, 1], pads, none, 0.28))
write("theme6.wav", theme(100, 67, [I, IV, V, I, I, IV, V, I], steel, 12, 63, [1.5, 1.5, 1], blocks(steel, 0.08, 0, (0.5, 1.5, 2.5, 3.5)), kit(kickp=(0, 1.5, 2), clapp=(3,))))
write("theme7.wav", theme(120, 62, [I, V, I, V, IV, I, V, I], toypiano, 24, 74, [1, 1, 2], blocks(toypiano, 0.07, 12, (0, 1, 2, 3)), kit(kickp=(0, 2), clapp=(1, 3), shake=False)))
write("theme8.wav", theme(92, 58, [vi, IV, I, V, vi, IV, ii, V], pizz, 24, 85, [0.5, 0.5, 1, 2], pizz_comp, soft, 0.36))
write("theme9.wav", theme(100, 69, [I, IV, I, V, I, IV, V, I], whistle, 12, 96, [1, 1, 1, 1], strum, kit(kickp=(0, 2), clapp=(), shake=True, g=0.7), 0.2))
write("theme10.wav", theme(96, 63, [I, ii, V, I, IV, ii, V, I], marimba, 24, 107, [0.5, 0.5, 1, 1, 1], bubbles_comp, kit(kickp=(0, 2.5), clapp=(1, 3), shake=False, g=0.8)))

# ---------- sound effects ----------
t = T(0.45)
write("boing.wav", np.sin(2*np.pi*np.cumsum(180 + 260*t/0.45 + 40*np.sin(2*np.pi*14*t))/SR) * np.exp(-t*6) * att(t))
rng = np.random.default_rng(11)
st = np.zeros(int(SR*0.12)); x = rng.normal(0, 1, len(st)); x = lowpass(x, 30); st = x*np.exp(-T(0.12)*45)
write("steps.wav", st)
ch = np.zeros(int(SR*0.4))
for o, (a, b) in zip((0, 0.14), ((2600, 3800), (2900, 4300))):
    tt = T(0.1); add(ch, np.sin(2*np.pi*np.cumsum(a + (b - a)*np.sin(np.pi*tt/0.1))/SR)*np.sin(np.pi*tt/0.1), o)
write("tweet.wav", ch)
sp = np.zeros(int(SR*1.2))
for k, m in enumerate((84, 88, 91, 96, 100, 103)): add(sp, 0.6*toypiano(hz(m), 0.6), k*0.06)
write("sparkle.wav", sp)
sd = np.zeros(int(SR*1.3))
for k, m in enumerate((72, 71, 69, 67)): add(sd, kalimba(hz(m), 0.8), k*0.22)
write("sad.wav", sd)
td = np.zeros(int(SR*1.4))
for k, m in enumerate((72, 76, 79)): add(td, 0.7*marimba(hz(m), 0.3), k*0.09)
for m in (72, 76, 79, 84): add(td, 0.45*toypiano(hz(m), 1.0), 0.3)
write("tada.wav", td)
n = int(SR*0.35); x = lowpass(rng.normal(0, 1, n), 12); env = np.sin(np.linspace(0, np.pi, n))**3
write("swish.wav", (x - lowpass(x, 60))*env)
print("music 2 written")
