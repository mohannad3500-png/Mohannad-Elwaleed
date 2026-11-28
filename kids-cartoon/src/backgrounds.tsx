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
  if (kind === "street") return <Street frame={frame} />;
  if (kind === "home") return <Home />;
  if (kind === "bathroom") return <Bathroom />;
  if (kind === "bedroom") return <Bedroom frame={frame} />;
  if (kind === "bedroom2") return <DayBedroom />;
  if (kind === "beach") return <Beach frame={frame} />;
  if (kind === "clinic") return <Clinic />;
  if (kind === "kitchen") return <Kitchen />;
  if (kind === "car") return <CarInside frame={frame} />;
  if (kind === "classroom") return <Classroom />;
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

const Svg: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg viewBox="0 0 1080 1920" width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
    {children}
  </svg>
);

const Window: React.FC<{ x: number; y: number; w: number; h: number; sky: string; children?: React.ReactNode }> = ({ x, y, w, h, sky, children }) => (
  <g>
    <rect x={x - 14} y={y - 14} width={w + 28} height={h + 28} rx={18} fill="#FFFFFF" />
    <rect x={x} y={y} width={w} height={h} rx={8} fill={sky} />
    {children}
    <rect x={x + w / 2 - 6} y={y} width={12} height={h} fill="#FFFFFF" />
    <rect x={x} y={y + h / 2 - 6} width={w} height={12} fill="#FFFFFF" />
  </g>
);

const Street: React.FC<{ frame: number }> = ({ frame }) => {
  const drift = (base: number, speed: number) => ((base + frame * speed) % 1500) - 300;
  const buildings = [
    { x: -20, w: 260, h: 520, c: "#F6AE8B" },
    { x: 230, w: 220, h: 640, c: "#9FC5E8" },
    { x: 440, w: 240, h: 470, c: "#FFD580" },
    { x: 670, w: 230, h: 600, c: "#B4A7D6" },
    { x: 890, w: 220, h: 500, c: "#A8D8B9" },
  ];
  return (
    <Svg>
      <defs>
        <linearGradient id="sky-street" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#7CC8FF" />
          <stop offset="1" stopColor="#DDF3FF" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#sky-street)" />
      <circle cx={170} cy={250} r={100} fill="#FFD84D" />
      <Cloud x={drift(300, 0.5)} y={300} s={0.9} />
      <Cloud x={drift(1000, 0.35)} y={150} s={0.7} />
      {buildings.map((b, i) => (
        <g key={i}>
          <rect x={b.x} y={1270 - b.h} width={b.w} height={b.h} rx={10} fill={b.c} />
          {Array.from({ length: Math.floor((b.h - 120) / 130) }).map((_, r) =>
            [0, 1].map((col) => (
              <rect key={`${r}-${col}`} x={b.x + 40 + col * (b.w / 2 - 10)} y={1270 - b.h + 50 + r * 130} width={b.w / 2 - 70} height={80} rx={8} fill="#FFFBEA" opacity={0.85} />
            )),
          )}
        </g>
      ))}
      <rect x={0} y={1270} width={1080} height={70} fill="#D9D3C7" />
      <rect x={0} y={1340} width={1080} height={200} fill="#555B6E" />
      {[0, 1, 2, 3, 4, 5, 6].map((i) => (
        <rect key={i} x={300 + i * 70} y={1350} width={40} height={180} fill="#FFFFFF" opacity={0.9} />
      ))}
      <rect x={0} y={1436} width={1080} height={8} fill="#FFD54A" opacity={0.0} />
      <rect x={0} y={1540} width={1080} height={380} fill="#CFC8BB" />
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <rect key={i} x={i * 200} y={1540} width={4} height={380} fill="#BDB5A6" />
      ))}
      <rect x={0} y={1540} width={1080} height={14} fill="#B8B0A1" />
    </Svg>
  );
};

