"""Builds launch/kit.html (the channel launch kit page) from launch/videos.json.

Run after the episodes are rendered, so chapter times come from the real video lengths:
    python3 launch/build_kit.py
"""
import html, json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
data = json.loads((ROOT / "launch/videos.json").read_text())
RAW = "https://github.com/mohannad3500-png/Mohannad-Elwaleed/raw/claude/relaxed-einstein-h9jl11/kids-cartoon"
ch = data["channel"]


def duration(id_):
    f = ROOT / "out" / f"{id_}.mp4"
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True)
    return float(out.stdout.strip())


def ts(sec):
    sec = int(sec)
    return f"{sec // 60}:{sec % 60:02d}"


def short_desc(ep):
    return (
        f"{ep['lesson']}\n\n"
        "Poko the little blue bear and Tiki the bird learn an important lesson in this short cartoon "
        "story for children aged 4 to 7. Watch together, and ask your child: what would you do?\n\n"
        f"More Poko & Tiki stories: subscribe to {ch['handle']} for a new story every week!\n\n"
        "#kidsstories #cartoonforkids #safetyforkids #pokoandtiki #shorts"
    )


eps = data["episodes"]


def compilation(group, info, n):
    t, chapters = 0.0, []
    for ep in group:
        chapters.append(f"{ts(t)} {ep['title'].split(' | ')[0]}")
        t += duration(ep["id"])
    desc = (
        f"{info['intro']}\n\nStories in this video:\n" + "\n".join(chapters) +
        f"\n\nSubscribe to {ch['handle']} for a new Poko & Tiki story every week!\n\n#kidsstories #cartoonforkids #safetyforkids #pokoandtiki"
    )
    return {"n": n, "title": info["title"], "desc": desc, "total": ts(t)}


comps = [compilation(eps[:10], data["compilation"], 1)]
if "compilation2" in data and len(eps) >= 20:
    comps.append(compilation(eps[10:20], data["compilation2"], 2))
if "compilation3" in data and len(eps) >= 30:
    comps.append(compilation(eps[20:30], data["compilation3"], 3))
if "compilation4" in data and len(eps) >= 40:
    comps.append(compilation(eps[30:40], data["compilation4"], 4))
if "compilation5" in data and len(eps) >= 50:
    comps.append(compilation(eps[40:50], data["compilation5"], 5))
if "compilation6" in data and len(eps) >= 60:
    comps.append(compilation(eps[50:60], data["compilation6"], 6))
if "compilation7" in data and len(eps) >= 70:
    comps.append(compilation(eps[60:70], data["compilation7"], 7))
comp_tags = "kids stories, cartoon for kids, safety for kids, kids learning, preschool, moral stories, Poko and Tiki"

e = html.escape


def copy_block(label, text, cid, rows=None):
    tag = "textarea" if rows else "input"
    field = (
        f'<textarea id="{cid}" rows="{rows}" readonly>{e(text)}</textarea>' if rows
        else f'<input id="{cid}" type="text" value="{e(text)}" readonly>'
    )
    return f'''<div class="copy">
  <div class="copy-head"><label for="{cid}">{e(label)}</label><button type="button" data-copy="{cid}">Copy</button></div>
  {field}
</div>'''


schedule = [
    ("Done", "Episodes 1 to 60 and compilations 1 to 6 are uploaded or scheduled, going public daily until 2 Feb."),
    ("3 Feb", "Episode 61"),
    ("4 Feb", "Episode 62"),
    ("5 Feb", "Episode 63"),
    ("6 Feb", "Episode 64"),
    ("7 Feb", "Episode 65"),
    ("8 Feb", "Compilation 7 (long video) with its thumbnail"),
    ("9 Feb", "Episode 66"),
    ("10 Feb", "Episode 67"),
    ("11 Feb", "Episode 68"),
    ("12 Feb", "Episode 69"),
    ("13 Feb", "Episode 70. Ask Claude for episodes 71 to 80."),
]

