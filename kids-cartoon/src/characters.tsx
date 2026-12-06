import { useCurrentFrame } from "remotion";

export type Mood = "happy" | "sad" | "surprised" | "thinking" | "brave";

type BearLook = { fur: string; belly: string; size: number; hat?: boolean; flower?: boolean; scarf?: string; bow?: boolean; cap?: boolean; coat?: boolean; glasses?: boolean; bun?: boolean };

export const BEARS: Record<string, BearLook> = {
  poko: { fur: "#4A8FE7", belly: "#BFD9FF", size: 1, scarf: "#FFC53D" },
  mama: { fur: "#3569B8", belly: "#B5CCF2", size: 1.32, flower: true },
  rosa: { fur: "#B77B4E", belly: "#F1D3B3", size: 1.28, hat: true },
  lulu: { fur: "#F78FBF", belly: "#FFD9EA", size: 0.95, bow: true },
  stranger: { fur: "#8E9AAF", belly: "#D9DEE7", size: 1.3, cap: true },
  bobo: { fur: "#5DBB63", belly: "#CDEFC4", size: 1.0, scarf: "#FF8C42" },
  doc: { fur: "#E9A58C", belly: "#FCE3D6", size: 1.28, coat: true },
  grandma: { fur: "#CFC6DE", belly: "#F3EEF8", size: 1.2, glasses: true, bun: true, scarf: "#B5838D" },
  baby: { fur: "#8DBDF7", belly: "#DCEBFF", size: 0.6 },
  grandpa: { fur: "#A68A64", belly: "#EDE0D4", size: 1.25, glasses: true, scarf: "#6D597A" },
  kai: { fur: "#2EC4B6", belly: "#CBF3F0", size: 0.95, scarf: "#FF9F1C" },
  teacher: { fur: "#F4A259", belly: "#FFE3C2", size: 1.25, glasses: true, flower: true },
  nina: { fur: "#9B7BE8", belly: "#E6DCFF", size: 0.9, scarf: "#FF6B9A" },
};

const blinkScale = (frame: number, seed: number) => {
  const cycle = (frame + seed * 37) % 110;
  return cycle >= 104 ? 0.12 : 1;
};

const Mouth: React.FC<{ mood: Mood; talking: boolean; frame: number }> = ({ mood, talking, frame }) => {
  if (talking) {
    const open = 4 + Math.abs(Math.sin(frame * 0.55)) * 12;
    return <ellipse cx={100} cy={112} rx={11} ry={open} fill="#5A1F2B" />;
  }
  switch (mood) {
    case "sad":
      return <path d="M86 118 Q100 106 114 118" stroke="#3A2230" strokeWidth={5} fill="none" strokeLinecap="round" />;
    case "surprised":
      return <ellipse cx={100} cy={114} rx={8} ry={10} fill="#5A1F2B" />;
    case "thinking":
      return <path d="M90 114 L110 111" stroke="#3A2230" strokeWidth={5} strokeLinecap="round" />;
    case "brave":
      return <path d="M86 110 Q100 120 114 110" stroke="#3A2230" strokeWidth={5} fill="none" strokeLinecap="round" />;
    default:
      return <path d="M84 108 Q100 128 116 108 Z" fill="#5A1F2B" />;
  }
};

