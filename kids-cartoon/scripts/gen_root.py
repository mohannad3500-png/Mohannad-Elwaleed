"""Rewrites the episode list in src/Root.tsx from every narrated episode (episodes/epNN.json with a timing file),
and registers a thumbnail composition for each entry in launch/thumbs.json."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ids = sorted(p.stem for p in (ROOT / "episodes").glob("ep*.json") if (ROOT / "src/episodes" / f"{p.stem}.timing.json").exists())
src = (ROOT / "src/Root.tsx").read_text()
imports = "".join(f'import {i} from "../episodes/{i}.json";\nimport {i}Timing from "./episodes/{i}.timing.json";\n' for i in ids)
listing = "".join(f"  {{ script: {i} as EpisodeScript, timing: {i}Timing as Timing }},\n" for i in ids)
src = re.sub(r'(import ep\d+ from "\.\./episodes/ep\d+\.json";\nimport ep\d+Timing from "\./episodes/ep\d+\.timing\.json";\n)+', imports, src, count=1)
src = re.sub(r"(export const EPISODES[^\n]*\n)(  \{ script: [^\n]*\n)+", lambda m: m.group(1) + listing, src, count=1)
thumbs = json.loads((ROOT / "launch/thumbs.json").read_text())
block = "".join(
    f'    <Composition id="thumb{n}" component={{CompilationThumbX}} defaultProps={{{json.dumps(t)}}} durationInFrames={{1}} fps={{FPS}} width={{1280}} height={{720}} />\n'
    for n, t in thumbs.items())
src = re.sub(r"    \{/\* generated thumbs \*/\}\n(.*\n)*?    \{/\* end generated thumbs \*/\}\n", "", src)
src = src.replace("  </>\n);", "    {/* generated thumbs */}\n" + block + "    {/* end generated thumbs */}\n  </>\n);")
if "CompilationThumbX, Logo" not in src:
    src = src.replace(", Logo } from \"./Branding\"", ", CompilationThumbX, Logo } from \"./Branding\"")
(ROOT / "src/Root.tsx").write_text(src)
print(len(ids), "episodes,", len(thumbs), "generated thumbs")
