"""Writes launch/new_drafts.json: YouTube title, description and tags for episodes 201-300 and compilations 21-30.
The daily upload task reads it to create each draft on its upload day. Compilations are included once all
ten of their episode videos exist (their chapter times come from the real video lengths)."""
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
v = json.loads((ROOT / "launch/videos.json").read_text())
STD = ("Poko the little blue bear and Tiki the bird learn an important lesson in this short cartoon story for children "
       "aged 4 to 7. Watch together, and ask your child: what would you do?\n\nMore stories: subscribe to Poko & Tiki for a new story every day!")
STOP = {"for", "kids", "the", "to", "a", "and", "with", "of", "in", "on", "your", "is"}


def tag(e):
    w = [x for x in re.sub(r"[^a-z ]", "", e["tags"].split(",")[0].lower()).split() if x not in STOP]
    return "#" + "".join(w[:2])


def dur(f):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return float(out.stdout)


out = {}
eps = {e["id"]: e for e in v["episodes"]}
for n in range(201, 301):
    e = eps[f"ep{n}"]
    out[e["id"]] = {"title": e["title"], "text": f"{e['lesson']}\n\n{STD}\n\n#kidsstories #cartoonforkids {tag(e)} #pokoandtiki #shorts",
                    "tags": [t.strip() for t in e["tags"].split(",")] + ["kids stories", "cartoon for kids", "Poko and Tiki"]}
for c in range(21, 31):
    files = [ROOT / "videos" / f"ep{n}.mp4" for n in range(10 * c - 9, 10 * c + 1)]
    if not all(f.exists() for f in files):
        continue
    t, ch = 0.0, []
    for n, f in zip(range(10 * c - 9, 10 * c + 1), files):
        ch.append(f"{int(t)//60}:{int(t)%60:02d} {eps[f'ep{n}']['title'].split(' | ')[0]}")
        t += dur(f)
    meta = v[f"compilation{c}"]
    out[f"compilation_{c}"] = {"title": meta["title"], "text": meta["intro"] + "\n\nStories in this video:\n" + "\n".join(ch) +
                               "\n\nMore stories: subscribe to Poko & Tiki for a new story every day!\n\n#kidsstories #cartoonforkids #learningforkids #pokoandtiki",
                               "tags": ["kids stories", "cartoon for kids", "Poko and Tiki", "learning for kids", "cartoon compilation",
                                        "preschool learning", "moral stories for kids", "safety for kids"]}
(ROOT / "launch/new_drafts.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(len(out), "drafts ready")
