"""Titles, descriptions, tags and release times for the sing-along songs (prints JSON)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from songs import SONGS
ROOT = Path(__file__).resolve().parent.parent.parent
DATES = ["2026-12-06", "2026-12-10", "2026-12-13", "2026-12-17", "2026-12-20", "2026-12-24"]
TITLES = {
    "song01": "The Poko & Tiki Song | Sing Along Kids Song with Lyrics",
    "song02": "Brush Your Teeth Song | Poko & Tiki Sing Along for Kids",
    "song03": "Wash Your Hands Song | Poko & Tiki Sing Along for Kids",
    "song04": "Counting Song 1 to 10 | Poko & Tiki Sing Along for Kids",
    "song05": "The Colours Song | Poko & Tiki Sing Along for Kids",
    "song06": "Stop, Look and Listen Song | Road Safety Sing Along for Kids",
}
out = []
for s, d in zip(SONGS, DATES):
    words = []
    for k in dict.fromkeys(s["order"]):
        words.append(" ".join(t.split(":")[0].replace("~", "") for t in s["lines"][k][0].split() if not t.startswith("_")))
    text = (f"{s['lesson']}\n\nSing along with Poko the little blue bear and Tiki the bird! Every word lights up so little ones "
            f"can read and sing along. For children aged 4 to 7.\n\nLyrics:\n" + "\n".join(words) +
            "\n\nSubscribe to Poko & Tiki for a new story or song every day!\n\n#kidssongs #singalong #nurseryrhymes #pokoandtiki #shorts")
    tags = [t.strip() for t in s["tags"].split(",")] + ["kids songs", "sing along", "songs for kids", "Poko and Tiki", "cartoon for kids"]
    out.append({"file": s["id"], "title": TITLES[s["id"]], "text": text, "tags": tags, "publishAt": f"{d}T10:00:00+08:00"})
chapters, t = [], 0.0
for s in SONGS:
    chapters.append(f"{int(t)//60}:{int(t)%60:02d} {s['title']}")
    t += json.load(open(ROOT / "src/episodes" / f"{s['id']}.timing.json"))["duration"]
out.append({"file": "songs_compilation_1", "title": "Poko & Tiki Sing Along Songs for Kids | 6 Songs with Lyrics",
            "text": "Six happy sing-along songs with Poko the little blue bear and Tiki the bird! Brush your teeth, wash your hands, "
                    "count to ten, learn colours and stay safe on the road. Every word lights up so children aged 4 to 7 can sing along.\n\n"
                    "Songs in this video:\n" + "\n".join(chapters) +
                    "\n\nSubscribe to Poko & Tiki for a new story or song every day!\n\n#kidssongs #singalong #nurseryrhymes #pokoandtiki",
            "tags": ["kids songs", "sing along songs for kids", "nursery rhymes", "Poko and Tiki", "brush your teeth song",
                     "wash your hands song", "counting song", "colours song", "road safety song", "songs for kids"],
            "publishAt": "2026-12-27T10:00:00+08:00", "thumb": "thumb_songs1.png"})
print(json.dumps(out, indent=1, ensure_ascii=False))
