import {
  AbsoluteFill,
  Audio,
  OffthreadVideo,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { CHUNKS, WORDS } from "./subtitles";

export const FPS = 30;
const AUDIO_SECONDS = WORDS[WORDS.length - 1].e + 0.6;
export const TOTAL_FRAMES = Math.ceil(AUDIO_SECONDS * FPS);

// Cozy cooking b-roll (Pexels), each shown for 14 seconds.
const CLIPS = [
  "4253149-hd_1080_2048_25fps",
  "14991823_1080_1920_30fps",
  "4057975-hd_1080_2048_25fps",
  "17489212_1080_1920_30fps",
  "13343327_1080_1920_30fps",
  "16130370_1080_1920_30fps",
  "4057920-hd_1080_2048_25fps",
  "14760448_1080_1920_30fps",
  "7613583-hd_1080_1920_24fps",
];
const CLIP_FRAMES = 14 * FPS;

const Background: React.FC = () => (
  <AbsoluteFill>
    {CLIPS.map((clip, i) => (
      <Sequence key={clip} from={i * CLIP_FRAMES} durationInFrames={CLIP_FRAMES}>
        <OffthreadVideo
          src={staticFile(`bg/${clip}.mp4`)}
          muted
          style={{ width: "100%", height: "100%", objectFit: "cover", filter: "brightness(0.92)" }}
        />
      </Sequence>
    ))}
  </AbsoluteFill>
);

const SubtitleChunk: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 14, stiffness: 220, mass: 0.6 } });
  const scale = interpolate(pop, [0, 1], [0.85, 1]);
  return (
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", padding: "0 90px" }}>
      <div
        style={{
          fontFamily: "Inter, sans-serif",
          fontWeight: 800,
          fontSize: 82,
          lineHeight: 1.15,
          color: "white",
          textAlign: "center",
          transform: `scale(${scale})`,
          WebkitTextStroke: "14px black",
          paintOrder: "stroke fill",
          textShadow: "0 6px 12px rgba(0,0,0,0.55)",
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};

export const AitahStory: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "black" }}>
    <Background />
    <Audio src={staticFile("voice.wav")} />
    {CHUNKS.map((c, i) => {
      const from = Math.round(c.start * FPS);
      const to = Math.round(c.end * FPS);
      return (
        <Sequence key={i} from={from} durationInFrames={Math.max(1, to - from)}>
          <SubtitleChunk text={c.text} />
        </Sequence>
      );
    })}
  </AbsoluteFill>
);
