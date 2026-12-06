"""Voice a long series episode: every character speaks in their own voice.

Usage: python3 scripts/voice_series.py series/s01e01.json
Writes public/<id>/voice.wav and src/series/<id>.timing.json.

Script format: {id, title, lesson, scenes: [{bg, cast, props?, lines: [{who, text, mood?, sfx?}]}]}
`who` is a character name or "narrator". The first INTRO seconds are left silent for the theme song.
"""
import json, re, sys
from pathlib import Path
import numpy as np, soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parent))
import narrate as N  # Kokoro model + word timing helpers

ROOT = N.ROOT
SR = N.SR
INTRO = 5.5           # theme jingle length (seconds), after the cold open
GAP_LINE, GAP_SCENE = 0.32, 0.9

# voice, Kokoro speed, pitch factor (>1 = higher and quicker, like a cartoon)
VOICES = {
    "narrator": ("am_michael", 1.0, 1.0),
    "poko": ("am_puck", 0.98, 1.18),
    "tiki": ("af_sky", 0.95, 1.3),
    "lulu": ("af_bella", 0.95, 1.16),
    "bobo": ("am_echo", 0.95, 1.14),
    "kai": ("am_liam", 0.95, 1.16),
    "mama": ("af_heart", 1.0, 1.02),
    "grandma": ("bf_isabella", 0.95, 1.0),
    "grandpa": ("bm_george", 0.95, 0.96),
    "teacher": ("af_sarah", 1.0, 1.02),
    "doc": ("am_adam", 1.0, 1.0),
    "rosa": ("af_nicole", 1.0, 1.04),
    "baby": ("af_nova", 0.9, 1.35),
    "mimi": ("af_jessica", 0.9, 1.4),
    "stranger": ("am_onyx", 1.0, 0.95),
    "nina": ("af_kore", 0.95, 1.17),
}


def pitch(a, f):
    if f == 1.0:
        return a
    idx = np.arange(0, len(a) - 1, f)
    return np.interp(idx, np.arange(len(a)), a).astype(np.float32)


def say(who, text):
    voice, speed, f = VOICES[who]
    a, _ = N.k.create(text, voice=voice, speed=speed, lang="en-us")
    return pitch(N.trim(a.astype(np.float32)), f)


def main(path):
    ep = json.loads(Path(path).read_text())
    t, audio = 0.3, [np.zeros(int(0.3 * SR), np.float32)]
    cold = None

    def voice_line(who, text):
        nonlocal t
        words_t, ls = [], t
        for sent in re.findall(r"[^.?!]+[.?!]+|[^.?!]+$", text):
            words = sent.split()
            if not words:
                continue
            a = say(who, " ".join(words))
            for w, s, e in N.time_sentence(words, a):
                words_t.append({"w": w, "s": round(t + s, 3), "e": round(t + e, 3)})
            t += len(a) / SR
            audio.append(a)
            audio.append(np.zeros(int(0.18 * SR), np.float32)); t += 0.18
        assert [x["w"] for x in words_t] == text.split(), text
        return {"who": who, "s": round(ls, 3), "e": round(t, 3), "words": words_t}

    def gap(d):
        nonlocal t
        audio.append(np.zeros(int(d * SR), np.float32)); t += d

    # Cold open: the most exciting moment of the story plays first, so viewers are hooked straight away.
    if "cold" in ep:
        c = ep["cold"]
        lines = []
        for line in ep["scenes"][c["scene"]]["lines"][c["from"]: c["to"] + 1]:
            rec = voice_line(line["who"], line["text"])
            for k in ("mood", "sfx", "action"):
                if k in line: rec[k] = line[k]
            lines.append(rec); gap(GAP_LINE)
        teaser = None
        if c.get("teaser"):
            gap(0.2); teaser = voice_line("narrator", c["teaser"])
        gap(0.4)
        cold = {"scene": c["scene"], "start": 0.0, "end": round(t, 3), "lines": lines, "teaser": teaser}
    intro = [round(t, 3), round(t + INTRO, 3)]
    gap(INTRO)
    # Title read by the narrator right after the theme.
    title_line = f"{ep['title']}!"
    a = say("narrator", title_line)
    title = {"s": round(t, 3), "e": round(t + len(a) / SR, 3)}
    audio.append(a); t += len(a) / SR
    audio.append(np.zeros(int(1.0 * SR), np.float32)); t += 1.0
    scenes = []
    for scene in ep["scenes"]:
        start, lines = t, []
        for line in scene["lines"]:
            who = line["who"]
            words_t, ls = [], t
            for sent in re.findall(r"[^.?!]+[.?!]+|[^.?!]+$", line["text"]):
                words = sent.split()
                if not words:
                    continue
                a = say(who, " ".join(words))
                for w, s, e in N.time_sentence(words, a):
                    words_t.append({"w": w, "s": round(t + s, 3), "e": round(t + e, 3)})
                t += len(a) / SR
                audio.append(a)
                audio.append(np.zeros(int(0.18 * SR), np.float32)); t += 0.18
            assert [x["w"] for x in words_t] == line["text"].split(), line["text"]
            rec = {"who": who, "s": round(ls, 3), "e": round(t, 3), "words": words_t}
            if "mood" in line: rec["mood"] = line["mood"]
            if "sfx" in line: rec["sfx"] = line["sfx"]
            if "action" in line: rec["action"] = line["action"]
            lines.append(rec)
            audio.append(np.zeros(int(GAP_LINE * SR), np.float32)); t += GAP_LINE
        audio.append(np.zeros(int(GAP_SCENE * SR), np.float32)); t += GAP_SCENE
        scenes.append({"start": round(start, 3), "end": round(t, 3), "lines": lines})
    t += 6.0  # end card
    audio.append(np.zeros(int(6.0 * SR), np.float32))
    out = ROOT / "public" / ep["id"]
    out.mkdir(parents=True, exist_ok=True)
    sf.write(out / "voice.wav", np.concatenate(audio), SR)
    tdir = ROOT / "src/series"; tdir.mkdir(exist_ok=True)
    (tdir / f"{ep['id']}.timing.json").write_text(json.dumps({"duration": round(t, 3), "intro": intro, "cold": cold, "title": title, "scenes": scenes}))
    nl = sum(len(s["lines"]) for s in ep["scenes"])
    print(f"{ep['id']}: {t:.1f}s ({t/60:.1f} min), {len(scenes)} scenes, {nl} lines")


if __name__ == "__main__":
    main(sys.argv[1])
