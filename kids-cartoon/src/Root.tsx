import { Composition } from "remotion";
import { Episode, EpisodeScript, FPS, Timing } from "./Episode";
import { Banner, CompilationThumb, CompilationThumb2, CompilationThumb3, Logo } from "./Branding";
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
import ep11 from "../episodes/ep11.json";
import ep11Timing from "./episodes/ep11.timing.json";
import ep12 from "../episodes/ep12.json";
import ep12Timing from "./episodes/ep12.timing.json";
import ep13 from "../episodes/ep13.json";
import ep13Timing from "./episodes/ep13.timing.json";
import ep14 from "../episodes/ep14.json";
import ep14Timing from "./episodes/ep14.timing.json";
import ep15 from "../episodes/ep15.json";
import ep15Timing from "./episodes/ep15.timing.json";
import ep16 from "../episodes/ep16.json";
import ep16Timing from "./episodes/ep16.timing.json";
import ep17 from "../episodes/ep17.json";
import ep17Timing from "./episodes/ep17.timing.json";
import ep18 from "../episodes/ep18.json";
import ep18Timing from "./episodes/ep18.timing.json";
import ep19 from "../episodes/ep19.json";
import ep19Timing from "./episodes/ep19.timing.json";
import ep20 from "../episodes/ep20.json";
import ep20Timing from "./episodes/ep20.timing.json";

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
  { script: ep11 as EpisodeScript, timing: ep11Timing as Timing },
  { script: ep12 as EpisodeScript, timing: ep12Timing as Timing },
  { script: ep13 as EpisodeScript, timing: ep13Timing as Timing },
  { script: ep14 as EpisodeScript, timing: ep14Timing as Timing },
  { script: ep15 as EpisodeScript, timing: ep15Timing as Timing },
  { script: ep16 as EpisodeScript, timing: ep16Timing as Timing },
  { script: ep17 as EpisodeScript, timing: ep17Timing as Timing },
  { script: ep18 as EpisodeScript, timing: ep18Timing as Timing },
  { script: ep19 as EpisodeScript, timing: ep19Timing as Timing },
  { script: ep20 as EpisodeScript, timing: ep20Timing as Timing },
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
    <Composition id="thumb2" component={CompilationThumb2} durationInFrames={1} fps={FPS} width={1280} height={720} />
    <Composition id="thumb3" component={CompilationThumb3} durationInFrames={1} fps={FPS} width={1280} height={720} />
  </>
);
