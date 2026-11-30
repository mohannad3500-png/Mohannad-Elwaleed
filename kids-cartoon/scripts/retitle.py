"""Search-first YouTube titles: what parents search for comes first, the channel name last.
   "<Episode topic> | <search phrase for kids> | Poko & Tiki"   (e.g. "Say NO to Strangers | Stranger Safety for Kids | Poko & Tiki")
Writes launch/titles.json {label: new title} for every unpublished episode and compilation, and updates
launch/videos.json so drafts created later (episodes 201-300) use the new titles too."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
v = json.loads((ROOT / "launch/videos.json").read_text())
q = json.loads((ROOT / "launch/upload_queue.json").read_text())["items"]
SMALL = {"for", "to", "and", "the", "a", "of", "in", "on", "with", "at"}
FILL = SMALL | {"kids", "kid", "toddlers", "poko", "tiki", "s", "story", "cartoon"}


def tc(s):
    return " ".join(x if (i and x in SMALL) else x[:1].upper() + x[1:] for i, x in enumerate(s.split()))


def stems(s):
    return {w[:4] for w in re.findall(r"[a-z]+", s.lower()) if w not in FILL}


HEADS = {f"ep{int(l.split('|')[0]):02d}": l.split("|")[2].strip()
         for l in (ROOT / "launch/hooks.txt").read_text().splitlines() if l.strip() and not l.startswith("#")}


def episode_title(e):
    orig = e.setdefault("origTitle", e["title"])
    topic, *rest = [x.strip() for x in orig.split(" | ")]
    mid = ""
    for part in rest:  # the hand-written phrase, without the channel name
        part = re.sub(r"\s*(Poko & Tiki|Poko and Tiki|With Poko!?)\s*", " ", part).strip(" |")
        if part and stems(part) - stems(topic):
            mid = part
            break
    mid = mid.rstrip("!")
    if mid and not re.search(r"\b(kids|toddlers|children|preschool)\b", mid + " " + topic, re.I):
        mid += " for Kids"
    if not mid:
        tags = [t.strip() for t in e["tags"].split(",") if t.strip()]
        kidsy = [t for t in tags if re.search(r"\b(kids|toddlers)\b", t, re.I)]
        if kidsy and stems(kidsy[0]) - stems(topic):
            mid = tc(kidsy[0])
        else:
            mid = "Kids Cartoon" if re.search(r"\bkids\b", topic, re.I) else "Story for Kids"
    head = HEADS.get(e["id"])
    if head:  # character + situation + emotion, e.g. "Poko Gets LOST at the Supermarket! 😢 | Safety Story for Kids"
        t = f"{head} | {mid}"
        return t if len(t) <= 95 else head
    t = f"{topic} | {mid} | Poko & Tiki"
    return t if len(t) <= 100 else f"{topic} | Poko & Tiki"


eps = {e["id"]: e for e in v["episodes"]}
titles = {}
for it in q:
    lab = it["label"]
    if it.get("done") or lab not in eps:
        continue
    titles[lab] = episode_title(eps[lab])
# Compilations: lead with the theme, then length and the first two stories so each title is unique.
for c in range(1, 31):
    lab = f"compilation_{c}"
    if not any(i["label"] == lab and not i.get("done") for i in q):
        continue
    key = "compilation" if c == 1 else f"compilation{c}"
    old = v[key].setdefault("origTitle", v[key]["title"])
    theme = re.sub(r"^\d+\s+", "", old.split(" | ")[0]).strip()          # "Feelings Stories for Kids"
    firsts = [eps[f"ep{n:02d}"].get("origTitle", eps[f"ep{n:02d}"]["title"]).split(" | ")[0] for n in range(10 * c - 9, 10 * c - 7)]
    t = f"{theme} | {firsts[0]}, {firsts[1]} & More | Poko & Tiki"
    if len(t) > 100:
        t = f"{theme} | {firsts[0]} & More | Poko & Tiki"
    titles[lab] = t
# Keep the new episode titles for drafts that are created later.
for lab, t in titles.items():
    if lab in eps:
        eps[lab]["title"] = t
for c in range(21, 31):
    v[f"compilation{c}"]["title"] = titles[f"compilation_{c}"]
(ROOT / "launch/videos.json").write_text(json.dumps(v, indent=2, ensure_ascii=False))
(ROOT / "launch/titles.json").write_text(json.dumps(titles, indent=1, ensure_ascii=False))
print(len(titles), "titles")
