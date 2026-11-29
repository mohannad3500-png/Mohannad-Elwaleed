"""Small helpers for writing a batch of episode scripts.

Each episode is written as:  E(id, short_title, youtube_title, tags, lesson, lesson_icons, scenes)
where scenes are the story scenes; the "Remember, friends" scene and the goodbye are added for you.
Characters: poko, mama, rosa, lulu, bobo, doc, grandma, grandpa, baby, teacher (Miss Daisy), kai, stranger,
tiki (bird, flies), mimi (kitten). Moods: happy, sad, surprised, thinking, brave.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def P(x, mood=None, **k):
    return C("poko", x, mood, **k)


def C(who, x, mood=None, **k):
    d = {"who": who, "x": x}
    if mood:
        d["mood"] = mood
    d.update(k)
    return d


def T(x=0.7, y=0.45, speaking=False):
    d = {"who": "tiki", "x": x, "y": y, "action": "fly"}
    if speaking:
        d["speaking"] = True
    return d


def I(*pairs):
    return {"kind": "icons", "items": [{"icon": a, "word": b} for a, b in pairs]}


def S(bg, cast, text, *props):
    d = {"bg": bg, "cast": cast, "text": text}
    if props:
        d["props"] = list(props)
    return d


def E(id_, title, yt, tags, lesson, icons, scenes, remember="Remember, friends. "):
    scenes = list(scenes) + [
        S("sunset", [P(0.4, "happy", action="wave"), T(0.68, 0.5)], remember + lesson, *([I(*icons)] if icons else [])),
        S("sunset", [P(0.4, "happy", action="jump"), T(0.68, 0.48)], "See you next time with Poko and Tiki. Bye bye!"),
    ]
    for s in scenes:
        for p in s.get("props", []):
            if isinstance(p, dict):
                low = s["text"].lower()
                for it in p["items"]:
                    assert it["word"].lower() in low, f"{id_}: icon word '{it['word']}' not in: {s['text']}"
    return {"id": id_, "title": title, "yt": yt, "tags": tags, "lesson": lesson, "scenes": scenes}


def save(eps, comp_n, comp_title, comp_intro, thumb_line1, thumb_line2, guest):
    vids = json.loads((ROOT / "launch/videos.json").read_text())
    have = {e["id"] for e in vids["episodes"]}
    for e in eps:
        (ROOT / "episodes" / f"{e['id']}.json").write_text(json.dumps(
            {"id": e["id"], "title": e["title"], "lesson": e["lesson"], "scenes": e["scenes"]}, indent=2))
        meta = {"id": e["id"], "title": e["yt"], "lesson": e["lesson"], "tags": e["tags"]}
        if e["id"] in have:
            vids["episodes"] = [meta if v["id"] == e["id"] else v for v in vids["episodes"]]
        else:
            vids["episodes"].append(meta)
    vids["episodes"].sort(key=lambda v: int(v["id"][2:]))
    vids[f"compilation{comp_n}"] = {"title": comp_title, "intro": comp_intro}
    (ROOT / "launch/videos.json").write_text(json.dumps(vids, indent=2, ensure_ascii=False))
    th = json.loads((ROOT / "launch/thumbs.json").read_text())
    th[str(comp_n)] = {"line1": thumb_line1, "line2": thumb_line2, "guest": guest}
    (ROOT / "launch/thumbs.json").write_text(json.dumps(th, indent=2))
    print("saved", [e["id"] for e in eps])