const Home: React.FC = () => (
  <Svg>
    <rect width={1080} height={1920} fill="#FFE8C7" />
    {Array.from({ length: 12 }).map((_, i) => (
      <rect key={i} x={i * 95} y={0} width={40} height={1500} fill="#FFDDB0" opacity={0.6} />
    ))}
    <Window x={120} y={480} w={360} h={420} sky="#9ED8FF">
      <circle cx={400} cy={560} r={40} fill="#FFD84D" />
    </Window>
    <rect x={640} y={520} width={300} height={220} rx={12} fill="#FFFFFF" />
    <rect x={660} y={540} width={260} height={180} rx={6} fill="#A8D8B9" />
    <path d="M660 720 L740 610 L800 680 L850 630 L920 720 Z" fill="#6CC05A" />
    <circle cx={870} cy={580} r={22} fill="#FFD84D" />
    <rect x={0} y={1500} width={1080} height={420} fill="#C98B5B" />
    {[0, 1, 2, 3, 4, 5].map((i) => (
      <rect key={i} x={0} y={1500 + i * 70} width={1080} height={4} fill="#A8703F" />
    ))}
    <rect x={0} y={1490} width={1080} height={20} fill="#B07A4F" />
    <g>
      <rect x={560} y={1180} width={480} height={200} rx={40} fill="#E8505B" />
      <rect x={540} y={1300} width={520} height={160} rx={30} fill="#F2727C" />
      <rect x={580} y={1450} width={30} height={60} fill="#7A4A2A" />
      <rect x={990} y={1450} width={30} height={60} fill="#7A4A2A" />
    </g>
    <g>
      <rect x={70} y={1060} width={14} height={440} fill="#6D6875" />
      <path d="M20 1060 L134 1060 L110 960 L44 960 Z" fill="#FFD166" />
      <ellipse cx={77} cy={1500} rx={60} ry={14} fill="#6D6875" />
    </g>
  </Svg>
);

const Bathroom: React.FC = () => (
  <Svg>
    <rect width={1080} height={1920} fill="#DFF3F7" />
    {Array.from({ length: 12 }).map((_, r) =>
      Array.from({ length: 9 }).map((__, c) => (
        <rect key={`${r}-${c}`} x={c * 122 + 4} y={700 + r * 122 + 4} width={114} height={114} rx={10} fill="#C4E8EF" />
      )),
    )}
    <rect x={330} y={300} width={420} height={480} rx={210} fill="#FFFFFF" />
    <rect x={350} y={320} width={380} height={440} rx={190} fill="#B9E4F0" />
    <path d="M420 400 Q470 360 520 420" stroke="#FFFFFF" strokeWidth={14} fill="none" strokeLinecap="round" opacity={0.7} />
    <rect x={300} y={1230} width={480} height={90} rx={30} fill="#FFFFFF" />
    <path d="M330 1320 L750 1320 Q740 1440 640 1460 L440 1460 Q340 1440 330 1320 Z" fill="#F4F7F8" />
    <rect x={505} y={1150} width={70} height={90} rx={12} fill="#AEB8C2" />
    <rect x={505} y={1150} width={140} height={34} rx={14} fill="#AEB8C2" />
    <rect x={60} y={860} width={14} height={300} fill="#AEB8C2" />
    <rect x={30} y={880} width={150} height={260} rx={20} fill="#FF9F80" />
    <rect x={30} y={960} width={150} height={18} fill="#FFFFFF" opacity={0.7} />
    <rect x={0} y={1600} width={1080} height={320} fill="#9BC9D4" />
    <rect x={850} y={1150} width={120} height={140} rx={30} fill="#FFD3E0" />
    <rect x={880} y={1110} width={60} height={50} rx={12} fill="#FF7EB6" />
  </Svg>
);

