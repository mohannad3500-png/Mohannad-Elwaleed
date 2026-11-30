"""Adds a cold-open hook to episodes 8-300: a new first scene that shows the problem straight away
("Oh no! Poko is lost!") and says the lesson's name, before the story starts. Hooks and titles live in
launch/hooks.txt. Safe to run again: an episode that already has its hook is left alone.
   Usage: python3 scripts/apply_hooks.py            (then narrate and render the changed episodes)"""
import copy, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
v = json.loads((ROOT / "launch/videos.json").read_text())
eps = {e["id"]: e for e in v["episodes"]}
PROBLEM = re.compile(r"oh no|oops|ouch|cr(y|ied)|scared|lost|sad|angry|hurt|dizzy|wanted|could not|didn't|did not|but |uh-oh", re.I)
changed = []
for line in (ROOT / "launch/hooks.txt").read_text().splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    n, hook, _head = line.split("|")
    eid = f"ep{int(n):02d}"
    p = ROOT / f"episodes/{eid}.json"
    s = json.loads(p.read_text())
    if s.get("hook"):
        continue
    sc = s["scenes"]
    pi = next((i for i, x in enumerate(sc) if i > 0 and PROBLEM.search(x["text"])), 1)
    lesson = eps[eid].get("origTitle", eps[eid]["title"]).split(" | ")[0].strip()
    lesson = lesson if lesson.endswith(("!", "?")) else lesson + "!"
    cast = []
    for c in copy.deepcopy(sc[pi]["cast"]):
        if not 0.05 <= c.get("x", 0.5) <= 0.95:  # entering from off screen: start where it ends up
            c["x"] = min(0.85, max(0.15, c.get("toX", c.get("x", 0.5))))
        c.pop("toX", None)
        if c.get("action") == "walk":
            c.pop("action")
        cast.append(c)
    first = {"bg": sc[pi]["bg"], "cast": cast, "props": [x for x in sc[pi].get("props", []) if isinstance(x, str)],
             "text": f"{hook} {lesson}"}
    s["scenes"] = [first] + sc
    s["hook"] = {"text": hook, "from": pi}
    p.write_text(json.dumps(s, indent=1, ensure_ascii=False))
    changed.append(eid)
print(len(changed), "episodes got a hook")
