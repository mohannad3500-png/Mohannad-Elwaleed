"""Voice an episode script and record when every word is spoken.

Usage: python3 scripts/narrate.py episodes/ep01.json
Writes public/<id>/voice.wav and src/episodes/<id>.timing.json.
Needs the Kokoro model files in models/ (see README).
"""
import json, re, sys
from pathlib import Path
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

VOICE, SPEED, SR = "am_michael", 1.0, 24000
ROOT = Path(__file__).resolve().parent.parent
k = Kokoro(str(ROOT / "models/kokoro-v1.0.onnx"), str(ROOT / "models/voices-v1.0.bin"))


def phon_len(w):
    p = k.tokenizer.phonemize(w, lang="en-us")
    return max(1, len(re.sub(r"[ˈˌ\s]", "", p)))


def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    return a if len(idx) == 0 else a[max(0, idx[0] - 480): idx[-1] + 1200]


def find_gaps(a, min_gap=0.09):
    win = int(0.01 * SR)
    e = np.array([np.sqrt(np.mean(a[i * win:(i + 1) * win] ** 2)) for i in range(len(a) // win)])
    quiet, gaps, i = e < 0.012, [], 0
    while i < len(e):
        if quiet[i]:
            j = i
            while j < len(e) and quiet[j]:
                j += 1
            if (j - i) * 0.01 >= min_gap and i > 0 and j < len(e):
                gaps.append((i * 0.01, j * 0.01))
            i = j
        else:
            i += 1
    return gaps


def time_sentence(words, a):
    """Word start/end times inside one sentence, anchored to pauses at commas."""
    dur = len(a) / SR
    lens = [phon_len(w) for w in words]
    ends = [i for i, w in enumerate(words[:-1]) if re.search(r"[,;:]$", w)]
    segs, s = [], 0
    for e in ends + [len(words) - 1]:
        segs.append(list(range(s, e + 1))); s = e + 1
    anchors, gaps = [], find_gaps(a)
    if ends and gaps:
        tot, cum, used = sum(lens), 0, set()
        for seg in segs[:-1]:
            cum += sum(lens[i] for i in seg)
            exp = cum / tot * dur
            cands = [(abs((g[0] + g[1]) / 2 - exp), gi) for gi, g in enumerate(gaps) if gi not in used]
            if not cands or min(cands)[0] > 0.18 * dur + 0.15:
                anchors = []; break
            gi = min(cands)[1]; used.add(gi); anchors.append(gaps[gi])
        if anchors != sorted(anchors):
            anchors = []
    if anchors:
        b = [0.0] + [x for g in anchors for x in g] + [dur]
        spans = [(b[2 * i], b[2 * i + 1]) for i in range(len(segs))]
    else:
        tot, c, spans = sum(lens), 0.0, []
        for seg in segs:
            l = sum(lens[i] for i in seg) / tot * dur
            spans.append((c, c + l)); c += l
    out = []
    for seg, (s0, s1) in zip(segs, spans):
        tot, c = sum(lens[i] for i in seg), s0
        for i in seg:
            d = (s1 - s0) * lens[i] / tot
            out.append((words[i], c, c + d)); c += d
    return out


if __name__ == "__main__":
    ep = json.loads(Path(sys.argv[1]).read_text())
    lead_in, gap_sentence, gap_scene = 0.5, 0.35, 0.8
    t, audio, scenes = lead_in, [np.zeros(int(lead_in * SR), np.float32)], []
    for scene in ep["scenes"]:
        start, words_t = t, []
        for sent in re.findall(r"[^.?!]+[.?!]+|[^.?!]+$", scene["text"]):
            words = sent.split()
            a, _ = k.create(" ".join(words), voice=VOICE, speed=SPEED, lang="en-us")
            a = trim(a.astype(np.float32))
            for w, s, e in time_sentence(words, a):
                words_t.append({"w": w, "s": round(t + s, 3), "e": round(t + e, 3)})
            t += len(a) / SR
            audio.append(a)
            audio.append(np.zeros(int(gap_sentence * SR), np.float32)); t += gap_sentence
        audio.append(np.zeros(int(gap_scene * SR), np.float32)); t += gap_scene
        assert [x["w"] for x in words_t] == scene["text"].split()
        scenes.append({"start": round(start - (lead_in if not scenes else 0), 3), "end": round(t, 3), "words": words_t})

    out_audio = ROOT / "public" / ep["id"]
    out_audio.mkdir(parents=True, exist_ok=True)
    sf.write(out_audio / "voice.wav", np.concatenate(audio), SR)
    (ROOT / "src/episodes" / f"{ep['id']}.timing.json").write_text(json.dumps({"duration": round(t, 3), "scenes": scenes}))
    print(f"{ep['id']}: {t:.1f}s, {len(scenes)} scenes")
