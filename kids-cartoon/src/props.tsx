import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import type { Word } from "./Subtitles";

const Pop: React.FC<{ at: number; x: number; y: number; children: React.ReactNode }> = ({ at, x, y, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - at, fps, config: { damping: 11, stiffness: 160 } });
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%, -50%) scale(${s})` }}>{children}</div>
  );
};

const StopHand = () => (
  <svg viewBox="-60 -60 120 120" width={190} height={190}>
    <polygon points="-25,-58 25,-58 58,-25 58,25 25,58 -25,58 -58,25 -58,-25" fill="#E8434F" stroke="white" strokeWidth={6} />
    <path d="M-18 30 L-18 -10 Q-18 -18 -11 -18 Q-4 -18 -4 -10 L-4 -28 Q-4 -36 3 -36 Q10 -36 10 -28 L10 -24 Q10 -31 17 -31 Q24 -31 24 -24 L24 10 Q24 32 4 34 L-6 34 Q-14 34 -18 30 Z" fill="white" />
  </svg>
);

const HelperHat = () => (
  <svg viewBox="-60 -60 120 120" width={190} height={190}>
    <circle r={58} fill="#3D9A5C" stroke="white" strokeWidth={6} />
    <ellipse cx={0} cy={10} rx={44} ry={10} fill="#245F38" />
    <path d="M-26 10 Q-24 -30 0 -32 Q24 -30 26 10 Z" fill="#7BD389" />
    <circle cx={0} cy={-14} r={7} fill="#FFD54A" />
  </svg>
);

const SpeechBubble = () => (
  <svg viewBox="-60 -60 120 120" width={190} height={190}>
    <circle r={58} fill="#4A8FE7" stroke="white" strokeWidth={6} />
    <path d="M-30 -22 Q-30 -32 -20 -32 L22 -32 Q32 -32 32 -22 L32 6 Q32 16 22 16 L-4 16 L-18 30 L-16 16 L-20 16 Q-30 16 -30 6 Z" fill="white" />
    <circle cx={-12} cy={-8} r={5} fill="#4A8FE7" />
    <circle cx={2} cy={-8} r={5} fill="#4A8FE7" />
    <circle cx={16} cy={-8} r={5} fill="#4A8FE7" />
  </svg>
);

const wordFrame = (words: Word[], match: RegExp, sceneStart: number, fps: number, fallback: number) => {
  const w = words.find((x) => match.test(x.w.toLowerCase()));
  return w ? Math.round((w.s - sceneStart) * fps) : fallback;
};

export const Prop: React.FC<{ kind: string; words: Word[]; sceneStart: number; sceneFrames: number }> = ({
  kind,
  words,
  sceneStart,
  sceneFrames,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  if (kind === "balloon") {
    const x = interpolate(frame, [0, sceneFrames], [520, 980]);
    const y = interpolate(frame, [0, sceneFrames], [1050, 380]);
    return (
      <svg style={{ position: "absolute", left: x - 70, top: y - 90, overflow: "visible" }} width={140} height={320}>
        <ellipse cx={70} cy={80} rx={62} ry={76} fill="#F0353F" />
        <ellipse cx={48} cy={52} rx={14} ry={22} fill="white" opacity={0.35} />
        <path d="M64 156 L76 156 L70 166 Z" fill="#C8202A" />
        <path d={`M70 166 Q${60 + Math.sin(frame / 6) * 14} 230 70 310`} stroke="#555" strokeWidth={3} fill="none" />
      </svg>
    );
  }
  if (kind === "stopSign") return <Pop at={wordFrame(words, /^stopped/, sceneStart, fps, 10)} x={540} y={820}><StopHand /></Pop>;
  if (kind === "phone") {
    const ring = Math.sin(frame * 0.9) * 10;
    return (
      <Pop at={wordFrame(words, /^call/, sceneStart, fps, 20)} x={760} y={880}>
        <svg viewBox="-70 -70 140 140" width={200} height={200} style={{ overflow: "visible", transform: `rotate(${ring}deg)` }}>
          <rect x={-32} y={-56} width={64} height={112} rx={14} fill="#2B2D42" />
          <rect x={-25} y={-44} width={50} height={80} rx={6} fill="#8ED1FC" />
          <circle cx={0} cy={46} r={5} fill="#8D99AE" />
          <path d="M44 -30 Q60 0 44 30 M54 -42 Q78 0 54 42" stroke="#FFD54A" strokeWidth={6} fill="none" strokeLinecap="round" />
        </svg>
      </Pop>
    );
  }
  if (kind === "hearts") {
    return (
      <>
        {[0, 1, 2, 3, 4, 5].map((i) => {
          const t = ((frame + i * 14) % 80) / 80;
          return (
            <svg key={i} viewBox="0 0 40 36" width={70} height={63}
              style={{ position: "absolute", left: 380 + i * 60 + Math.sin(frame / 8 + i) * 20, top: 1150 - t * 520, opacity: 1 - t }}>
              <path d="M20 34 L4 18 Q-4 8 6 2 Q14 -2 20 8 Q26 -2 34 2 Q44 8 36 18 Z" fill={i % 2 ? "#FF5C8A" : "#FF8FB1"} />
            </svg>
          );
        })}
      </>
    );
  }
  if (kind === "steps") {
    return (
      <>
        <Pop at={wordFrame(words, /^stop/, sceneStart, fps, 10)} x={260} y={860}><StopHand /></Pop>
        <Pop at={wordFrame(words, /^helper/, sceneStart, fps, 40)} x={540} y={860}><HelperHat /></Pop>
        <Pop at={wordFrame(words, /^name/, sceneStart, fps, 70)} x={820} y={860}><SpeechBubble /></Pop>
      </>
    );
  }
  return null;
};