export const Bear: React.FC<{
  who: string;
  mood?: Mood;
  walking?: boolean;
  waving?: boolean;
  talking?: boolean;
  seed?: number;
  sunHat?: boolean;
  helmet?: boolean;
}> = ({ who, mood = "happy", walking, waving, talking = false, seed = 0, sunHat = false, helmet = false }) => {
  const frame = useCurrentFrame();
  const look = BEARS[who];
  const step = walking ? Math.sin(frame * 0.45) : 0;
  const wave = waving ? -40 + Math.sin(frame * 0.35) * 30 : 0;
  const blink = blinkScale(frame, seed);
  const lookUp = mood === "thinking" ? -6 : 0;
  const brow = mood === "sad" ? "M68 70 L88 62 M132 70 L112 62" : mood === "brave" ? "M70 64 L88 68 M130 64 L112 68" : null;

  return (
    <svg viewBox="0 0 200 260" width={260 * look.size} height={338 * look.size} style={{ overflow: "visible" }}>
      {/* legs */}
      <ellipse cx={78} cy={238 + step * 6} rx={22} ry={18} fill={look.fur} />
      <ellipse cx={122} cy={238 - step * 6} rx={22} ry={18} fill={look.fur} />
      {/* body */}
      <ellipse cx={100} cy={190} rx={62} ry={58} fill={look.fur} />
      <ellipse cx={100} cy={198} rx={40} ry={40} fill={look.belly} />
      {/* arms */}
      <g transform={`rotate(${-step * 18} 48 170)`}>
        <ellipse cx={42} cy={192} rx={16} ry={30} fill={look.fur} />
      </g>
      <g transform={`rotate(${waving ? wave : step * 18} 152 170)`}>
        <ellipse cx={158} cy={192} rx={16} ry={30} fill={look.fur} />
      </g>
      {look.coat && (
        <g>
          <path d="M40 150 Q100 130 160 150 L168 244 L112 244 L100 180 L88 244 L32 244 Z" fill="#FFFFFF" />
          <path d="M100 150 L100 244" stroke="#DDE3EA" strokeWidth={4} />
          <path d="M74 150 Q70 196 92 206 M126 150 Q132 196 110 206" stroke="#4A5568" strokeWidth={5} fill="none" />
          <circle cx={101} cy={210} r={9} fill="#A0AEC0" />
          <rect x={118} y={176} width={26} height={8} rx={3} fill="#E8434F" />
          <rect x={127} y={167} width={8} height={26} rx={3} fill="#E8434F" />
        </g>
      )}
      {look.scarf && <path d="M58 140 Q100 162 142 140 L140 156 Q100 176 60 156 Z" fill={look.scarf} />}
      {/* head */}
      <circle cx={52} cy={42} r={22} fill={look.fur} />
      <circle cx={148} cy={42} r={22} fill={look.fur} />
      <circle cx={52} cy={42} r={11} fill={look.belly} />
      <circle cx={148} cy={42} r={11} fill={look.belly} />
      <circle cx={100} cy={88} r={62} fill={look.fur} />
      <ellipse cx={100} cy={108} rx={30} ry={24} fill={look.belly} />
      <ellipse cx={100} cy={96} rx={10} ry={7} fill="#2B1B2E" />
      {/* eyes */}
      <g transform={`translate(0 ${lookUp})`}>
        <g transform={`translate(78 76) scale(1 ${blink})`}>
          <circle r={9} fill="#2B1B2E" />
          <circle cx={3} cy={-3} r={3} fill="white" />
        </g>
        <g transform={`translate(122 76) scale(1 ${blink})`}>
          <circle r={9} fill="#2B1B2E" />
          <circle cx={3} cy={-3} r={3} fill="white" />
        </g>
      </g>
      {brow && <path d={brow} stroke="#2B1B2E" strokeWidth={4} strokeLinecap="round" />}
      <circle cx={64} cy={104} r={8} fill="#FF8FA3" opacity={0.55} />
      <circle cx={136} cy={104} r={8} fill="#FF8FA3" opacity={0.55} />
      <Mouth mood={mood} talking={talking} frame={frame} />
      {mood === "sad" && (
        <ellipse cx={70} cy={92 + ((frame % 40) / 40) * 30} rx={5} ry={8} fill="#7CC7FF" opacity={1 - (frame % 40) / 40} />
      )}
      {look.flower && (
        <g transform="translate(140 34)">
          {[0, 72, 144, 216, 288].map((r) => (
            <ellipse key={r} rx={8} ry={14} transform={`rotate(${r}) translate(0 -10)`} fill="#FF7EB6" />
          ))}
          <circle r={7} fill="#FFD54A" />
        </g>
      )}
      {look.glasses && (
        <g fill="none" stroke="#5A4A6B" strokeWidth={4}>
          <circle cx={78} cy={78} r={16} />
          <circle cx={122} cy={78} r={16} />
          <path d="M94 78 L106 78" />
        </g>
      )}
      {look.bun && <circle cx={100} cy={22} r={22} fill="#E8E3F0" />}
      {look.bow && (
        <g transform="translate(150 30)">
          <path d="M0 0 L-26 -16 L-26 16 Z M0 0 L26 -16 L26 16 Z" fill="#FF4F9A" />
          <circle r={8} fill="#FF7EB6" />
        </g>
      )}
      {look.cap && (
        <g>
          <path d="M48 44 Q52 -4 100 -6 Q148 -4 152 44 Z" fill="#5C677D" />
          <path d="M140 40 Q190 40 196 52 L140 52 Z" fill="#3E4A61" />
        </g>
      )}
      {helmet && (
        <g>
          <path d="M40 60 Q40 -6 100 -8 Q160 -6 160 60 Z" fill="#E63946" />
          <path d="M60 14 L70 52 M100 4 L100 50 M140 14 L130 52" stroke="#FFFFFF" strokeWidth={7} strokeLinecap="round" />
          <rect x={36} y={52} width={128} height={12} rx={6} fill="#B71C1C" />
          <path d="M46 64 Q60 120 86 124 M154 64 Q140 120 114 124" stroke="#2B2D42" strokeWidth={4} fill="none" />
        </g>
      )}
      {sunHat && (
        <g>
          <ellipse cx={100} cy={34} rx={92} ry={18} fill="#F4C95D" />
          <path d="M54 34 Q58 -14 100 -16 Q142 -14 146 34 Z" fill="#FFDE7A" />
          <rect x={56} y={20} width={88} height={10} fill="#E8505B" />
        </g>
      )}
      {look.hat && (
        <g>
          <ellipse cx={100} cy={36} rx={78} ry={14} fill="#2F7D4A" />
          <path d="M58 36 Q62 -8 100 -10 Q138 -8 142 36 Z" fill="#3D9A5C" />
          <rect x={60} y={24} width={80} height={10} fill="#245F38" />
          <circle cx={100} cy={10} r={9} fill="#FFD54A" />
        </g>
      )}
    </svg>
  );
};

