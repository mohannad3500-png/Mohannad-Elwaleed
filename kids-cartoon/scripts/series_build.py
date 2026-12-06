"""Turn a plain-text series script into the JSON the voice and video steps read.

Usage: python3 scripts/series_build.py series/s01e01.txt   -> series/s01e01.json

  id: s01e01
  title: The Case of the Missing Cake
  lesson: Telling the truth, even when it is hard.
  cold: 9 1-4 | Who took the cake?   (cold open: scene 9, its lines 1 to 4, then a narrator teaser)
  == kitchen | poko 0.25 happy, tiki 0.45 happy walk 0.5 | cake
  narrator: It was a sunny morning.
  poko (surprised) {boing} [jump]: Whoa!

Scene line: "== <bg> | <who x mood [toX] [action]>, ... | <prop> <prop>"
Dialogue:   "<who> (mood) {sfx} [action]: text"   (mood, sfx and action are optional)
"""
import json, re, sys
from pathlib import Path

ACTIONS = {"walk", "wave", "jump", "fly", "dance"}


def cast_member(spec):
    parts = spec.split()
    c = {"who": parts[0], "x": float(parts[1])}
    for p in parts[2:]:
        if re.fullmatch(r"[0-9.]+", p):
            c["toX"] = float(p)
        elif p in ACTIONS:
            c["action"] = p
        elif p.startswith("y="):
            c["y"] = float(p[2:])
        else:
            c["mood"] = p
    return c


def main(path):
    ep, scene = {"scenes": []}, None
    for raw in Path(path).read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("=="):
            parts = [p.strip() for p in line[2:].split("|")]
            scene = {"bg": parts[0], "cast": [cast_member(s) for s in parts[1].split(",") if s.strip()],
                     "props": parts[2].split() if len(parts) > 2 else [], "lines": []}
            ep["scenes"].append(scene)
            continue
        m = re.match(r"^cold:\s*(\d+)\s+(\d+)-(\d+)\s*(\|\s*(.+))?$", line)
        if m and scene is None:
            ep["cold"] = {"scene": int(m.group(1)), "from": int(m.group(2)), "to": int(m.group(3)), "teaser": m.group(5) or ""}
            continue
        m = re.match(r"^(id|title|lesson):\s*(.+)$", line)
        if m and scene is None:
            ep[m.group(1)] = m.group(2)
            continue
        m = re.match(r"^([a-z]+)\s*(\(([a-z]+)\))?\s*(\{([a-z]+)\})?\s*(\[([a-z]+)\])?\s*:\s*(.+)$", line)
        if not m:
            raise SystemExit(f"Can't read: {raw}")
        rec = {"who": m.group(1), "text": m.group(8)}
        if m.group(3): rec["mood"] = m.group(3)
        if m.group(5): rec["sfx"] = m.group(5)
        if m.group(7): rec["action"] = m.group(7)
        if rec["who"] != "narrator" and not any(c["who"] == rec["who"] for c in scene["cast"]):
            raise SystemExit(f"{rec['who']} speaks but is not in the scene: {raw}")
        scene["lines"].append(rec)
    out = Path(path).with_suffix(".json")
    out.write_text(json.dumps(ep, indent=1))
    words = sum(len(l["text"].split()) for s in ep["scenes"] for l in s["lines"])
    print(f"{out}: {len(ep['scenes'])} scenes, {sum(len(s['lines']) for s in ep['scenes'])} lines, {words} words")


if __name__ == "__main__":
    main(sys.argv[1])
