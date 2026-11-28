import { Composition } from "remotion";
import { AitahStory, FPS, TOTAL_FRAMES } from "./AitahStory";

export const RemotionRoot: React.FC = () => (
  <Composition
    id="AitahStory"
    component={AitahStory}
    durationInFrames={TOTAL_FRAMES}
    fps={FPS}
    width={1080}
    height={1920}
  />
);
