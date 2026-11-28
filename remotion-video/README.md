# AITAH story video (Remotion)

Vertical 1080×1920 story video: a male narrator reads the Reddit post word for word over
cozy cooking b-roll, with pop-in subtitles of at most 6 words timed to the narration.

- `public/voice.wav`: narration (Kokoro TTS, voice `am_michael`, speed 1.2)
- `src/words.json`: start/end time of every spoken word, used to time the subtitles
- `src/subtitles.ts`: groups words into ≤6-word chunks, breaking at punctuation and pauses
- `src/AitahStory.tsx`: the composition (background clips, audio, subtitles)

## Render

```bash
npm install
./download-bg.sh          # fetches the Pexels clips into public/bg (not committed)
npm run render            # writes out/aitah_story_remotion.mp4
```

Preview and tweak live with `npm run studio`.

Background footage from Pexels: cottonbro studio, Ro Man, Bon appétit, Eudes cs, Ummu, ARGA,
Los Muertos Crew.
