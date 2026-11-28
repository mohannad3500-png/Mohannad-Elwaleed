# Poko & Tiki: kids cartoon series

Original animated Shorts for ages 4–7 (1080×1920, about 1–2 minutes). Poko is a little blue bear
and Tiki is his bird friend. Each episode teaches one life or safety skill with a narrator and
read-along subtitles: at most 6 words on screen, and the word being spoken turns yellow.

## Make a new episode

1. Copy `episodes/ep01.json` to `episodes/ep02.json` and write the new story.
   Each scene picks:
   - `bg`: `park`, `parkBusy` or `sunset`
   - `cast`: who is on screen
     - `who`: `poko`, `tiki`, `mama` or `rosa`
     - `x`: position, from 0 (left) to 1 (right); `toX` makes them walk there
     - `mood`: `happy`, `sad`, `surprised`, `thinking` or `brave`
     - `action`: `walk`, `wave`, `jump` or `fly`
     - `speaking`: `true` makes their mouth move
   - `props` (optional): `balloon`, `stopSign`, `phone`, `hearts` or `steps`
   - `text`: what the narrator says in that scene
2. Voice it:
   ```bash
   python3 scripts/narrate.py episodes/ep02.json
   ```
3. Add the episode to the `EPISODES` list in `src/Root.tsx`.
4. Render it:
   ```bash
   npx remotion render ep02 out/ep02.mp4
   ```
   Or preview it live first with `npm run studio`.

## Setup

```bash
npm install
pip install kokoro-onnx soundfile
mkdir -p models && cd models
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
```

The narrator voice is set at the top of `scripts/narrate.py` (`VOICE`, `SPEED`).
Fredoka font: SIL Open Font License.

## Story ideas from Reddit

Use Reddit posts (r/Parenting, r/AskParents, r/TeachingKids and similar) only for the idea:
a problem kids really face. Then write a fresh story with Poko and Tiki. Never copy a post's
words or include real names or details.

## Publishing for kids

- On YouTube, mark these videos **"Made for kids"**. That's the law (COPPA), not optional.
  Made-for-kids videos get no comments or personalized ads, so they earn less per view.
  Views from kids' series usually make up for it in volume.
- Keep every episode original. Repeating one template with nothing new is what YouTube's
  "inauthentic content" rule targets, so vary the stories, lessons and scenes.
