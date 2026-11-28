import { Composition } from "remotion";
import { Episode, EpisodeScript, FPS, Timing } from "./Episode";
import { Banner, CompilationThumb, Logo } from "./Branding";
import ep01 from "../episodes/ep01.json";
import ep01Timing from "./episodes/ep01.timing.json";
import ep02 from "../episodes/ep02.json";
import ep02Timing from "./episodes/ep02.timing.json";
import ep03 from "../episodes/ep03.json";
import ep03Timing from "./episodes/ep03.timing.json";
import ep04 from "../episodes/ep04.json";
import ep04Timing from "./episodes/ep04.timing.json";
import ep05 from "../episodes/ep05.json";
import ep05Timing from "./episodes/ep05.timing.json";
import ep06 from "../episodes/ep06.json";
import ep06Timing from "./episodes/ep06.timing.json";
import ep07 from "../episodes/ep07.json";
import ep07Timing from "./episodes/ep07.timing.json";
import ep08 from "../episodes/ep08.json";
import ep08Timing from "./episodes/ep08.timing.json";
import ep09 from "../episodes/ep09.json";
import ep09Timing from "./episodes/ep09.timing.json";
import ep10 from "../episodes/ep10.json";
import ep10Timing from "./episodes/ep10.timing.json";

// Add each new episode here after running scripts/narrate.py for it.
export const EPISODES: { script: EpisodeScript; timing: Timing }[] = [
  { script: ep01 as EpisodeScript, timing: ep01Timing as Timing },
  { script: ep02 as EpisodeScript, timing: ep02Timing as Timing },
  { script: ep03 as EpisodeScript, timing: ep03Timing as Timing },
  { script: ep04 as EpisodeScript, timing: ep04Timing as Timing },
  { script: ep05 as EpisodeScript, timing: ep05Timing as Timing },
  { script: ep06 as EpisodeScript, timing: ep06Timing as Timing },
  { script: ep07 as EpisodeScript, timing: ep07Timing as Timing },
  { script: ep08 as EpisodeScript, timing: ep08Timing as Timing },
  { script: ep09 as EpisodeScript, timing: ep09Timing as Timing },
  { script: ep10 as EpisodeScript, timing: ep10Timing as Timing },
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
    <Composition id="logo" component={Logo} durationInFrames={1} fps={FPS} width={800} height={800} />
    <Composition id="banner" component={Banner} durationInFrames={1} fps={FPS} width={2560} height={1440} />
    <Composition id="thumb" component={CompilationThumb} durationInFrames={1} fps={FPS} width={1280} height={720} />
  </>
);