const Bedroom: React.FC<{ frame: number }> = ({ frame }) => (
  <Svg>
    <rect width={1080} height={1920} fill="#3B3A7A" />
    <Window x={330} y={360} w={420} h={460} sky="#1E1C4F">
      <circle cx={640} cy={460} r={60} fill="#FFF3B0" />
      <circle cx={665} cy={445} r={55} fill="#1E1C4F" />
      {[[400, 450], [480, 560], [560, 420], [420, 700], [690, 680], [600, 620]].map(([x, y], i) => (
        <circle key={i} cx={x} cy={y} r={5 + (Math.sin(frame / 8 + i) + 1) * 2} fill="#FFFFFF" />
      ))}
    </Window>
    <rect x={0} y={1500} width={1080} height={420} fill="#5B4B8A" />
    <ellipse cx={540} cy={1700} rx={360} ry={90} fill="#7A68B0" />
    <g>
      <rect x={640} y={1080} width={60} height={440} rx={20} fill="#C98B5B" />
      <rect x={640} y={1280} width={440} height={180} rx={20} fill="#FFFFFF" />
      <rect x={640} y={1320} width={440} height={170} rx={20} fill="#6FB1FC" />
      <rect x={720} y={1230} width={180} height={80} rx={40} fill="#FFFFFF" />
    </g>
    <g>
      <rect x={60} y={1260} width={180} height={240} rx={16} fill="#C98B5B" />
      <rect x={110} y={1170} width={80} height={100} rx={10} fill="#FFD166" opacity={0.9} />
      <circle cx={150} cy={1150} r={70} fill="#FFD166" opacity={0.18} />
    </g>
  </Svg>
);

const Beach: React.FC<{ frame: number }> = ({ frame }) => {
  const drift = (base: number, speed: number) => ((base + frame * speed) % 1500) - 300;
  const w = Math.sin(frame / 12) * 18;
  return (
    <Svg>
      <defs>
        <linearGradient id="sky-beach" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#5EC2FF" />
          <stop offset="1" stopColor="#D6F1FF" />
        </linearGradient>
      </defs>
      <rect width={1080} height={1920} fill="url(#sky-beach)" />
      <circle cx={850} cy={260} r={110} fill="#FFD84D" />
      <Cloud x={drift(200, 0.5)} y={300} s={0.9} />
      <Cloud x={drift(900, 0.35)} y={160} s={0.7} />
      <rect x={0} y={1080} width={1080} height={330} fill="#2FA4E7" />
      <rect x={0} y={1080} width={1080} height={20} fill="#1E8BCB" />
      <path d={`M0 ${1330 + w} Q270 ${1290 - w} 540 ${1330 + w} T1080 ${1330 + w} L1080 1420 L0 1420 Z`} fill="#7FD3F7" />
      <path d={`M0 ${1385 - w / 2} Q270 ${1360 + w / 2} 540 ${1385 - w / 2} T1080 ${1385 - w / 2}`} stroke="#FFFFFF" strokeWidth={14} fill="none" opacity={0.9} />
      <rect x={0} y={1400} width={1080} height={520} fill="#F6D7A0" />
      {[[120, 1600], [300, 1780], [880, 1640], [760, 1840], [520, 1700]].map(([x, y], i) => (
        <circle key={i} cx={x} cy={y} r={6} fill="#E3BC7A" />
      ))}
      <g transform="translate(900 1560)">
        <rect x={-6} y={-300} width={12} height={300} fill="#8A5A3B" />
        <path d="M-170 -290 Q0 -420 170 -290 Z" fill="#FF6B6B" />
        <path d="M-100 -300 Q0 -410 0 -300 M100 -300 Q0 -410 0 -300" fill="#FFFFFF" opacity={0.85} />
      </g>
      <g transform="translate(140 1620)">
        <path d="M-50 0 L50 0 L40 -70 L-40 -70 Z" fill="#FFB703" />
        <rect x={-54} y={-80} width={108} height={14} rx={6} fill="#FB8500" />
      </g>
    </Svg>
  );
};