ep_cards = []
for i, ep in enumerate(eps, 1):
    ep_cards.append(f'''<details class="card">
  <summary><span class="num">{i:02d}</span><span class="sum-title">{e(ep["title"].split(" | ")[0])}</span></summary>
  <div class="card-body">
    <p class="dl"><a href="{RAW}/videos/{ep["id"]}.mp4" target="_blank" rel="noopener">Download video</a> · vertical Short</p>
    {copy_block("Title", ep["title"], f"t{i}")}
    {copy_block("Description", short_desc(ep), f"d{i}", rows=8)}
    {copy_block("Tags", ep["tags"] + ", kids stories, cartoon for kids, Poko and Tiki", f"g{i}")}
    <p class="hint">Audience: <strong>Yes, it's made for kids</strong> · Playlist: {e(ch["playlist"])}</p>
  </div>
</details>''')

comp_html = "".join(f"""<div class="panel">
      <h3>Compilation {c["n"]}</h3>
      <p class="dl"><a href="{RAW}/videos/compilation_{c["n"]}.mp4" target="_blank" rel="noopener">Download compilation {c["n"]}</a> · 16:9, {c["total"]} long</p>
      {copy_block("Title", c["title"], f"ct{c['n']}")}
      {copy_block("Description (with chapters)", c["desc"], f"cd{c['n']}", rows=14)}
      {copy_block("Tags", comp_tags, f"cg{c['n']}")}
      <p class="hint">Upload as a normal video, not a Short. Thumbnail: thumb{"" if c["n"] == 1 else c["n"]}.png from Step 2. Audience: <strong>Yes, it's made for kids</strong>.</p>
    </div>""" for c in comps)

