"""Appends drafts to launch/upload_queue.json. Each argument: label,postId,revision,publishAt"""
import json, sys
from pathlib import Path
p = Path(__file__).resolve().parent.parent / "launch/upload_queue.json"
q = json.loads(p.read_text())
have = {i["postId"] for i in q["items"]}
for a in sys.argv[1:]:
    label, pid, rev, at = a.split(",")
    if pid not in have:
        q["items"].append({"label": label, "postId": pid, "revision": rev, "publishAt": at, "done": False})
p.write_text(json.dumps(q, indent=1))
print(len(q["items"]), "in queue,", sum(not i["done"] for i in q["items"]), "waiting")
