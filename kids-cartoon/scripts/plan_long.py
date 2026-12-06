"""Long videos only (from Dec 7 2026): one long video every day at 17:00 Malaysia time.
Short items are put on hold; the Shorts scheduled for Dec 7-17 were cancelled in vidIQ (made private).
Compilations are 14-story volumes (under YouTube's 15-minute limit for unverified channels).
New series episodes (11-12 min, landscape, dialogue) replace the compilation on Mon/Wed/Fri once each is ready."""
import json, datetime as dt
from pathlib import Path
R = Path(__file__).resolve().parent.parent
mixes = json.loads((R/"launch/mixes.json").read_text())
q = json.loads((R/"launch/upload_queue.json").read_text())
RAW = "https://raw.githubusercontent.com/mohannad3500-png/Mohannad-Elwaleed/claude/relaxed-einstein-h9jl11/kids-cartoon/"
CANCELLED = {"ep13","song01","ep14","ep15","ep16","ep17","ep18","ep19","song02","ep20"}
# combined video of the cancelled Shorts
mixes["stories_songs_1"] = {"name": "Poko & Tiki Stories and Songs", "theme": "stories",
    "episodes": ["ep13","ep14","ep15","song01","ep16","ep17","ep18","song02","ep19","ep20"]}
order = ["feelings_1","habits_1","learning_1","safety_2","kindness_2","habits_2","kindness_3","stories_1","stories_2"]
vols = []
for half in ("a","b"):
    for k in (order if half == "a" else ["safety_1"] + order[:1] + order[1:3] + ["safety_2","kindness_1"] + order[4:]):
        base = mixes[k]; eps = base["episodes"][:14] if half == "a" else base["episodes"][14:]
        if len(eps) < 8: continue
        key = f"{k}{half}"
        mixes[key] = {"name": base["name"] + (" Part 2" if half == "b" else ""), "theme": base.get("theme"), "episodes": eps, "thumb": k}
        vols.append(key)
seen = []; vols = [v for v in vols if not (v in seen or seen.append(v))]
for it in q["items"]:
    if it.get("done") and it["label"] in CANCELLED: it["cancelled"] = "Shorts stopped Dec 6; made private in vidIQ, combined into mix_stories_songs_1"
    elif not it.get("done"): it["hold"] = True; it.setdefault("holdReason", "short-form stopped by user on Dec 6 (long videos only)")
def item(key, day):
    thumb = mixes[key].get("thumb", key)
    return {"label": f"mix_{key}", "postId": None, "createDraft": True, "done": False, "musicSwapped": True,
            "videoUrl": RAW + f"videos/mix_{key}.mp4", "thumbUrl": RAW + f"launch/thumb_mix_{thumb}.png",
            "build": f"python3 scripts/build_mix.py {key}", "publishAt": day.isoformat(), "publishTime": "17:00"}
day = dt.date(2026, 12, 7); new = []
for key in ["stories_songs_1"] + vols:
    if day == dt.date(2026, 12, 12): day += dt.timedelta(days=1)   # Kindness mix already scheduled that day
    new.append(item(key, day)); day += dt.timedelta(days=1)
q["items"] += new
q["about"] = ("LONG VIDEOS ONLY (user request, Dec 6 2026). One long video every day at 17:00 Malaysia time, 3 uploads a day max (vidIQ free plan). "
              "Compilations = 14-story volumes under 15 minutes (channel not verified). New series episodes (11-12 min, 16:9, dialogue) go out Mon/Wed/Fri "
              "once ready, replacing that day's compilation (move the compilation to the end). Items with hold=true are old short-form items: skip them.")
(R/"launch/mixes.json").write_text(json.dumps(mixes, indent=1, ensure_ascii=False))
(R/"launch/upload_queue.json").write_text(json.dumps(q, indent=1, ensure_ascii=False))
for n in new: print(n["publishAt"], n["label"], len(mixes[n["label"][4:]]["episodes"]))
