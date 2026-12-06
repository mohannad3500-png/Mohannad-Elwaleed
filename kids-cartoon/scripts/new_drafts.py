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


HEADS = {f"ep{int(l.split('|')[0]):02d}": l.split("|")[2].strip()
         for l in (ROOT / "launch/hooks.txt").read_text().splitlines() if l.strip() and not l.startswith("#")}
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

# Sing-along songs 7-14 and their compilation.
import sys
sys.path.insert(0, str(ROOT / "scripts/songs"))
from songs_more import MORE
SONG_TITLES = {
    "song07": "Good Night Song | Bedtime Lullaby for Kids | Poko & Tiki",
    "song08": "Clean Up Song | Tidy Up Song for Kids | Poko & Tiki",
    "song09": "Animal Sounds Song | Farm Animals for Toddlers | Poko & Tiki",
    "song10": "Yummy Fruit Song | Learn Fruits and Colours for Kids | Poko & Tiki",
    "song11": "Shapes Song | Circle, Square, Triangle for Kids | Poko & Tiki",
    "song12": "Feelings Song | Emotions Song for Kids | Poko & Tiki",
    "song13": "Weather Song | Sunny, Rainy, Windy for Kids | Poko & Tiki",
    "song14": "Please and Thank You Song | Manners Song for Kids | Poko & Tiki",
}
chapters, t = [], 0.0
for sg in MORE:
    words = [" ".join(x.split(":")[0].replace("~", "") for x in sg["lines"][k][0].split() if not x.startswith("_"))
             for k in dict.fromkeys(sg["order"])]
    out[sg["id"]] = {"title": SONG_TITLES[sg["id"]],
                     "text": f"{sg['lesson']}\n\nSing along with Poko the little blue bear and Tiki the bird! Every word lights up so little ones "
                             "can read and sing along. For children aged 2 to 7.\n\nLyrics:\n" + "\n".join(words) +
                             "\n\nSubscribe to Poko & Tiki for a new story or song every day!\n\n#kidssongs #singalong #nurseryrhymes #pokoandtiki #shorts",
                     "tags": [x.strip() for x in sg["tags"].split(",")] + ["kids songs", "sing along", "songs for kids", "Poko and Tiki", "cartoon for kids"]}
    chapters.append(f"{int(t)//60}:{int(t)%60:02d} {sg['title']}")
    t += json.loads((ROOT / "src/episodes" / f"{sg['id']}.timing.json").read_text())["duration"]
if (ROOT / "videos/songs_compilation_2.mp4").exists():
    out["songs_compilation_2"] = {
        "title": "Kids Songs Sing Along | Good Night, Clean Up, Animal Sounds & More | Poko & Tiki",
        "text": "Eight new sing-along songs with Poko the little blue bear and Tiki the bird: a bedtime lullaby, tidying up, animal sounds, "
                "fruits, shapes, feelings, the weather and magic words. Every word lights up so children can sing along.\n\n"
                "Songs in this video:\n" + "\n".join(chapters) +
                "\n\nSubscribe to Poko & Tiki for a new story or song every day!\n\n#kidssongs #singalong #nurseryrhymes #pokoandtiki",
        "tags": ["kids songs", "sing along songs for kids", "nursery rhymes", "good night song", "clean up song", "animal sounds song",
                 "shapes song", "feelings song", "weather song", "Poko and Tiki"]}

# Full series episodes (16:9, characters speak in their own voices).
for sp in sorted((ROOT / "series").glob("s*e*.json")):
    se = json.loads(sp.read_text())
    f = ROOT / f"videos/{se['id']}.mp4"
    if not f.exists():
        continue
    tm = json.loads((ROOT / f"src/series/{se['id']}.timing.json").read_text())
    mins = round(dur(f) / 60)
    num = int(se["id"].split("e")[1])
    cast = sorted({l["who"] for sc in se["scenes"] for l in sc["lines"]} - {"narrator"}, key=lambda c: (c not in ("poko", "tiki"), c != "poko", c))
    names = {"poko": "Poko", "tiki": "Tiki", "lulu": "Lulu", "bobo": "Bobo", "kai": "Kai", "mama": "Mama", "grandma": "Grandma",
             "grandpa": "Grandpa", "nina": "Nina", "mimi": "Mimi the kitten", "teacher": "the teacher", "doc": "Doctor Bear", "rosa": "Rosa", "baby": "Baby"}
    who = ", ".join(names.get(c, c.title()) for c in cast)
    ch = [f"0:00 {se.get('cold', {}).get('teaser', 'Coming up').split('?')[0]}?" if se.get("cold") else "0:00 Intro",
          f"{int(tm['scenes'][0]['start'])//60}:{int(tm['scenes'][0]['start'])%60:02d} The story begins"]
    out[se["id"]] = {"title": f"Poko & Tiki: {se['title']} | {mins} Minutes of Cartoons for Kids",
                     "text": f"Episode {num}: {se['title']}! A brand-new full episode of Poko & Tiki, with {who}. "
                             f"Funny, gentle and full of heart, made for children aged 2 to 7. Today's lesson: {se['lesson']}\n\n"
                             + "\n".join(ch) +
                             "\n\nSubscribe to Poko & Tiki for two new cartoons every day!\n\n#cartoonforkids #kidsstories #fullepisode #pokoandtiki",
                     "tags": ["cartoon for kids", "kids cartoon full episode", "kids stories", "stories for kids", "Poko and Tiki",
                              "moral stories for kids", "preschool cartoon", "funny cartoon for kids", "bedtime stories for kids", "learning for kids"]}

# Weekly ~20-minute themed mixes (launch/mixes.json) for watching on the TV.
MIXES = json.loads((ROOT / "launch/mixes.json").read_text())
for name, m in MIXES.items():
    f = ROOT / f"videos/mix_{name}.mp4"
    if not f.exists():
        continue
    t, ch = 0.0, []
    for eid in m["episodes"]:
        if eid.startswith("song"):
            head = "Sing-along: " + json.loads((ROOT / f"episodes/{eid}.json").read_text())["title"]
        else:
            head = HEADS.get(eid) or eps[eid].get("origTitle", eps[eid]["title"]).split(" | ")[0]
        ch.append(f"{int(t)//60}:{int(t)%60:02d} {head}")
        t += dur(ROOT / "videos" / f"{eid}.mp4")
    mins = round(dur(f) / 60)
    out[f"mix_{name}"] = {"title": f"{m['name']} | {mins} Minutes of Cartoons for Kids",
                          "text": f"{mins} minutes of {m['name'].replace('Poko & Tiki ', '').lower()} with Poko the little blue bear and Tiki the bird: "
                                  f"{len(m['episodes'])} short stories in one video, perfect for the TV, car rides and quiet time. "
                                  "Every story teaches one simple lesson for children aged 2 to 7.\n\nStories in this video:\n" + "\n".join(ch) +
                                  "\n\nSubscribe to Poko & Tiki for two new cartoons every day!\n\n#kidsstories #cartoonforkids #storiesforkids #pokoandtiki",
                          "tags": ["kids stories", "stories for kids", "cartoon for kids", "kids cartoon compilation", f"{m['theme']} for kids",
                                   "bedtime stories for kids", "moral stories for kids", "preschool learning", "Poko and Tiki", "learning for kids"]}

(ROOT / "launch/new_drafts.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(len(out), "drafts ready")