page = f'''<title>Poko &amp; Tiki Launch Kit</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@400;600;700&display=swap">
<style>
  /* Layout: single column checklist, one section per launch step, cards collapse so it reads on a phone. */
  :root {{
    --bg: #EEF6FF;
    --surface: #FFFFFF;
    --ink: #24163A;
    --muted: #5E5675;
    --line: #D6E2F2;
    --brand: #3B1F5C;
    --sun: #FFC53D;
    --sky: #4A8FE7;
    --ok: #2E9E62;
    --field: #F6F9FE;
    --display: "Fredoka", "Nunito", system-ui, sans-serif;
    --body: "Nunito", system-ui, -apple-system, "Segoe UI", sans-serif;
  }}
  @media (prefers-color-scheme: dark) {{
    :root:not([data-theme="light"]) {{
      --bg: #141022; --surface: #1F1933; --ink: #F1ECFA; --muted: #B5ABCB; --line: #342B4D;
      --brand: #CDB8F2; --sun: #FFD36B; --sky: #7FB2F5; --ok: #5CCB8E; --field: #181329; color-scheme: dark;
    }}
  }}
  :root[data-theme="dark"] {{
    --bg: #141022; --surface: #1F1933; --ink: #F1ECFA; --muted: #B5ABCB; --line: #342B4D;
    --brand: #CDB8F2; --sun: #FFD36B; --sky: #7FB2F5; --ok: #5CCB8E; --field: #181329; color-scheme: dark;
  }}
  body {{
    background: var(--bg); color: var(--ink); font-family: var(--body); font-size: 16px; line-height: 1.55;
    padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px));
    padding-block: 20px 48px;
  }}
  .wrap {{ max-width: 760px; margin: 0 auto; display: flex; flex-direction: column; gap: 28px; }}
  h1, h2, h3 {{ font-family: var(--display); color: var(--brand); text-wrap: balance; margin: 0; line-height: 1.15; }}
  h1 {{ font-size: clamp(30px, 7vw, 44px); }}
  h2 {{ font-size: 24px; display: flex; gap: 10px; align-items: baseline; }}
  h2 .step {{ font-size: 14px; font-family: var(--body); font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted); }}
  p {{ margin: 0; }}
  a {{ color: var(--sky); font-weight: 700; }}
  .hero {{ display: grid; grid-template-columns: 96px 1fr; gap: 16px; align-items: center; }}
  .hero img {{ width: 96px; height: 96px; border-radius: 50%; }}
  .hero p {{ color: var(--muted); }}
  section {{ display: flex; flex-direction: column; gap: 14px; }}
  .panel {{ background: var(--surface); border: 1px solid var(--line); border-radius: 16px; padding: 16px; display: flex; flex-direction: column; gap: 14px; min-width: 0; }}
  ol.checks {{ list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px; }}
  ol.checks li {{ display: grid; grid-template-columns: 26px 1fr; gap: 10px; align-items: start; }}
  ol.checks input {{ width: 22px; height: 22px; margin-top: 2px; accent-color: var(--ok); }}
  ol.checks label {{ min-width: 0; }}
  .copy {{ display: flex; flex-direction: column; gap: 6px; min-width: 0; }}
  .copy-head {{ display: flex; justify-content: space-between; align-items: center; gap: 8px; }}
  .copy label {{ font-size: 13px; font-weight: 700; letter-spacing: 0.05em; text-transform: uppercase; color: var(--muted); }}
  .copy input, .copy textarea {{ width: 100%; box-sizing: border-box; font: inherit; font-size: 15px; color: var(--ink); background: var(--field); border: 1px solid var(--line); border-radius: 10px; padding: 10px 12px; resize: vertical; }}
  button {{ font: inherit; font-weight: 700; font-size: 14px; border: 0; border-radius: 999px; padding: 6px 16px; background: var(--sun); color: #24163A; cursor: pointer; }}
  button:focus-visible, summary:focus-visible, a:focus-visible, input:focus-visible {{ outline: 3px solid var(--sky); outline-offset: 2px; }}
  button.done {{ background: var(--ok); color: #FFFFFF; }}
  .art {{ display: grid; grid-template-columns: 1fr; gap: 14px; }}
  .art figure {{ margin: 0; display: flex; flex-direction: column; gap: 6px; min-width: 0; }}
  .art img {{ width: 100%; max-width: 100%; border-radius: 12px; border: 1px solid var(--line); }}
  .art figcaption {{ font-size: 14px; color: var(--muted); }}
  .art .logo img {{ width: 160px; border-radius: 50%; }}
  .sched {{ display: grid; grid-template-columns: 72px 1fr; gap: 8px 14px; margin: 0; }}
  .sched dt {{ font-family: var(--display); font-weight: 600; color: var(--brand); }}
  .sched dd {{ margin: 0; min-width: 0; }}
  details.card {{ background: var(--surface); border: 1px solid var(--line); border-radius: 14px; }}
  details.card summary {{ list-style: none; cursor: pointer; padding: 14px 16px; display: grid; grid-template-columns: 34px 1fr; gap: 10px; align-items: center; font-weight: 700; }}
  details.card summary::-webkit-details-marker {{ display: none; }}
  .num {{ font-family: var(--display); color: var(--sky); font-variant-numeric: tabular-nums; }}
  .sum-title {{ min-width: 0; }}
  .card-body {{ padding: 0 16px 16px; display: flex; flex-direction: column; gap: 14px; }}
  .dl, .hint {{ font-size: 14px; color: var(--muted); }}
  .note {{ border-left: 4px solid var(--sun); padding: 4px 0 4px 12px; color: var(--muted); }}
  .cards {{ display: flex; flex-direction: column; gap: 10px; }}
  @media (prefers-reduced-motion: reduce) {{ * {{ transition: none !important; }} }}
</style>

<div class="wrap">
  <header class="hero">
    <img src="logo.png" alt="Poko the blue bear and Tiki the bird">
    <div>
      <h1>Poko &amp; Tiki Launch Kit</h1>
      <p>Everything to start the channel: art, copy-ready text for 66 uploads, a posting plan, and the steps to get paid. Tick items off as you go.</p>
    </div>
  </header>

  <section>
    <h2><span class="step">Step 1</span> Set up the YouTube channel</h2>
    <div class="panel">
      <ol class="checks">
        <li><input type="checkbox" id="c1"><label for="c1">In the YouTube app, tap your picture → <strong>Create a channel</strong>. Use the name below.</label></li>
        <li><input type="checkbox" id="c2"><label for="c2">Set the handle to <strong>{e(ch["handle"])}</strong> (backups if taken: {e(", ".join(ch["handleBackups"]))}).</label></li>
        <li><input type="checkbox" id="c3"><label for="c3">Upload the profile picture and banner from Step 2.</label></li>
        <li><input type="checkbox" id="c4"><label for="c4">Paste the channel description and keywords below.</label></li>
        <li><input type="checkbox" id="c5"><label for="c5">On a computer, open YouTube Studio → <strong>Settings → Channel → Advanced</strong>: set Country to <strong>Malaysia</strong> and choose <strong>"Yes, set this channel as made for kids"</strong>.</label></li>
        <li><input type="checkbox" id="c6"><label for="c6">Verify your phone number at youtube.com/verify. This unlocks custom thumbnails and long videos.</label></li>
        <li><input type="checkbox" id="c7"><label for="c7">Turn on 2-Step Verification for your Google account. YouTube requires it before you can get paid.</label></li>
        <li><input type="checkbox" id="c8"><label for="c8">Create a playlist called <strong>{e(ch["playlist"])}</strong> and add every episode to it.</label></li>
      </ol>
      {copy_block("Channel name", ch["name"], "chname")}
      {copy_block("Channel description", ch["description"], "chdesc", rows=10)}
      {copy_block("Channel keywords", ch["keywords"], "chkeys")}
      {copy_block("Playlist description", ch["playlistDescription"], "pldesc", rows=3)}
    </div>
  </section>

  <section>
    <h2><span class="step">Step 2</span> Channel art</h2>
    <div class="panel art">
      <figure class="logo"><img src="logo.png" alt="Profile picture"><figcaption>Profile picture, 800×800. <a href="{RAW}/launch/logo.png" target="_blank" rel="noopener">Open full size</a></figcaption></figure>
      <figure><img src="banner.png" alt="Channel banner"><figcaption>Banner, 2560×1440. The title sits in the area every device shows. <a href="{RAW}/launch/banner.png" target="_blank" rel="noopener">Open full size</a></figcaption></figure>
      <figure><img src="thumb.png" alt="Compilation 1 thumbnail"><figcaption>Thumbnail for compilation 1, 1280×720. <a href="{RAW}/launch/thumb.png" target="_blank" rel="noopener">Open full size</a></figcaption></figure>
      <figure><img src="thumb2.png" alt="Compilation 2 thumbnail"><figcaption>Thumbnail for compilation 2, 1280×720. <a href="{RAW}/launch/thumb2.png" target="_blank" rel="noopener">Open full size</a></figcaption></figure>
      <figure><img src="thumb3.png" alt="Compilation 3 thumbnail"><figcaption>Thumbnail for compilation 3, 1280×720. <a href="{RAW}/launch/thumb3.png" target="_blank" rel="noopener">Open full size</a></figcaption></figure>
      <figure><img src="thumb4.png" alt="Compilation 4 thumbnail"><figcaption>Thumbnail for compilation 4, 1280×720. <a href="{RAW}/launch/thumb4.png" target="_blank" rel="noopener">Open full size</a></figcaption></figure>
      <figure><img src="thumb5.png" alt="Compilation 5 thumbnail"><figcaption>Thumbnail for compilation 5, 1280×720. <a href="{RAW}/launch/thumb5.png" target="_blank" rel="noopener">Open full size</a></figcaption></figure>
      <figure><img src="thumb6.png" alt="Compilation 6 thumbnail"><figcaption>Thumbnail for compilation 6, 1280×720. <a href="{RAW}/launch/thumb6.png" target="_blank" rel="noopener">Open full size</a></figcaption></figure>
      <figure><img src="thumb7.png" alt="Compilation 7 thumbnail"><figcaption>Thumbnail for compilation 7, 1280×720. <a href="{RAW}/launch/thumb7.png" target="_blank" rel="noopener">Open full size</a></figcaption></figure>
      <p class="note">To save an image on your phone: open it full size, then press and hold it and choose Save.</p>
    </div>
  </section>

  <section>
    <h2><span class="step">Step 3</span> Posting plan</h2>
    <div class="panel">
      <dl class="sched">
        {"".join(f"<dt>{e(d)}</dt><dd>{e(x)}</dd>" for d, x in schedule)}
      </dl>
      <p class="note">Post at the same time each day. Late afternoon Malaysia time (4 to 6 pm) works well, when parents and kids are home.</p>
    </div>
  </section>

  <section>
    <h2><span class="step">Step 4</span> Upload the Shorts</h2>
    <p>For each one: upload in the YouTube app as a Short, paste the title, description and tags, and pick <strong>Yes, it's made for kids</strong>.</p>
    <div class="cards">
      {"".join(ep_cards)}
    </div>
  </section>

  <section>
    <h2><span class="step">Step 5</span> Upload the long compilations</h2>
    {comp_html}
  </section>

  <section>
    <h2><span class="step">Step 6</span> Facebook Page</h2>
    <div class="panel">
      <ol class="checks">
        <li><input type="checkbox" id="f1"><label for="f1">Create a Page named <strong>Poko &amp; Tiki</strong>, category <strong>Education</strong>. Use the same profile picture and banner.</label></li>
        <li><input type="checkbox" id="f2"><label for="f2">Post each episode as a Reel, a day after it goes on YouTube. Write captions for parents, like the one below.</label></li>
        <li><input type="checkbox" id="f3"><label for="f3">Put your YouTube channel link in the Page bio so parents can find the full series.</label></li>
      </ol>
      {copy_block("Page bio", "Short cartoon stories that teach kids aged 4 to 7 important safety and life skills. New Poko & Tiki story every week!", "fbbio", rows=3)}
      {copy_block("Example Reel caption", "Does your child know what to do if they get lost? Poko the bear learns 3 easy steps: stop and stay, find a helper, say your name. Watch together and practise! 🐻", "fbcap", rows=4)}
    </div>
  </section>

  <section>
    <h2><span class="step">Step 7</span> Get paid</h2>
    <div class="panel">
      <ol class="checks">
        <li><input type="checkbox" id="p1"><label for="p1">Reach <strong>1,000 subscribers</strong> plus either <strong>4,000 watch hours</strong> on long videos or <strong>10 million Shorts views</strong> in 90 days. YouTube Studio → Earn shows your progress.</label></li>
        <li><input type="checkbox" id="p2"><label for="p2">Apply in YouTube Studio → <strong>Earn</strong>, accept the terms, and link or create an <strong>AdSense</strong> account.</label></li>
        <li><input type="checkbox" id="p3"><label for="p3">Get your Malaysian tax number (TIN) from LHDN at <strong>mytax.hasil.gov.my → e-Daftar</strong>.</label></li>
        <li><input type="checkbox" id="p4"><label for="p4">In AdSense → Payments → Manage settings → <strong>United States tax info</strong>, fill in the <strong>W-8BEN</strong> as an individual in Malaysia with your TIN.</label></li>
        <li><input type="checkbox" id="p5"><label for="p5">Add your Malaysian bank account in AdSense. Google pays monthly once you reach US$100.</label></li>
        <li><input type="checkbox" id="p6"><label for="p6">Every year, declare the income on LHDN e-Filing if your total income is above the tax limit.</label></li>
      </ol>
    </div>
  </section>

  <section>
    <h2><span class="step">Rules</span> Keep the channel safe</h2>
    <div class="panel">
      <ol class="checks">
        <li><input type="checkbox" id="r1"><label for="r1">Always mark videos <strong>made for kids</strong>. It's required by law, and YouTube can penalize channels that don't.</label></li>
        <li><input type="checkbox" id="r2"><label for="r2">Only use music you have the rights to. The episodes have no music, so you're safe as they are.</label></li>
        <li><input type="checkbox" id="r3"><label for="r3">Never buy views, likes or subscribers. YouTube removes channels for it.</label></li>
        <li><input type="checkbox" id="r4"><label for="r4">Keep making new, different stories. Re-uploading the same video or copying other channels breaks the rules for getting paid.</label></li>
      </ol>
    </div>
  </section>
</div>

<script>
  document.querySelectorAll("[data-copy]").forEach((btn) => {{
    btn.addEventListener("click", () => {{
      const field = document.getElementById(btn.dataset.copy);
      const done = () => {{ btn.textContent = "Copied"; btn.classList.add("done"); setTimeout(() => {{ btn.textContent = "Copy"; btn.classList.remove("done"); }}, 1600); }};
      const fallback = () => {{ field.focus(); field.select(); try {{ document.execCommand("copy"); done(); }} catch (e) {{ btn.textContent = "Select and copy"; }} }};
      if (navigator.clipboard && navigator.clipboard.writeText) {{
        navigator.clipboard.writeText(field.value).then(done, fallback);
      }} else {{ fallback(); }}
    }});
  }});
  const KEY = "poko-kit-checks";
  let saved = {{}};
  try {{ saved = JSON.parse(localStorage.getItem(KEY) || "{{}}"); }} catch (e) {{ saved = {{}}; }}
  document.querySelectorAll(".checks input[type=checkbox]").forEach((box) => {{
    box.checked = !!saved[box.id];
    box.addEventListener("change", () => {{
      saved[box.id] = box.checked;
      try {{ localStorage.setItem(KEY, JSON.stringify(saved)); }} catch (e) {{}}
    }});
  }});
</script>
'''
(ROOT / "launch/kit.html").write_text(page)
print("kit.html written;", [c["total"] for c in comps])