const Clinic: React.FC = () => (
  <Svg>
    <rect width={1080} height={1920} fill="#E3F4F1" />
    <rect x={0} y={0} width={1080} height={180} fill="#C9EBE5" />
    <rect x={380} y={360} width={320} height={320} rx={24} fill="#FFFFFF" />
    <rect x={500} y={410} width={80} height={220} rx={12} fill="#2EC4B6" />
    <rect x={430} y={480} width={220} height={80} rx={12} fill="#2EC4B6" />
    <rect x={90} y={560} width={210} height={300} rx={14} fill="#FFFFFF" />
    {[0, 1, 2, 3, 4].map((i) => (
      <rect key={i} x={120} y={600 + i * 48} width={150 - (i % 2) * 40} height={18} rx={9} fill={i === 0 ? "#E8434F" : "#9FB3C8"} />
    ))}
    <rect x={800} y={700} width={190} height={420} rx={20} fill="#FFFFFF" />
    <rect x={820} y={730} width={150} height={160} rx={10} fill="#BEE9E8" />
    <rect x={820} y={910} width={150} height={190} rx={10} fill="#BEE9E8" />
    <rect x={0} y={1500} width={1080} height={420} fill="#B8DED8" />
    {[0, 1, 2, 3, 4, 5, 6].map((i) => (
      <rect key={i} x={i * 160} y={1500} width={4} height={420} fill="#A3CEC7" />
    ))}
    <g>
      <rect x={60} y={1300} width={420} height={70} rx={20} fill="#6FB1FC" />
      <rect x={60} y={1360} width={420} height={40} rx={10} fill="#4A90E2" />
      <rect x={90} y={1400} width={20} height={100} fill="#8D99AE" />
      <rect x={430} y={1400} width={20} height={100} fill="#8D99AE" />
    </g>
  </Svg>
);

const Kitchen: React.FC = () => (
  <Svg>
    <rect width={1080} height={1920} fill="#FFF1D6" />
    {Array.from({ length: 6 }).map((_, r) =>
      Array.from({ length: 9 }).map((__, c) => (
        <rect key={`${r}-${c}`} x={c * 122 + 4} y={820 + r * 70 + 4} width={114} height={62} rx={8} fill={(r + c) % 2 ? "#FFE3B3" : "#FFFFFF"} />
      )),
    )}
    <rect x={40} y={260} width={1000} height={300} rx={20} fill="#F4A261" />
    {[0, 1, 2, 3].map((i) => (
      <g key={i}>
        <rect x={70 + i * 245} y={290} width={215} height={240} rx={14} fill="#F7B983" />
        <circle cx={70 + i * 245 + 190} cy={410} r={10} fill="#8A5A3B" />
      </g>
    ))}
    <Window x={380} y={620} w={320} h={160} sky="#9ED8FF" />
    <rect x={0} y={1240} width={1080} height={60} fill="#E9C46A" />
    <rect x={0} y={1290} width={1080} height={220} fill="#E76F51" />
    {[0, 1, 2, 3].map((i) => (
      <rect key={i} x={30 + i * 265} y={1320} width={235} height={160} rx={12} fill="#F08A6E" />
    ))}
    <rect x={0} y={1500} width={1080} height={420} fill="#D9A066" />
    {[0, 1, 2, 3, 4].map((i) => (
      <rect key={i} x={0} y={1500 + i * 84} width={1080} height={4} fill="#B98550" />
    ))}
    <g transform="translate(820 1180)">
      <rect x={-50} y={0} width={100} height={60} rx={14} fill="#6C757D" />
      <rect x={40} y={14} width={60} height={12} rx={6} fill="#495057" />
      <path d="M-20 -10 Q-30 -40 -10 -60 M10 -10 Q0 -40 20 -60" stroke="#FFFFFF" strokeWidth={6} fill="none" opacity={0.6} />
    </g>
  </Svg>
);

const DayBedroom: React.FC = () => (
  <Svg>
    <rect width={1080} height={1920} fill="#CDE7FF" />
    {Array.from({ length: 14 }).map((_, i) => (
      <circle key={i} cx={(i * 173) % 1080} cy={120 + ((i * 97) % 1200)} r={10} fill="#FFFFFF" opacity={0.6} />
    ))}
    <Window x={330} y={360} w={420} h={420} sky="#8FD3FF">
      <circle cx={660} cy={450} r={50} fill="#FFD84D" />
    </Window>
    <rect x={0} y={1500} width={1080} height={420} fill="#F2B880" />
    <ellipse cx={540} cy={1720} rx={380} ry={100} fill="#FFDDA1" />
    <g>
      <rect x={640} y={1080} width={60} height={440} rx={20} fill="#C98B5B" />
      <rect x={640} y={1280} width={440} height={180} rx={20} fill="#FFFFFF" />
      <rect x={640} y={1320} width={440} height={170} rx={20} fill="#FF9EBB" />
      <rect x={720} y={1230} width={180} height={80} rx={40} fill="#FFFFFF" />
    </g>
    <g>
      <rect x={40} y={1180} width={260} height={320} rx={16} fill="#8ECAE6" />
      {[0, 1, 2].map((i) => (
        <rect key={i} x={60} y={1200 + i * 100} width={220} height={80} rx={10} fill="#BDE0FE" />
      ))}
    </g>
  </Svg>
);