export const Bird: React.FC<{ talking?: boolean }> = ({ talking = false }) => {
  const frame = useCurrentFrame();
  const flap = Math.sin(frame * 0.7) * 28;
  const blink = blinkScale(frame, 3);
  const beakOpen = talking ? 3 + Math.abs(Math.sin(frame * 0.6)) * 9 : 2;
  return (
    <svg viewBox="0 0 160 140" width={200} height={175} style={{ overflow: "visible" }}>
      <g transform={`rotate(${-flap} 70 70)`}>
        <ellipse cx={42} cy={58} rx={34} ry={16} fill="#FFB020" />
      </g>
      <ellipse cx={80} cy={78} rx={46} ry={40} fill="#FFD23F" />
      <ellipse cx={86} cy={92} rx={26} ry={20} fill="#FFF1B8" />
      <g transform={`rotate(${flap} 90 70)`}>
        <ellipse cx={116} cy={62} rx={30} ry={14} fill="#FFB020" />
      </g>
      <path d="M62 38 Q70 18 80 36 Q86 16 94 38" fill="#FF7A45" />
      <g transform={`translate(96 66) scale(1 ${blink})`}>
        <circle r={8} fill="#2B1B2E" />
        <circle cx={2.5} cy={-2.5} r={2.5} fill="white" />
      </g>
      <path d={`M118 74 L140 ${80 - beakOpen / 2} L118 ${80}`} fill="#FF8C1A" />
      <path d={`M118 ${82} L138 ${82 + beakOpen / 2} L118 ${88 + beakOpen / 3}`} fill="#E06A00" />
      <circle cx={112} cy={86} r={6} fill="#FF8FA3" opacity={0.6} />
    </svg>
  );
};

export const Kitten: React.FC<{ mood?: Mood }> = ({ mood = "happy" }) => {
  const frame = useCurrentFrame();
  const tail = Math.sin(frame / 8) * 16;
  const blink = blinkScale(frame, 5);
  return (
    <svg viewBox="0 0 200 180" width={220} height={198} style={{ overflow: "visible" }}>
      <g transform={`rotate(${tail} 160 140)`}>
        <path d="M160 140 Q200 110 186 60" stroke="#F4A259" strokeWidth={16} fill="none" strokeLinecap="round" />
      </g>
      <ellipse cx={110} cy={140} rx={58} ry={36} fill="#F4A259" />
      <ellipse cx={80} cy={170} rx={12} ry={9} fill="#F4A259" />
      <ellipse cx={130} cy={170} rx={12} ry={9} fill="#F4A259" />
      <circle cx={76} cy={86} r={48} fill="#F4A259" />
      <path d="M38 66 L40 18 L74 46 Z" fill="#F4A259" />
      <path d="M114 66 L112 18 L80 46 Z" fill="#F4A259" />
      <path d="M46 56 L47 32 L64 46 Z" fill="#FFC8DD" />
      <path d="M106 56 L105 32 L88 46 Z" fill="#FFC8DD" />
      <path d="M60 52 L64 66 M76 48 L76 64 M92 52 L88 66" stroke="#E07A2F" strokeWidth={5} strokeLinecap="round" />
      <g transform={`translate(58 86) scale(1 ${blink})`}><ellipse rx={8} ry={10} fill="#2B1B2E" /><circle cx={2} cy={-3} r={3} fill="white" /></g>
      <g transform={`translate(94 86) scale(1 ${blink})`}><ellipse rx={8} ry={10} fill="#2B1B2E" /><circle cx={2} cy={-3} r={3} fill="white" /></g>
      <path d="M72 102 L80 102 L76 107 Z" fill="#FF7EB6" />
      {mood === "surprised" ? <ellipse cx={76} cy={116} rx={5} ry={6} fill="#5A1F2B" /> : <path d="M68 110 Q76 118 84 110" stroke="#5A1F2B" strokeWidth={3} fill="none" />}
      <path d="M40 100 L14 94 M40 106 L14 110 M112 100 L138 94 M112 106 L138 110" stroke="#7A4A2A" strokeWidth={2} />
    </svg>
  );
};
