"""Prints the YouTube draft details (title, description, tags, release time) for one batch.
   Usage: python3 scripts/draft_info.py COMPILATION_NUMBER     (8 = episodes 71-80, released from 14 Feb 2027)"""
import datetime as dt, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
n = int(sys.argv[1])
v = json.loads((ROOT / "launch/videos.json").read_text())
eps = [e for e in v["episodes"] if (n - 1) * 10 < int(e["id"][2:]) <= n * 10]
day = dt.date(2027, 2, 14) + dt.timedelta(days=(n - 8) * 11)
STD = ("Poko the little blue bear and Tiki the bird learn an important lesson in this short cartoon story for children "
       "aged 4 to 7. Watch together, and ask your child: what would you do?\n\nMore stories: subscribe to Poko & Tiki for a new story every week!")


def dur(i):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ROOT / "out" / f"{i}.mp4")], capture_output=True, text=True)
    return float(out.stdout)


def tag(e):
    w = [x for x in re.sub(r"[^a-z ]", "", e["tags"].split(",")[0].lower()).split() if x not in {"for", "kids", "the", "to", "a", "and", "with"}]
    return "#" + "".join(w[:2])


items = []
for e in eps[:5] + [None] + eps[5:]:
    if e is None:
        t, ch = 0.0, []
        for x in eps:
            ch.append(f"{int(t)//60}:{int(t)%60:02d} {x['title'].split(' | ')[0]}")
            t += dur(x["id"])
        c = v[f"compilation{n}"]
        items.append({"file": f"compilation_{n}", "title": c["title"],
                      "text": c["intro"] + "\n\n" + "\n".join(ch) + "\n\nMore stories: subscribe to Poko & Tiki for a new story every week!\n\n#kidsstories #cartoonforkids #learningforkids #pokoandtiki",
                      "tags": ["kids stories", "cartoon for kids", "Poko and Tiki", "learning for kids", "cartoon compilation", "preschool learning", "moral stories for kids", "safety for kids"],
                      "thumb": f"thumb{n}.png"})
    else:
        items.append({"file": e["id"], "title": e["title"],
                      "text": f"{e['lesson']}\n\n{STD}\n\n#kidsstories #cartoonforkids {tag(e)} #pokoandtiki #shorts",
                      "tags": [t.strip() for t in e["tags"].split(",")] + ["kids stories", "cartoon for kids", "Poko and Tiki"]})
    items[-1]["publishAt"] = f"{day.isoformat()}T17:00:00+08:00"
    day += dt.timedelta(days=1)
print(json.dumps(items, indent=1, ensure_ascii=False))