const CarInside: React.FC<{ frame: number }> = ({ frame }) => {
  const off = (frame * 9) % 600;
  return (
    <Svg>
      <rect width={1080} height={1920} fill="#46516B" />
      <rect x={60} y={360} width={960} height={620} rx={90} fill="#2E3648" />
      <defs>
        <clipPath id="carwin"><rect x={100} y={400} width={880} height={540} rx={70} /></clipPath>
      </defs>
      <g clipPath="url(#carwin)">
        <rect x={100} y={400} width={880} height={540} fill="#8ED1FC" />
        <circle cx={820} cy={500} r={60} fill="#FFD84D" />
        <rect x={100} y={800} width={880} height={140} fill="#6CC05A" />
        {[0, 1, 2, 3].map((i) => {
          const x = 1100 - ((off + i * 300) % 1200);
          return (
            <g key={i} transform={`translate(${x} 820)`}>
              <rect x={-12} y={-90} width={24} height={100} fill="#8A5A3B" />
              <circle cx={0} cy={-130} r={70} fill="#2F8C45" />
            </g>
          );
        })}
      </g>
      <rect x={530} y={400} width={20} height={540} fill="#2E3648" />
      <rect x={0} y={1000} width={1080} height={920} fill="#5C677D" />
      <path d="M300 1060 Q540 1000 780 1060 L820 1700 L260 1700 Z" fill="#E76F51" />
      <path d="M330 1100 Q540 1050 750 1100 L770 1640 L310 1640 Z" fill="#F4A261" />
      <rect x={250} y={1640} width={580} height={120} rx={30} fill="#E76F51" />
      <rect x={0} y={1760} width={1080} height={160} fill="#3E4A61" />
    </Svg>
  );
};

const Classroom: React.FC = () => (
  <Svg>
    <rect width={1080} height={1920} fill="#FFF4D6" />
    <rect x={120} y={360} width={840} height={420} rx={20} fill="#2F6B4F" stroke="#C98B5B" strokeWidth={24} />
    <path d="M200 470 Q260 430 320 470 T440 470" stroke="#FFFFFF" strokeWidth={8} fill="none" opacity={0.8} />
    <circle cx={720} cy={520} r={50} stroke="#FFFFFF" strokeWidth={8} fill="none" opacity={0.8} />
    <path d="M560 640 L620 560 L680 640 Z" stroke="#FFFFFF" strokeWidth={8} fill="none" opacity={0.8} />
    {["#E63946", "#FFB703", "#2A9D8F", "#4A8FE7", "#9B5DE5", "#FF7EB6", "#F77F00"].map((c, i) => (
      <path key={i} d={`M${60 + i * 140} 220 L${130 + i * 140} 220 L${95 + i * 140} 290 Z`} fill={c} />
    ))}
    <path d="M40 220 L1040 220" stroke="#8A5A3B" strokeWidth={6} />
    <rect x={0} y={1500} width={1080} height={420} fill="#A8DADC" />
    {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={i * 220} y={1500} width={4} height={420} fill="#8FC1C4" />)}
    {[[60, 1250], [760, 1250]].map(([x, y], i) => (
      <g key={i}>
        <rect x={x} y={y} width={260} height={40} rx={8} fill="#E9C46A" />
        <rect x={x + 20} y={y + 40} width={16} height={210} fill="#C98B5B" />
        <rect x={x + 224} y={y + 40} width={16} height={210} fill="#C98B5B" />
      </g>
    ))}
    <rect x={840} y={900} width={160} height={200} rx={12} fill="#FFFFFF" />
    <circle cx={920} cy={960} r={30} fill="#FFB703" />
    <path d="M860 1080 L900 1020 L940 1060 L970 1030 L990 1080 Z" fill="#2A9D8F" />
  </Svg>
);
