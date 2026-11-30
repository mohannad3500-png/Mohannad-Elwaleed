"""Plans the weekly long videos (about 20 minutes, 28 stories each) by theme and writes launch/mixes.json.
Each episode is used in at most one mix; the first one is "Poko & Tiki Safety Stories" with the published episodes."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
v = json.loads((ROOT / "launch/videos.json").read_text())
eps = v["episodes"]
THEMES = {
    "safety": ("Safety Stories", r"safety|danger|stranger|emergency|fire|lost|medicine|poison|sharp|hot |burn|traffic|road|seatbelt|helmet|pool"),
    "kindness": ("Kindness & Manners Stories", r"kind|manners|shar|please|thank|sorry|friend|help|polite|gentle|include|fair|honest|truth"),
    "feelings": ("Feelings Stories", r"feeling|emotion|calm|anger|angry|sad|jealous|worr|nervous|brave|scared|fear|lonely|proud|embarrass"),
    "habits": ("Healthy Habits Stories", r"health|teeth|tooth|wash|sleep|bed ?time|bath|eat|food|water|exercise|sick|germ|toilet|potty|nose|nails"),
    "learning": ("Learning Stories", r"learn|count|colou?r|shape|number|animal|opposite|days of|weather|senses|season|body|planet|space|dinosaur"),
}
ORDER = ["safety", "kindness", "feelings", "habits", "learning", "safety", "kindness", "habits", "learning", "kindness"]
SIZE, used, mixes, vol = 28, set(), {}, {}
for th in ORDER:
    name, rx = THEMES[th]
    pick = [e["id"] for e in eps if e["id"] not in used and re.search(rx, (e["tags"] + " " + e.get("origTitle", e["title"])).lower())][:SIZE]
    if len(pick) < 20:
        continue
    vol[th] = vol.get(th, 0) + 1
    used.update(pick)
    mixes[f"{th}_{vol[th]}"] = {"name": f"Poko & Tiki {name}" + (f" {vol[th]}" if vol[th] > 1 else ""), "theme": th, "episodes": pick}
rest = [e["id"] for e in eps if e["id"] not in used]
for k in range(0, len(rest) - 19, SIZE):
    n = k // SIZE + 1
    mixes[f"stories_{n}"] = {"name": f"Poko & Tiki Stories for Kids {n}", "theme": "stories", "episodes": rest[k:k + SIZE]}
(ROOT / "launch/mixes.json").write_text(json.dumps(mixes, indent=1))
for k, m in mixes.items():
    print(k, len(m["episodes"]), m["episodes"][:4])
