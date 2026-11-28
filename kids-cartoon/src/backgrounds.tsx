import { useCurrentFrame } from "remotion";

export const GROUND_Y = 1500;

type Palette = { skyTop: string; skyBottom: string; sun: string; hillBack: string; hillFront: string; grass: string };

const PALETTES: Record<string, Palette> = {
  park: { skyTop: "#7CC8FF", skyBottom: "#DDF3FF", sun: "#FFD84D", hillBack: "#8FD47A", hillFront: "#6CC05A", grass: "#5BB04B" },
  parkBusy: { skyTop: "#86CCFF", skyBottom: "#E4F5FF", sun: "#FFD84D", hillBack: "#93D27F", hillFront: "#71BF5E", grass: "#5FAF4E" },
  sunset: { skyTop: "#FF8E72", skyBottom: "#FFD6A0", sun: "#FFF0A8", hillBack: "#C98BB9", hillFront: "#8E6FB0", grass: "#6F5AA0" },
};

const Cloud: React.FC<{ x: number; y: number; s: number }> = ({ x, y, s }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} opacity={0.95}>
    <ellipse cx={0} cy={0} rx={90} ry={46} fill="white" />
    <ellipse cx={70} cy={-20} rx={70} ry={52} fill="white" />
    <ellipse cx={140} cy={4} rx={80} ry={42} fill="white" />
  </g>
);

const Tree: React.FC<{ x: number; y: number; s: number; sway: number; color: string }> = ({ x, y, s, sway, color }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-16} y={-160} width={32} height={170} rx={12} fill="#8A5A3B" />
    <g transform={`rotate(${sway} 0 -160)`}>
      <circle cx={0} cy={-230} r={95} fill={color} />
      <circle cx={-70} cy={-180} r={60} fill={color} />
      <circle cx={70} cy={-180} r={60} fill={color} />
      <circle cx={-30} cy={-260} r={22} fill="white" opacity={0.18} />
    </g>
  </g>
);

const Duck: React.FC<{ x: number; y: number; t: number }> = ({ x, y, t }) => (
  <g transform={`translate(${x} ${y + Math.sin(t) * 5})`}>
    <ellipse cx={0} cy={0} rx={34} ry={20} fill="#FFFFFF" />
    <circle cx={26} cy={-22} r={15} fill="#FFFFFF" />
    <path d="M38 -22 L54 -18 L38 -14 Z" fill="#FF9A1F" />
    <circle cx={30} cy={-26} r={3} fill="#2B1B2E" />
  </g>
);

const Walker: React.FC<{ x: number; color: string; s: number; t: number }> = ({ x, color, s, t }) => (
  <g transform={`translate(${x} ${1235 + Math.abs(Math.sin(t)) * -8}) scale(${s})`} opacity={0.55}>
    <ellipse cx={0} cy={0} rx={30} ry={40} fill={color} />
    <circle cx={0} cy={-58} r={26} fill={color} />
    <circle cx={-18} cy={-80} r={10} fill={color} />
    <circle cx={18} cy={-80} r={10} fill={color} />
  </g>
);

export const Background: React.FC<{ kind: string }> = ({ kind }) => {
  const frame = useCurrentFrame();
  const p = PALETTES[kind] ?? PALETTES.park;
  const drift = (base: number, speed: number) => ((base + frame * speed) % 1500) - 300;
  const sway = Math.sin(frame / 22) * 2.5;
  const sunset = kind === "sunset";

  return (
    <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
      <defs>
        <linearGradient id={`sky-${kind}`} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={p.skyTop} />
          <stop offset="1" stopColor={p.skyBottom} />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill={`url(#sky-${kind})`} />
      <circle cx={sunset ? 540 : 860} cy={sunset ? 1040 : 260} r={sunset ? 170 : 110 + Math.sin(frame / 15) * 4} fill={p.sun} />
      <Cloud x={drift(0, 0.6)} y={330} s={1} />
      <Cloud x={drift(700, 0.4)} y={520} s={0.7} />
      <Cloud x={drift(1150, 0.5)} y={160} s={0.8} />
      <ellipse cx={200} cy={1260} rx={620} ry={260} fill={p.hillBack} />
      <ellipse cx={960} cy={1290} rx={640} ry={250} fill={p.hillBack} />
      <Tree x={140} y={1230} s={0.9} sway={sway} color={sunset ? "#7B5FA8" : "#3E9E4F"} />
      <Tree x={930} y={1220} s={1.05} sway={-sway} color={sunset ? "#6C4F9A" : "#2F8C45"} />
      {kind === "parkBusy" &&
        [0, 1, 2, 3, 4].map((i) => (
          <Walker
            key={i}
            x={((i * 260 + frame * (i % 2 ? 1.6 : -1.3)) % 1400 + 1400) % 1400 - 160}
            color={["#E07A5F", "#9C89B8", "#F2CC8F", "#81B29A", "#F4978E"][i]}
            s={0.8 + (i % 3) * 0.12}
            t={frame * 0.4 + i}
          />
        ))}
      <rect x={0} y={1280} width={1080} height={640} fill={p.hillFront} />
      <path d={`M0 1290 Q540 1230 1080 1290 L1080 1920 L0 1920 Z`} fill={p.grass} />
      {!sunset && (
        <g>
          <ellipse cx={820} cy={1700} rx={230} ry={70} fill="#6EC6F0" />
          <ellipse cx={800} cy={1690} rx={160} ry={34} fill="#9ADCF7" opacity={0.6} />
          <Duck x={760} y={1690} t={frame / 10} />
          <Duck x={880} y={1705} t={frame / 10 + 2} />
        </g>
      )}
      <path d="M380 1920 Q470 1600 540 1300 L600 1300 Q600 1600 700 1920 Z" fill={sunset ? "#B89BC9" : "#E9D8A6"} opacity={0.85} />
      {[90, 260, 980, 1040, 330].map((x, i) => (
        <g key={i} transform={`translate(${x} ${1560 + (i % 3) * 90})`}>
          {[0, 90, 180, 270].map((r) => (
            <circle key={r} r={9} cx={Math.cos((r * Math.PI) / 180) * 10} cy={Math.sin((r * Math.PI) / 180) * 10} fill={["#FF7EB6", "#FFD54A", "#FFFFFF"][i % 3]} />
          ))}
          <circle r={7} fill="#FF9A1F" />
        </g>
      ))}
    </svg>
  );
};
