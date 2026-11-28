import { Composition } from "remotion";
import { Episode, EpisodeScript, FPS, Timing } from "./Episode";
import ep01 from "../episodes/ep01.json";
import ep01Timing from "./episodes/ep01.timing.json";

// Add each new episode here after running scripts/narrate.py for it.
const EPISODES: { script: EpisodeScript; timing: Timing }[] = [
  { script: ep01 as EpisodeScript, timing: ep01Timing as Timing },
];

export const RemotionRoot: React.FC = () => (
  <>
    {EPISODES.map(({ script, timing }) => (
      <Composition
        key={script.id}
        id={script.id}
        component={Episode}
        defaultProps={{ script, timing }}
        durationInFrames={Math.ceil(timing.duration * FPS)}
        fps={FPS}
        width={1080}
        height={1920}
      />
    ))}
  </>
);
