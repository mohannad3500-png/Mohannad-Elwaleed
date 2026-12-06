import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import type { Word } from "./Subtitles";

type IconsProp = { kind: "icons"; items: { icon: string; word: string }[] };

const Pop: React.FC<{ at: number; x: number; y: number; children: React.ReactNode }> = ({ at, x, y, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - at, fps, config: { damping: 11, stiffness: 160 } });
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%, -50%) scale(${s})` }}>{children}</div>
  );
};

const norm = (w: string) => w.toLowerCase().replace(/[^a-z0-9']/g, "");

const wordFrame = (words: Word[], target: string, sceneStart: number, fps: number, fallback: number) => {
  const t = norm(target);
  const w = words.find((x) => norm(x.w).startsWith(t));
  return w ? Math.round((w.s - sceneStart) * fps) : fallback;
};

// ---------- Icon library: simple pictures in a colored circle, no text ----------
const Badge: React.FC<{ bg: string; children: React.ReactNode }> = ({ bg, children }) => (
  <svg viewBox="-60 -60 120 120" width={190} height={190}>
    <circle r={58} fill={bg} stroke="white" strokeWidth={6} />
    {children}
  </svg>
);

const HAND = "M-18 30 L-18 -10 Q-18 -18 -11 -18 Q-4 -18 -4 -10 L-4 -28 Q-4 -36 3 -36 Q10 -36 10 -28 L10 -24 Q10 -31 17 -31 Q24 -31 24 -24 L24 10 Q24 32 4 34 L-6 34 Q-14 34 -18 30 Z";

export const ICONS: Record<string, React.ReactNode> = {
  stopHand: (
    <svg viewBox="-60 -60 120 120" width={190} height={190}>
      <polygon points="-25,-58 25,-58 58,-25 58,25 25,58 -25,58 -58,25 -58,-25" fill="#E8434F" stroke="white" strokeWidth={6} />
      <path d={HAND} fill="white" />
    </svg>
  ),
  helperHat: (
    <Badge bg="#3D9A5C">
      <ellipse cx={0} cy={10} rx={44} ry={10} fill="#245F38" />
      <path d="M-26 10 Q-24 -30 0 -32 Q24 -30 26 10 Z" fill="#7BD389" />
      <circle cx={0} cy={-14} r={7} fill="#FFD54A" />
    </Badge>
  ),
  speech: (
    <Badge bg="#4A8FE7">
      <path d="M-30 -22 Q-30 -32 -20 -32 L22 -32 Q32 -32 32 -22 L32 6 Q32 16 22 16 L-4 16 L-18 30 L-16 16 L-20 16 Q-30 16 -30 6 Z" fill="white" />
      <circle cx={-12} cy={-8} r={5} fill="#4A8FE7" />
      <circle cx={2} cy={-8} r={5} fill="#4A8FE7" />
      <circle cx={16} cy={-8} r={5} fill="#4A8FE7" />
    </Badge>
  ),
  eyes: (
    <Badge bg="#7B61FF">
      <ellipse cx={-20} cy={0} rx={18} ry={24} fill="white" />
      <ellipse cx={20} cy={0} rx={18} ry={24} fill="white" />
      <circle cx={-14} cy={2} r={9} fill="#2B1B2E" />
      <circle cx={26} cy={2} r={9} fill="#2B1B2E" />
    </Badge>
  ),
  hand: (
    <Badge bg="#FF9F43">
      <path d={HAND} fill="white" transform="translate(-14 0) rotate(-12)" />
      <path d={HAND} fill="#FFE0B8" transform="translate(16 6) rotate(14) scale(0.8)" />
    </Badge>
  ),
  go: (
    <Badge bg="#2EB872">
      <circle cx={4} cy={-30} r={10} fill="white" />
      <path d="M2 -18 L-8 8 L-22 30 M-4 0 L14 10 L20 30 M-4 -12 L-22 -2 M2 -14 L20 -6" stroke="white" strokeWidth={9} strokeLinecap="round" fill="none" />
    </Badge>
  ),
  water: (
    <Badge bg="#3FA9F5">
      <path d="M0 -36 Q30 4 22 18 Q14 36 0 36 Q-14 36 -22 18 Q-30 4 0 -36 Z" fill="white" />
    </Badge>
  ),
  soap: (
    <Badge bg="#FF7EB6">
      <rect x={-30} y={-6} width={60} height={34} rx={12} fill="white" />
      <circle cx={-14} cy={-20} r={10} fill="white" opacity={0.85} />
      <circle cx={10} cy={-28} r={7} fill="white" opacity={0.85} />
      <circle cx={24} cy={-16} r={5} fill="white" opacity={0.85} />
    </Badge>
  ),
  music: (
    <Badge bg="#9B5DE5">
      <path d="M-10 24 L-10 -26 L26 -34 L26 16" stroke="white" strokeWidth={8} fill="none" />
      <ellipse cx={-18} cy={24} rx={12} ry={9} fill="white" />
      <ellipse cx={18} cy={16} rx={12} ry={9} fill="white" />
    </Badge>
  ),
  towel: (
    <Badge bg="#F4A261">
      <rect x={-26} y={-34} width={52} height={68} rx={8} fill="white" />
      <rect x={-26} y={12} width={52} height={10} fill="#F4A261" opacity={0.5} />
    </Badge>
  ),
  heart: (
    <Badge bg="#FF5C8A">
      <path d="M0 30 L-28 4 Q-40 -12 -24 -24 Q-10 -32 0 -16 Q10 -32 24 -24 Q40 -12 28 4 Z" fill="white" />
    </Badge>
  ),
  share: (
    <Badge bg="#00B4D8">
      <circle cx={0} cy={0} r={18} fill="#E63946" />
      <path d="M-40 -6 Q-30 -34 -4 -36 M40 6 Q30 34 4 36" stroke="white" strokeWidth={7} fill="none" strokeLinecap="round" />
      <path d="M-10 -44 L-2 -36 L-12 -28 M10 44 L2 36 L12 28" stroke="white" strokeWidth={7} fill="none" strokeLinecap="round" />
    </Badge>
  ),
  toothbrush: (
    <Badge bg="#48CAE4">
      <rect x={-36} y={-6} width={72} height={12} rx={6} fill="white" transform="rotate(-30)" />
      <rect x={10} y={-26} width={26} height={16} rx={4} fill="#FFFFFF" transform="rotate(-30)" />
      <path d="M14 -24 L14 -36 M22 -24 L22 -36 M30 -24 L30 -36" stroke="#FF7EB6" strokeWidth={4} transform="rotate(-30)" />
    </Badge>
  ),
  sun: (
    <Badge bg="#FFB703">
      <circle r={18} fill="white" />
      {[0, 45, 90, 135, 180, 225, 270, 315].map((r) => (
        <rect key={r} x={-3} y={-40} width={6} height={12} rx={3} fill="white" transform={`rotate(${r})`} />
      ))}
    </Badge>
  ),
  moon: (
    <Badge bg="#3B3A7A">
      <circle r={28} fill="#FFF3B0" />
      <circle cx={14} cy={-8} r={26} fill="#3B3A7A" />
    </Badge>
  ),
  door: (
    <Badge bg="#E76F51">
      <rect x={-22} y={-36} width={44} height={70} rx={4} fill="white" />
      <circle cx={12} cy={2} r={4} fill="#E76F51" />
    </Badge>
  ),
  down: (
    <Badge bg="#6C757D">
      <path d="M0 -34 L0 26 M-22 6 L0 30 L22 6" stroke="white" strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    </Badge>
  ),
  tree: (
    <Badge bg="#2A9D8F">
      <rect x={-6} y={4} width={12} height={32} fill="#8A5A3B" />
      <circle cx={0} cy={-12} r={26} fill="white" />
    </Badge>
  ),
  phone: (
    <Badge bg="#E63946">
      <path d="M-26 -30 Q-34 -22 -26 -6 Q-10 22 14 32 Q28 36 32 26 L22 14 Q16 10 10 16 Q-6 8 -14 -10 Q-8 -16 -12 -22 Z" fill="white" />
    </Badge>
  ),
  waterBottle: (
    <Badge bg="#3FA9F5">
      <rect x={-16} y={-24} width={32} height={60} rx={10} fill="white" />
      <rect x={-10} y={-36} width={20} height={14} rx={4} fill="white" />
      <rect x={-16} y={2} width={32} height={20} fill="#9ADCF7" />
    </Badge>
  ),
  sunHat: (
    <Badge bg="#F4C95D">
      <ellipse cx={0} cy={10} rx={44} ry={12} fill="white" />
      <path d="M-24 10 Q-22 -28 0 -30 Q22 -28 24 10 Z" fill="white" />
      <rect x={-24} y={-2} width={48} height={8} fill="#E8505B" />
    </Badge>
  ),
  flower: (
    <Badge bg="#FF8FB1">
      {[0, 72, 144, 216, 288].map((r) => (
        <ellipse key={r} rx={11} ry={20} transform={`rotate(${r}) translate(0 -16)`} fill="white" />
      ))}
      <circle r={11} fill="#FFD54A" />
    </Badge>
  ),
  candle: (
    <Badge bg="#F77F00">
      <rect x={-12} y={-6} width={24} height={40} rx={4} fill="white" />
      <path d="M0 -36 Q12 -20 0 -10 Q-12 -20 0 -36 Z" fill="#FFE066" />
    </Badge>
  ),
  floats: (
    <Badge bg="#FB8500">
      <rect x={-34} y={-20} width={28} height={40} rx={12} fill="white" />
      <rect x={6} y={-20} width={28} height={40} rx={12} fill="white" />
      <rect x={-34} y={-4} width={28} height={8} fill="#FFB703" />
      <rect x={6} y={-4} width={28} height={8} fill="#FFB703" />
    </Badge>
  ),
  ear: (
    <Badge bg="#C77DFF">
      <path d="M-6 -30 Q24 -32 24 0 Q24 18 8 24 Q0 36 -12 30" stroke="white" strokeWidth={10} fill="none" strokeLinecap="round" />
      <path d="M-2 -10 Q10 -10 8 4" stroke="white" strokeWidth={7} fill="none" strokeLinecap="round" />
    </Badge>
  ),
  doctor: (
    <Badge bg="#2EC4B6">
      <path d="M-24 -30 L-24 -4 Q-24 14 0 14 Q24 14 24 -4 L24 -30" stroke="white" strokeWidth={7} fill="none" strokeLinecap="round" />
      <path d="M0 14 L0 26 Q0 34 12 34" stroke="white" strokeWidth={7} fill="none" strokeLinecap="round" />
      <circle cx={20} cy={30} r={9} fill="white" />
    </Badge>
  ),
  please: (
    <Badge bg="#FFB4A2">
      <path d="M-4 34 L-4 -10 Q-4 -34 -18 -36 Q-26 -36 -26 -24 L-22 10 Q-24 28 -4 34 Z" fill="white" />
      <path d="M4 34 L4 -10 Q4 -34 18 -36 Q26 -36 26 -24 L22 10 Q24 28 4 34 Z" fill="white" />
    </Badge>
  ),
  carrot: (
    <Badge bg="#FB8500">
      <path d="M-6 -16 L18 -16 L4 36 Z" fill="white" />
      <path d="M2 -16 L-8 -36 M6 -16 L8 -38 M10 -16 L22 -34" stroke="#2A9D8F" strokeWidth={6} strokeLinecap="round" />
    </Badge>
  ),
  broccoli: (
    <Badge bg="#2A9D8F">
      <rect x={-8} y={0} width={16} height={34} rx={6} fill="white" />
      <circle cx={-16} cy={-8} r={16} fill="white" />
      <circle cx={16} cy={-8} r={16} fill="white" />
      <circle cx={0} cy={-22} r={18} fill="white" />
    </Badge>
  ),
  star: (
    <Badge bg="#FFB703">
      <path d="M0 -36 L10 -12 L36 -12 L16 4 L24 30 L0 14 L-24 30 L-16 4 L-36 -12 L-10 -12 Z" fill="white" />
    </Badge>
  ),
  toyBox: (
    <Badge bg="#E76F51">
      <rect x={-34} y={-4} width={68} height={38} rx={6} fill="white" />
      <circle cx={-14} cy={-14} r={12} fill="#FFE066" />
      <rect x={4} y={-28} width={22} height={22} rx={4} fill="#8ECAE6" />
    </Badge>
  ),
  house: (
    <Badge bg="#4A8FE7">
      <path d="M-34 0 L0 -32 L34 0 Z" fill="white" />
      <rect x={-24} y={-2} width={48} height={36} fill="white" />
      <rect x={-8} y={12} width={16} height={22} fill="#4A8FE7" />
    </Badge>
  ),
  window: (
    <Badge bg="#6C757D">
      <rect x={-30} y={-30} width={60} height={60} rx={6} fill="white" />
      <path d="M0 -30 L0 30 M-30 0 L30 0" stroke="#6C757D" strokeWidth={6} />
      <path d="M-44 -44 L44 44" stroke="#E8434F" strokeWidth={9} strokeLinecap="round" />
    </Badge>
  ),
  wave: (
    <Badge bg="#FFB703">
      <path d={HAND} fill="white" transform="rotate(-18)" />
      <path d="M34 -30 Q44 -18 36 -6 M42 -40 Q58 -20 44 0" stroke="white" strokeWidth={5} fill="none" strokeLinecap="round" />
    </Badge>
  ),
  friends: (
    <Badge bg="#9B5DE5">
      <circle cx={-18} cy={-8} r={16} fill="white" />
      <circle cx={18} cy={-8} r={16} fill="white" />
      <path d="M-40 34 Q-18 6 4 34 Z M-4 34 Q18 6 40 34 Z" fill="white" />
    </Badge>
  ),
  helmet: (
    <Badge bg="#E63946">
      <path d="M-34 10 Q-34 -32 0 -34 Q34 -32 34 10 Z" fill="white" />
      <rect x={-38} y={6} width={76} height={10} rx={5} fill="white" />
      <path d="M-14 -28 L-10 4 M14 -28 L10 4" stroke="#E63946" strokeWidth={5} />
    </Badge>
  ),
  bikeIcon: (
    <Badge bg="#4A8FE7">
      <circle cx={-22} cy={14} r={16} stroke="white" strokeWidth={6} fill="none" />
      <circle cx={22} cy={14} r={16} stroke="white" strokeWidth={6} fill="none" />
      <path d="M-22 14 L-4 -12 L14 -12 L22 14 M-4 -12 L4 14 L-22 14 M10 -22 L20 -22" stroke="white" strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    </Badge>
  ),
  recycle: (
    <Badge bg="#2EB872">
      {[0, 120, 240].map((r) => (
        <g key={r} transform={`rotate(${r})`}>
          <path d="M-8 -30 L14 -30 L22 -14" stroke="white" strokeWidth={8} fill="none" strokeLinecap="round" />
          <path d="M14 -20 L26 -10 L28 -24 Z" fill="white" />
        </g>
      ))}
    </Badge>
  ),
  bin: (
    <Badge bg="#3A86FF">
      <rect x={-22} y={-18} width={44} height={52} rx={6} fill="white" />
      <rect x={-28} y={-28} width={56} height={10} rx={4} fill="white" />
      <path d="M-10 -10 L-10 26 M0 -10 L0 26 M10 -10 L10 26" stroke="#3A86FF" strokeWidth={4} />
    </Badge>
  ),
  tapIcon: (
    <Badge bg="#3FA9F5">
      <rect x={-30} y={-24} width={40} height={14} rx={6} fill="white" />
      <rect x={-2} y={-24} width={14} height={30} rx={4} fill="white" />
      <rect x={-16} y={-36} width={18} height={14} rx={4} fill="white" />
      <path d="M5 14 Q12 24 5 30 Q-2 24 5 14 Z" fill="white" />
    </Badge>
  ),
  shirt: (
    <Badge bg="#FF8C42">
      <path d="M-14 -30 L-36 -16 L-26 0 L-18 -6 L-18 32 L18 32 L18 -6 L26 0 L36 -16 L14 -30 Q0 -20 -14 -30 Z" fill="white" />
    </Badge>
  ),
  bag: (
    <Badge bg="#9B5DE5">
      <rect x={-26} y={-18} width={52} height={52} rx={12} fill="white" />
      <path d="M-14 -18 Q-14 -36 0 -36 Q14 -36 14 -18" stroke="white" strokeWidth={7} fill="none" />
      <rect x={-16} y={4} width={32} height={14} rx={4} fill="#9B5DE5" />
    </Badge>
  ),
  elbow: (
    <Badge bg="#00B4D8">
      <path d="M-30 -24 L4 10 L-8 34" stroke="white" strokeWidth={16} fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <circle cx={22} cy={-12} r={5} fill="white" />
      <circle cx={30} cy={2} r={4} fill="white" />
      <circle cx={18} cy={6} r={3} fill="white" />
    </Badge>
  ),
  tissue: (
    <Badge bg="#B5838D">
      <rect x={-30} y={-2} width={60} height={34} rx={6} fill="white" />
      <path d="M-14 -2 Q-18 -30 0 -36 Q16 -26 12 -2 Z" fill="white" />
    </Badge>
  ),
  bandage: (
    <Badge bg="#FF7EB6">
      <g transform="rotate(-35)">
        <rect x={-38} y={-14} width={76} height={28} rx={14} fill="white" />
        <rect x={-14} y={-14} width={28} height={28} fill="#FFD6E8" />
        <circle cx={-6} cy={-5} r={2.5} fill="#FF7EB6" />
        <circle cx={6} cy={5} r={2.5} fill="#FF7EB6" />
      </g>
    </Badge>
  ),
  pill: (
    <Badge bg="#9B5DE5">
      <rect x={-18} y={-30} width={36} height={60} rx={10} fill="white" />
      <rect x={-22} y={-38} width={44} height={14} rx={4} fill="white" />
      <rect x={-18} y={-6} width={36} height={14} fill="#9B5DE5" opacity={0.5} />
    </Badge>
  ),
  fire: (
    <Badge bg="#E63946">
      <path d="M0 -36 Q26 -8 18 14 Q14 34 0 34 Q-14 34 -18 14 Q-26 -8 0 -36 Z" fill="white" />
      <path d="M0 4 Q10 14 6 24 Q0 30 -6 24 Q-10 14 0 4 Z" fill="#E63946" />
    </Badge>
  ),
  seatbelt: (
    <Badge bg="#2A9D8F">
      <path d="M-30 -30 L30 30" stroke="white" strokeWidth={14} strokeLinecap="round" />
      <rect x={-14} y={-10} width={28} height={20} rx={4} fill="#2A9D8F" stroke="white" strokeWidth={5} />
    </Badge>
  ),
  scissorsIcon: (
    <Badge bg="#F77F00">
      <circle cx={-16} cy={20} r={11} stroke="white" strokeWidth={6} fill="none" />
      <circle cx={16} cy={20} r={11} stroke="white" strokeWidth={6} fill="none" />
      <path d="M-10 10 L18 -34 M10 10 L-18 -34" stroke="white" strokeWidth={7} strokeLinecap="round" />
    </Badge>
  ),
  plug: (
    <Badge bg="#FFB703">
      <rect x={-20} y={-14} width={40} height={36} rx={8} fill="white" />
      <rect x={-12} y={-34} width={7} height={22} fill="white" />
      <rect x={5} y={-34} width={7} height={22} fill="white" />
      <path d="M0 22 L0 36" stroke="white" strokeWidth={7} />
      <path d="M4 -6 L-6 6 L2 6 L-4 16" stroke="#FFB703" strokeWidth={4} fill="none" />
    </Badge>
  ),
  trophy: (
    <Badge bg="#FFB703">
      <path d="M-22 -30 L22 -30 L18 4 Q0 16 -18 4 Z" fill="white" />
      <path d="M-22 -24 Q-38 -24 -34 -8 Q-30 2 -18 0 M22 -24 Q38 -24 34 -8 Q30 2 18 0" stroke="white" strokeWidth={5} fill="none" />
      <rect x={-6} y={10} width={12} height={14} fill="white" />
      <rect x={-18} y={24} width={36} height={10} rx={3} fill="white" />
    </Badge>
  ),
  tablet: (
    <Badge bg="#4361EE">
      <rect x={-26} y={-34} width={52} height={68} rx={8} fill="white" />
      <rect x={-20} y={-26} width={40} height={48} rx={4} fill="#4CC9F0" />
      <circle cx={0} cy={28} r={3} fill="#4361EE" />
    </Badge>
  ),
  umbrella: (
    <Badge bg="#E63946">
      <path d="M-36 0 Q-36 -36 0 -36 Q36 -36 36 0 Q27 -8 18 0 Q9 -8 0 0 Q-9 -8 -18 0 Q-27 -8 -36 0 Z" fill="white" />
      <path d="M0 0 L0 26 Q0 34 -8 34" stroke="white" strokeWidth={5} fill="none" strokeLinecap="round" />
    </Badge>
  ),
  apple: (
    <Badge bg="#E63946">
      <circle cx={-10} cy={6} r={22} fill="white" />
      <circle cx={10} cy={6} r={22} fill="white" />
      <path d="M0 -16 Q4 -30 14 -34" stroke="white" strokeWidth={5} fill="none" />
    </Badge>
  ),
  dotRed: (<Badge bg="#E63946"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
  dotBlue: (<Badge bg="#4A8FE7"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
  dotYellow: (<Badge bg="#FFD60A"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
  shapeCircle: (<Badge bg="#E63946"><circle r={30} fill="white" /></Badge>),
  shapeSquare: (<Badge bg="#4A8FE7"><rect x={-28} y={-28} width={56} height={56} rx={4} fill="white" /></Badge>),
  shapeTriangle: (<Badge bg="#2EB872"><path d="M0 -32 L34 26 L-34 26 Z" fill="white" strokeLinejoin="round" /></Badge>),
  tooth: (
    <Badge bg="#48CAE4">
      <path d="M-26 -22 Q-26 -36 -12 -36 Q-4 -36 0 -30 Q4 -36 12 -36 Q26 -36 26 -22 Q26 -4 18 10 L14 32 Q12 38 8 32 L2 14 Q0 10 -2 14 L-8 32 Q-12 38 -14 32 L-18 10 Q-26 -4 -26 -22 Z" fill="white" />
    </Badge>
  ),
  up: (
    <Badge bg="#2A9D8F">
      <path d="M0 34 L0 -26 M-22 -6 L0 -30 L22 -6" stroke="white" strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" />
    </Badge>
  ),
  big: (<Badge bg="#9B5DE5"><circle r={40} fill="white" /></Badge>),
  small: (<Badge bg="#F15BB5"><circle r={13} fill="white" /></Badge>),
  clock2: (
    <Badge bg="#E76F51">
      <circle r={34} fill="white" />
      <path d="M0 0 L0 -24 M0 0 L16 8" stroke="#2B2D42" strokeWidth={6} strokeLinecap="round" />
    </Badge>
  ),
  nose: (<Badge bg="#F4A261"><ellipse cx={0} cy={4} rx={26} ry={20} fill="white" /><circle cx={-9} cy={10} r={5} fill="#F4A261" /><circle cx={9} cy={10} r={5} fill="#F4A261" /></Badge>),
  mouth: (<Badge bg="#E5383B"><path d="M-32 -6 Q0 34 32 -6 Z" fill="white" /><ellipse cx={0} cy={12} rx={12} ry={8} fill="#FF8FA3" /></Badge>),
  cloud: (<Badge bg="#8ECAE6"><ellipse cx={-14} cy={6} rx={20} ry={15} fill="white" /><ellipse cx={8} cy={-4} rx={22} ry={19} fill="white" /><ellipse cx={22} cy={10} rx={16} ry={12} fill="white" /></Badge>),
  wind: (<Badge bg="#90BE6D"><path d="M-34 -14 L14 -14 Q30 -14 30 -26 M-34 2 L24 2 Q38 2 38 16 M-34 18 L6 18" stroke="white" strokeWidth={7} fill="none" strokeLinecap="round" /></Badge>),
  cow: (<Badge bg="#95D5B2"><ellipse cx={0} cy={0} rx={28} ry={26} fill="white" /><ellipse cx={-26} cy={-18} rx={10} ry={6} fill="white" /><ellipse cx={26} cy={-18} rx={10} ry={6} fill="white" /><ellipse cx={0} cy={14} rx={18} ry={11} fill="#FFB5A7" /><circle cx={-10} cy={-6} r={4} fill="#222" /><circle cx={10} cy={-6} r={4} fill="#222" /><ellipse cx={14} cy={-18} rx={8} ry={6} fill="#333" /></Badge>),
  duck: (<Badge bg="#48CAE4"><circle cx={-4} cy={-8} r={22} fill="#FFD60A" /><path d="M16 -8 L36 -2 L16 4 Z" fill="#FB8500" /><circle cx={2} cy={-14} r={4} fill="#222" /><ellipse cx={-6} cy={24} rx={26} ry={12} fill="#FFD60A" /></Badge>),
  cat: (<Badge bg="#F9C74F"><path d="M-26 -10 L-22 -36 L-6 -20 Z M26 -10 L22 -36 L6 -20 Z" fill="white" /><circle r={28} cy={2} fill="white" /><circle cx={-10} cy={-2} r={4} fill="#222" /><circle cx={10} cy={-2} r={4} fill="#222" /><path d="M-4 8 L4 8 L0 13 Z" fill="#FF8FA3" /><path d="M-30 8 L-14 10 M30 8 L14 10" stroke="#999" strokeWidth={2} /></Badge>),
  dog: (<Badge bg="#A98467"><ellipse cx={-26} cy={-2} rx={10} ry={20} fill="#6C584C" /><ellipse cx={26} cy={-2} rx={10} ry={20} fill="#6C584C" /><circle r={26} fill="white" /><circle cx={-9} cy={-6} r={4} fill="#222" /><circle cx={9} cy={-6} r={4} fill="#222" /><ellipse cx={0} cy={8} rx={7} ry={5} fill="#222" /><path d="M0 13 L0 18" stroke="#222" strokeWidth={3} /></Badge>),
  sheep: (<Badge bg="#B5E48C">{[-20, 0, 20].map((x) => <circle key={x} cx={x} cy={-14} r={13} fill="white" />)}{[-24, 24].map((x) => <circle key={x} cx={x} cy={6} r={13} fill="white" />)}<ellipse cx={0} cy={6} rx={14} ry={18} fill="#4A4E69" /><circle cx={-5} cy={2} r={3} fill="white" /><circle cx={5} cy={2} r={3} fill="white" /></Badge>),
  banana: (<Badge bg="#4CC9F0"><path d="M-30 -14 Q-20 30 28 20 Q-8 18 -18 -18 Z" fill="#FFD60A" /><path d="M-30 -14 L-26 -24" stroke="#6B4F2A" strokeWidth={5} strokeLinecap="round" /></Badge>),
  orange: (<Badge bg="#90BE6D"><circle r={28} cy={4} fill="#FB8500" /><ellipse cx={6} cy={-26} rx={10} ry={5} fill="#2D6A4F" /></Badge>),
  grapes: (<Badge bg="#F1FAEE">{[[-12,-14],[12,-14],[0,-14],[-6,0],[6,0],[18,0],[-18,0],[0,14],[-12,14],[12,14],[0,28]].map(([x,y],i) => <circle key={i} cx={x} cy={y} r={9} fill="#7B2CBF" />)}<path d="M0 -24 L4 -36" stroke="#2D6A4F" strokeWidth={4} /></Badge>),
  watermelon: (<Badge bg="#FFE5EC"><path d="M-36 -6 A36 36 0 0 0 36 -6 Z" fill="#2D6A4F" /><path d="M-30 -6 A30 30 0 0 0 30 -6 Z" fill="#EF476F" />{[-14, 0, 14].map((x) => <ellipse key={x} cx={x} cy={6} rx={2.5} ry={4} fill="#222" />)}</Badge>),
  bus: (<Badge bg="#FFB703"><rect x={-34} y={-26} width={68} height={46} rx={8} fill="white" /><rect x={-28} y={-20} width={16} height={14} fill="#8ECAE6" /><rect x={-8} y={-20} width={16} height={14} fill="#8ECAE6" /><rect x={12} y={-20} width={16} height={14} fill="#8ECAE6" /><circle cx={-18} cy={22} r={8} fill="#333" /><circle cx={18} cy={22} r={8} fill="#333" /></Badge>),
  train: (<Badge bg="#E63946"><rect x={-30} y={-24} width={44} height={40} rx={6} fill="white" /><rect x={14} y={-10} width={18} height={26} rx={4} fill="white" /><rect x={-24} y={-18} width={14} height={12} fill="#8ECAE6" /><rect x={-6} y={-18} width={14} height={12} fill="#8ECAE6" /><circle cx={-18} cy={22} r={7} fill="#333" /><circle cx={4} cy={22} r={7} fill="#333" /><circle cx={24} cy={22} r={7} fill="#333" /></Badge>),
  plane: (<Badge bg="#4A8FE7"><path d="M-36 6 L30 -6 Q40 -8 38 2 L-30 14 Z" fill="white" /><path d="M-4 0 L-20 -26 L-8 -26 L12 -2 Z M-6 10 L-16 30 L-6 30 L8 8 Z" fill="white" /><path d="M-30 4 L-38 -12 L-30 -12 L-22 2 Z" fill="white" /></Badge>),
  boat: (<Badge bg="#00B4D8"><path d="M-34 8 L34 8 L22 26 L-22 26 Z" fill="white" /><path d="M2 4 L2 -32 L28 4 Z" fill="#FFD60A" /><path d="M-2 4 L-2 -24 L-22 4 Z" fill="white" /></Badge>),
  carIcon: (<Badge bg="#43AA8B"><path d="M-36 10 L-36 -2 Q-34 -8 -26 -10 L-16 -24 L16 -24 L26 -10 Q36 -8 36 -2 L36 10 Z" fill="white" /><rect x={-12} y={-20} width={24} height={10} fill="#8ECAE6" /><circle cx={-20} cy={12} r={9} fill="#333" /><circle cx={20} cy={12} r={9} fill="#333" /></Badge>),
  faceHappy: (<Badge bg="#FFD60A"><circle cx={-12} cy={-8} r={5} fill="#3B1F5C" /><circle cx={12} cy={-8} r={5} fill="#3B1F5C" /><path d="M-18 8 Q0 26 18 8" stroke="#3B1F5C" strokeWidth={6} fill="none" strokeLinecap="round" /></Badge>),
  faceSad: (<Badge bg="#4895EF"><circle cx={-12} cy={-8} r={5} fill="white" /><circle cx={12} cy={-8} r={5} fill="white" /><path d="M-16 20 Q0 6 16 20" stroke="white" strokeWidth={6} fill="none" strokeLinecap="round" /><ellipse cx={-14} cy={4} rx={3} ry={5} fill="#BDE0FE" /></Badge>),
  faceAngry: (<Badge bg="#E63946"><path d="M-22 -18 L-6 -10 M22 -18 L6 -10" stroke="white" strokeWidth={6} strokeLinecap="round" /><circle cx={-12} cy={-4} r={5} fill="white" /><circle cx={12} cy={-4} r={5} fill="white" /><path d="M-16 20 Q0 10 16 20" stroke="white" strokeWidth={6} fill="none" strokeLinecap="round" /></Badge>),
  faceScared: (<Badge bg="#9D4EDD"><circle cx={-12} cy={-8} r={7} fill="white" /><circle cx={12} cy={-8} r={7} fill="white" /><circle cx={-12} cy={-8} r={3} fill="#222" /><circle cx={12} cy={-8} r={3} fill="#222" /><ellipse cx={0} cy={16} rx={9} ry={11} fill="white" /></Badge>),
  butterfly: (<Badge bg="#B8F2E6"><ellipse cx={-16} cy={-10} rx={16} ry={18} fill="#F15BB5" /><ellipse cx={16} cy={-10} rx={16} ry={18} fill="#F15BB5" /><ellipse cx={-12} cy={14} rx={11} ry={12} fill="#FEE440" /><ellipse cx={12} cy={14} rx={11} ry={12} fill="#FEE440" /><rect x={-3} y={-22} width={6} height={44} rx={3} fill="#3B1F5C" /></Badge>),
  caterpillar: (<Badge bg="#FEE440">{[-24, -8, 8].map((x) => <circle key={x} cx={x} cy={8} r={11} fill="#52B788" />)}<circle cx={24} cy={0} r={13} fill="#2D6A4F" /><circle cx={28} cy={-2} r={3} fill="white" /></Badge>),
  egg: (<Badge bg="#FFC8DD"><ellipse cx={0} cy={4} rx={22} ry={30} fill="white" /></Badge>),
  cocoon: (<Badge bg="#A3B18A"><path d="M0 -36 L0 -26" stroke="#6B4F2A" strokeWidth={4} /><ellipse cx={0} cy={4} rx={14} ry={30} fill="#BC6C25" /><path d="M-12 -6 L12 -2 M-14 8 L14 12" stroke="#DDA15E" strokeWidth={3} /></Badge>),
  bee: (<Badge bg="#8ECAE6"><ellipse cx={-6} cy={-22} rx={12} ry={9} fill="white" opacity={0.9} /><ellipse cx={10} cy={-22} rx={12} ry={9} fill="white" opacity={0.9} /><ellipse cx={0} cy={4} rx={28} ry={18} fill="#FFD60A" /><path d="M-10 -12 L-10 20 M6 -13 L6 21" stroke="#222" strokeWidth={7} /><circle cx={22} cy={0} r={3} fill="#222" /></Badge>),
  fish: (<Badge bg="#0096C7"><ellipse cx={-4} cy={0} rx={26} ry={16} fill="#FFB703" /><path d="M18 0 L36 -14 L36 14 Z" fill="#FFB703" /><circle cx={-16} cy={-4} r={4} fill="#222" /></Badge>),
  crab: (<Badge bg="#FFE8D6"><ellipse cx={0} cy={6} rx={26} ry={16} fill="#E63946" /><path d="M-24 0 L-36 -18 M24 0 L36 -18" stroke="#E63946" strokeWidth={6} strokeLinecap="round" /><circle cx={-36} cy={-20} r={7} fill="#E63946" /><circle cx={36} cy={-20} r={7} fill="#E63946" /><circle cx={-8} cy={-14} r={4} fill="#222" /><circle cx={8} cy={-14} r={4} fill="#222" /></Badge>),
  turtle: (<Badge bg="#90E0EF"><circle cx={28} cy={4} r={9} fill="#74C69D" /><ellipse cx={-2} cy={4} rx={26} ry={18} fill="#2D6A4F" /><path d="M-14 -6 L10 14 M10 -6 L-14 14" stroke="#52B788" strokeWidth={4} /><circle cx={30} cy={2} r={2} fill="#222" /></Badge>),
  lightbulb: (<Badge bg="#FFB703"><circle cx={0} cy={-8} r={22} fill="white" /><rect x={-10} y={12} width={20} height={14} rx={3} fill="#ADB5BD" /></Badge>),
  toilet: (<Badge bg="#4CC9F0"><rect x={-22} y={-34} width={30} height={22} rx={4} fill="white" /><path d="M-30 -8 L22 -8 Q22 16 0 18 L-6 30 L-20 30 L-22 18 Q-30 14 -30 -8 Z" fill="white" /></Badge>),
  bath: (<Badge bg="#90E0EF"><path d="M-34 -2 L34 -2 L28 20 L-28 20 Z" fill="white" />{[-18, -4, 10, 22].map((x, i) => <circle key={x} cx={x} cy={-10 - (i % 2) * 8} r={7} fill="white" opacity={0.85} />)}</Badge>),
  shoe: (<Badge bg="#FF7EB6"><path d="M-32 14 L-32 -14 L-12 -14 L-6 0 L24 4 Q34 6 34 14 Z" fill="white" /><path d="M-20 -6 L-8 -6 M-18 2 L-4 2" stroke="#FF7EB6" strokeWidth={3} /></Badge>),
  book: (<Badge bg="#7209B7"><path d="M0 -20 Q-18 -28 -34 -22 L-34 22 Q-18 16 0 24 Z" fill="white" /><path d="M0 -20 Q18 -28 34 -22 L34 22 Q18 16 0 24 Z" fill="#E0C3FC" /></Badge>),
  shh: (<Badge bg="#6C757D"><circle cx={0} cy={0} r={26} fill="#FFD60A" /><rect x={-3} y={-24} width={8} height={44} rx={4} fill="#F4A261" /><circle cx={-12} cy={-8} r={4} fill="#3B1F5C" /><circle cx={12} cy={-8} r={4} fill="#3B1F5C" /></Badge>),
  syringe: (<Badge bg="#2EC4B6"><rect x={-26} y={-8} width={40} height={16} rx={3} fill="white" transform="rotate(-35)" /><rect x={14} y={-2} width={18} height={4} fill="white" transform="rotate(-35)" /><rect x={-34} y={-10} width={8} height={20} fill="#ADB5BD" transform="rotate(-35)" /></Badge>),
  mask: (<Badge bg="#4895EF"><path d="M-26 -14 Q0 -22 26 -14 L22 14 Q0 24 -22 14 Z" fill="white" /><path d="M-26 -10 L-38 -16 M-24 10 L-38 14 M26 -10 L38 -16 M24 10 L38 14" stroke="white" strokeWidth={3} /></Badge>),
  thermometer: (<Badge bg="#EF476F"><rect x={-7} y={-32} width={14} height={46} rx={7} fill="white" /><circle cx={0} cy={20} r={12} fill="white" /><rect x={-3} y={-10} width={6} height={30} fill="#EF476F" /><circle cx={0} cy={20} r={8} fill="#EF476F" /></Badge>),
  bed: (<Badge bg="#5E60CE"><rect x={-34} y={0} width={68} height={16} fill="white" /><rect x={-34} y={-20} width={8} height={44} fill="white" /><rect x={-24} y={-10} width={18} height={10} rx={4} fill="#FFD6FF" /><rect x={-4} y={-6} width={36} height={8} rx={3} fill="#FFD6FF" /></Badge>),
  plate: (<Badge bg="#F4A261"><circle r={30} fill="white" /><circle r={20} fill="#F1FAEE" stroke="#E0E0E0" strokeWidth={3} /><path d="M-40 -14 L-40 14 M40 -14 L40 14" stroke="white" strokeWidth={5} strokeLinecap="round" /></Badge>),
  cup: (<Badge bg="#A2D2FF"><path d="M-20 -24 L20 -24 L16 26 L-16 26 Z" fill="white" /><rect x={-18} y={-12} width={36} height={6} fill="#A2D2FF" /></Badge>),
  peanut: (<Badge bg="#E9C46A"><ellipse cx={-8} cy={-10} rx={14} ry={16} fill="#BC6C25" /><ellipse cx={8} cy={12} rx={14} ry={16} fill="#BC6C25" /><path d="M-40 -40 L40 40" stroke="#E63946" strokeWidth={8} /></Badge>),
  noBottle: (<Badge bg="#F8F9FA"><rect x={-14} y={-20} width={28} height={44} rx={6} fill="#4CC9F0" /><rect x={-6} y={-32} width={12} height={12} fill="#4361EE" /><path d="M-6 -2 L6 10 M6 -2 L-6 10" stroke="white" strokeWidth={4} /><circle r={52} fill="none" stroke="#E63946" strokeWidth={8} /><path d="M-36 -36 L36 36" stroke="#E63946" strokeWidth={8} /></Badge>),
  matches: (<Badge bg="#F8F9FA"><rect x={-4} y={-14} width={8} height={40} fill="#DDA15E" /><ellipse cx={0} cy={-20} rx={8} ry={10} fill="#E63946" /><path d="M0 -44 Q14 -30 0 -30 Q-14 -30 0 -44" fill="#FB8500" /><circle r={52} fill="none" stroke="#E63946" strokeWidth={8} /><path d="M-36 -36 L36 36" stroke="#E63946" strokeWidth={8} /></Badge>),
  swim: (<Badge bg="#0096C7"><circle cx={-12} cy={-12} r={10} fill="#FFD6A5" /><path d="M-2 -6 L26 -18" stroke="#FFD6A5" strokeWidth={8} strokeLinecap="round" /><path d="M-38 10 Q-28 2 -18 10 Q-8 18 2 10 Q12 2 22 10 Q32 18 40 10" stroke="white" strokeWidth={6} fill="none" /></Badge>),
  rocket: (<Badge bg="#3A0CA3"><path d="M0 -38 Q18 -18 14 16 L-14 16 Q-18 -18 0 -38 Z" fill="white" /><circle cx={0} cy={-10} r={7} fill="#4CC9F0" /><path d="M-14 6 L-26 22 L-14 18 Z M14 6 L26 22 L14 18 Z" fill="#E63946" /><path d="M-8 18 L0 36 L8 18 Z" fill="#FFB703" /></Badge>),
  kite: (<Badge bg="#8ECAE6"><path d="M0 -36 L22 -6 L0 22 L-22 -6 Z" fill="#E63946" /><path d="M0 -36 L0 22 M-22 -6 L22 -6" stroke="white" strokeWidth={3} /><path d="M0 22 Q8 32 0 40" stroke="white" strokeWidth={3} fill="none" /></Badge>),
  gift: (<Badge bg="#F72585"><rect x={-26} y={-8} width={52} height={36} fill="white" /><rect x={-30} y={-20} width={60} height={14} fill="white" /><rect x={-5} y={-20} width={10} height={48} fill="#FFD60A" /><path d="M0 -20 Q-20 -40 -16 -20 M0 -20 Q20 -40 16 -20" stroke="#FFD60A" strokeWidth={5} fill="none" /></Badge>),
  cake: (<Badge bg="#FFAFCC"><rect x={-28} y={-4} width={56} height={30} rx={4} fill="white" /><path d="M-28 4 Q-18 12 -8 4 Q2 12 12 4 Q22 12 28 4" stroke="#FF5D8F" strokeWidth={5} fill="none" /><rect x={-3} y={-24} width={6} height={20} fill="#4CC9F0" /><path d="M0 -36 Q6 -28 0 -26 Q-6 -28 0 -36" fill="#FFB703" /></Badge>),
  tent: (<Badge bg="#2B2D42"><path d="M-36 24 L0 -30 L36 24 Z" fill="#F77F00" /><path d="M0 -30 L-10 24 L10 24 Z" fill="#FCBF49" /><circle cx={-26} cy={-24} r={3} fill="white" /><circle cx={24} cy={-30} r={2} fill="white" /></Badge>),
  flashlight: (<Badge bg="#2B2D42"><rect x={-34} y={-8} width={34} height={16} rx={4} fill="#ADB5BD" /><path d="M0 -12 L8 -12 L8 12 L0 12 Z" fill="#6C757D" /><path d="M8 -10 L40 -26 L40 26 L8 10 Z" fill="#FFD60A" opacity={0.8} /></Badge>),
  leaf: (<Badge bg="#FFB703"><path d="M-26 26 Q-30 -26 30 -30 Q26 22 -26 26 Z" fill="#52B788" /><path d="M-26 26 L18 -18" stroke="#2D6A4F" strokeWidth={3} /></Badge>),
  shell: (<Badge bg="#FFE8D6"><path d="M-30 18 Q0 -46 30 18 Z" fill="#FFB4A2" />{[-16, -6, 4, 14].map((x) => <path key={x} d={`M0 18 L${x * 1.6} -10`} stroke="#E5989B" strokeWidth={3} />)}</Badge>),
  hug: (<Badge bg="#F15BB5"><circle cx={-12} cy={-14} r={11} fill="white" /><circle cx={12} cy={-14} r={11} fill="white" /><path d="M-30 30 Q-30 0 -12 0 Q0 0 0 10 Q0 0 12 0 Q30 0 30 30 Z" fill="white" /><path d="M-6 6 L6 18 M6 6 L-6 18" stroke="#F15BB5" strokeWidth={0} /><path d="M0 18 L-8 10 Q-12 4 -6 2 Q0 2 0 8 Q0 2 6 2 Q12 4 8 10 Z" fill="#F15BB5" /></Badge>),
  clap: (<Badge bg="#FFB703"><path d={HAND} fill="white" transform="translate(-8 0) rotate(-20)" /><path d={HAND} fill="#FFF3C4" transform="translate(10 0) rotate(20) scale(-1 1)" /></Badge>),
  hitNo: (<Badge bg="#F8F9FA"><path d="M-14 -14 L14 -14 L14 18 L-14 18 Z" fill="#FFD6A5" /><path d="M-14 -14 L-14 -26 L-6 -26 L-6 -14 M-6 -14 L-6 -28 L2 -28 L2 -14 M2 -14 L2 -26 L10 -26 L10 -14" fill="#FFD6A5" stroke="#FFD6A5" /><circle r={52} fill="none" stroke="#E63946" strokeWidth={8} /><path d="M-36 -36 L36 36" stroke="#E63946" strokeWidth={8} /></Badge>),
  calendar: (<Badge bg="#4361EE"><rect x={-28} y={-24} width={56} height={52} rx={6} fill="white" /><rect x={-28} y={-24} width={56} height={14} fill="#F72585" />{[0,1,2].map((r) => [0,1,2,3].map((c) => <rect key={`${r}${c}`} x={-22 + c * 12} y={-4 + r * 10} width={8} height={6} fill="#ADB5BD" />))}</Badge>),
  rainIcon: (<Badge bg="#5E60CE"><ellipse cx={-6} cy={-14} rx={24} ry={14} fill="white" />{[-14, 0, 14].map((x) => <path key={x} d={`M${x} 6 L${x - 4} 22`} stroke="white" strokeWidth={5} strokeLinecap="round" />)}</Badge>),
  snowflake: (<Badge bg="#4CC9F0">{[0, 60, 120].map((r) => <path key={r} d="M0 -30 L0 30" stroke="white" strokeWidth={6} strokeLinecap="round" transform={`rotate(${r})`} />)}</Badge>),
  dotPurple: (<Badge bg="#9B5DE5"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
  dotOrange: (<Badge bg="#FB8500"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
  dotPink: (<Badge bg="#F15BB5"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
  dotTeal: (<Badge bg="#2EC4B6"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
  dotBrown: (<Badge bg="#8D5524"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
  dotBlack: (<Badge bg="#2B2D42"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
  dotWhite: (<Badge bg="#E9ECEF"><circle r={26} fill="#FFFFFF" opacity={0.6} /></Badge>),
  foot: (<Badge bg="#43AA8B"><ellipse cx={0} cy={8} rx={16} ry={24} fill="white" />{[-12, -4, 4, 12].map((x, i) => <circle key={x} cx={x} cy={-22 + Math.abs(i - 1.5) * 3} r={5} fill="white" />)}</Badge>),
  head: (<Badge bg="#F9844A"><circle r={26} fill="white" /><circle cx={-9} cy={-4} r={4} fill="#3B1F5C" /><circle cx={9} cy={-4} r={4} fill="#3B1F5C" /><path d="M-10 10 Q0 18 10 10" stroke="#3B1F5C" strokeWidth={4} fill="none" /></Badge>),
  ball2: (<Badge bg="#06D6A0"><circle r={28} fill="white" /><path d="M-28 0 L28 0 M0 -28 Q16 0 0 28 M0 -28 Q-16 0 0 28" stroke="#EF476F" strokeWidth={4} fill="none" /></Badge>),
  sandcastle: (<Badge bg="#4CC9F0"><path d="M-30 26 L-30 -2 L-22 -2 L-22 -10 L-14 -10 L-14 -2 L-6 -2 L-6 -22 L6 -22 L6 -2 L14 -2 L14 -10 L22 -10 L22 -2 L30 -2 L30 26 Z" fill="#E9C46A" /><path d="M0 -22 L0 -36 L12 -32 L0 -28" fill="#E63946" stroke="#6B4F2A" strokeWidth={2} /></Badge>),
  piggy: (<Badge bg="#80ED99"><ellipse cx={0} cy={4} rx={30} ry={22} fill="#FFAFCC" /><ellipse cx={26} cy={4} rx={8} ry={7} fill="#FF8FAB" /><path d="M-14 -16 L-8 -28 L-2 -16 Z" fill="#FF8FAB" /><circle cx={10} cy={-4} r={3} fill="#222" /><rect x={-10} y={-20} width={14} height={4} fill="#3B1F5C" /><circle cx={-6} cy={-30} r={7} fill="#FFD60A" /></Badge>),
  coin: (<Badge bg="#80ED99"><circle r={26} fill="#FFD60A" stroke="#E9A800" strokeWidth={5} /><circle r={14} fill="none" stroke="#E9A800" strokeWidth={3} /></Badge>),
  dotGreen: (<Badge bg="#2EB872"><circle r={26} fill="#FFFFFF" opacity={0.25} /></Badge>),
};

const Icons: React.FC<{ items: IconsProp["items"]; words: Word[]; sceneStart: number }> = ({ items, words, sceneStart }) => {
  const { fps } = useVideoConfig();
  const n = items.length;
  const gap = n <= 3 ? 280 : n === 4 ? 240 : 205;
  return (
    <>
      {items.map((it, i) => (
        <Pop key={i} at={wordFrame(words, it.word, sceneStart, fps, 10 + i * 30)} x={540 + (i - (n - 1) / 2) * gap} y={880}>
          {ICONS[it.icon] ?? null}
        </Pop>
      ))}
    </>
  );
};

// ---------- Scene props ----------
const Block: React.FC<{ x: number; y: number; c: string; r?: number }> = ({ x, y, c, r = 0 }) => (
  <rect x={x} y={y} width={90} height={90} rx={12} fill={c} stroke="white" strokeWidth={5} transform={`rotate(${r} ${x + 45} ${y + 45})`} />
);
const BLOCK_COLORS = ["#E63946", "#FFB703", "#2A9D8F", "#4A8FE7", "#9B5DE5", "#FF7EB6"];

const TrafficLight: React.FC<{ green: boolean }> = ({ green }) => (
  <svg style={{ position: "absolute", left: 900, top: 900 }} width={140} height={640} viewBox="0 0 140 640">
    <rect x={60} y={260} width={20} height={380} fill="#444" />
    <rect x={20} y={0} width={100} height={270} rx={24} fill="#2B2D42" />
    <circle cx={70} cy={70} r={38} fill={green ? "#5C2B2B" : "#FF3B3B"} />
    <circle cx={70} cy={190} r={38} fill={green ? "#2EE87A" : "#1F4D33"} />
    {!green && <path d={HAND} fill="#FFDADA" transform="translate(70 70) scale(0.7)" />}
    {green && (
      <g transform="translate(70 190) scale(0.6)" stroke="#0B3D20" strokeWidth={9} strokeLinecap="round" fill="none">
        <circle cx={4} cy={-30} r={10} fill="#0B3D20" />
        <path d="M2 -18 L-8 8 L-22 30 M-4 0 L14 10 L20 30" />
      </g>
    )}
  </svg>
);

export const Prop: React.FC<{
  prop: string | IconsProp;
  words: Word[];
  sceneStart: number;
  sceneFrames: number;
  pokoX: number;
  pokoFrom?: number;
}> = ({ prop, words, sceneStart, sceneFrames, pokoX, pokoFrom }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (typeof prop !== "string") return <Icons items={prop.items} words={words} sceneStart={sceneStart} />;
  const kind = prop;
  const px = pokoX * 1080;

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
  if (kind === "stopSign") return <Pop at={wordFrame(words, "stopped", sceneStart, fps, 10)} x={540} y={820}>{ICONS.stopHand}</Pop>;
  if (kind === "phone") {
    const ring = Math.sin(frame * 0.9) * 10;
    return (
      <Pop at={wordFrame(words, "call", sceneStart, fps, 20)} x={760} y={880}>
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
      <Icons
        items={[{ icon: "stopHand", word: "stop" }, { icon: "helperHat", word: "helper" }, { icon: "speech", word: "name" }]}
        words={words}
        sceneStart={sceneStart}
      />
    );
  }
  if (kind === "car") {
    const cars = [
      { c: "#E63946", d: 0, dir: 1 },
      { c: "#4A8FE7", d: 45, dir: -1 },
      { c: "#FFB703", d: 90, dir: 1 },
    ];
    return (
      <>
        {cars.map((car, i) => {
          const t = ((frame + car.d) % 110) / 110;
          const x = car.dir > 0 ? -300 + t * 1700 : 1400 - t * 1700;
          return (
            <svg key={i} style={{ position: "absolute", left: x, top: 1340 + (car.dir > 0 ? 70 : 10), transform: `scaleX(${car.dir})` }} width={260} height={130} viewBox="0 0 260 130">
              <rect x={10} y={40} width={240} height={60} rx={22} fill={car.c} />
              <path d="M60 40 Q80 4 130 4 Q180 4 200 40 Z" fill={car.c} />
              <path d="M84 38 Q96 14 126 14 L126 38 Z M136 38 L136 14 Q168 14 182 38 Z" fill="#CDEBFF" />
              <circle cx={65} cy={102} r={22} fill="#2B2D42" />
              <circle cx={195} cy={102} r={22} fill="#2B2D42" />
              <circle cx={240} cy={64} r={8} fill="#FFF3B0" />
            </svg>
          );
        })}
      </>
    );
  }
  if (kind === "trafficLight") return <TrafficLight green={false} />;
  if (kind === "trafficLightGreen") return <TrafficLight green={frame >= wordFrame(words, "green", sceneStart, fps, 0)} />;
  if (kind === "germs") {
    return (
      <>
        {[0, 1, 2, 3, 4, 5, 6].map((i) => {
          const x = px - 260 + (i % 4) * 170 + Math.sin(frame / 10 + i) * 30;
          const y = 980 + Math.floor(i / 4) * 170 + Math.cos(frame / 12 + i) * 30;
          return (
            <svg key={i} style={{ position: "absolute", left: x, top: y }} width={90} height={90} viewBox="-45 -45 90 90">
              {[0, 60, 120, 180, 240, 300].map((r) => (
                <circle key={r} cx={Math.cos((r * Math.PI) / 180) * 26} cy={Math.sin((r * Math.PI) / 180) * 26} r={10} fill="#7BC950" />
              ))}
              <circle r={26} fill="#9BDE6B" />
              <circle cx={-8} cy={-4} r={4} fill="#2B1B2E" />
              <circle cx={8} cy={-4} r={4} fill="#2B1B2E" />
              <path d="M-8 8 Q0 14 8 8" stroke="#2B1B2E" strokeWidth={3} fill="none" />
            </svg>
          );
        })}
      </>
    );
  }
  if (kind === "bubbles") {
    return (
      <>
        {Array.from({ length: 12 }).map((_, i) => {
          const t = ((frame * 1.2 + i * 23) % 120) / 120;
          const x = px - 300 + ((i * 97) % 600) + Math.sin(frame / 9 + i) * 20;
          const y = 1420 - t * 600;
          const r = 18 + (i % 4) * 10;
          return (
            <div key={i} style={{ position: "absolute", left: x, top: y, width: r * 2, height: r * 2, borderRadius: "50%", border: "4px solid rgba(255,255,255,0.95)", background: "rgba(173,232,244,0.35)", opacity: 1 - t * 0.6 }} />
          );
        })}
      </>
    );
  }
  if (kind === "sparkles") {
    return (
      <>
        {Array.from({ length: 8 }).map((_, i) => {
          const s = (Math.sin(frame / 5 + i * 1.3) + 1) / 2;
          return (
            <svg key={i} style={{ position: "absolute", left: px - 300 + ((i * 131) % 600), top: 900 + ((i * 89) % 500), transform: `scale(${0.4 + s * 0.8}) rotate(${frame * 2}deg)` }} width={80} height={80} viewBox="-40 -40 80 80">
              <path d="M0 -36 Q6 -6 36 0 Q6 6 0 36 Q-6 6 -36 0 Q-6 -6 0 -36 Z" fill="#FFE14D" />
            </svg>
          );
        })}
      </>
    );
  }
  if (kind === "tower" || kind === "towerFallen") {
    const baseX = 960;
    if (kind === "tower") {
      return (
        <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={1920}>
          {BLOCK_COLORS.map((c, i) => <Block key={i} x={baseX - 45 + (i % 2) * 6} y={1580 - i * 92} c={c} />)}
        </svg>
      );
    }
    const fall = Math.min(1, frame / 14);
    return (
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={1920}>
        {BLOCK_COLORS.map((c, i) => (
          <Block key={i} x={baseX - 45 + (i - 3) * 40 * fall} y={1580 - i * 92 * (1 - fall) + (i % 2) * 40 * fall} c={c} r={(i % 2 ? 25 : -20) * fall} />
        ))}
      </svg>
    );
  }
  if (kind === "ball") {
    return (
      <svg style={{ position: "absolute", left: px + 70, top: 1540 + Math.sin(frame / 8) * 4 }} width={110} height={110} viewBox="-55 -55 110 110">
        <circle r={50} fill="#E63946" />
        <path d="M-50 0 Q0 30 50 0" stroke="white" strokeWidth={8} fill="none" />
        <circle cx={-18} cy={-20} r={10} fill="white" opacity={0.4} />
      </svg>
    );
  }
  if (kind === "ballBounce") {
    const t = (frame % 60) / 60;
    const forward = Math.floor(frame / 60) % 2 === 0;
    const u = forward ? t : 1 - t;
    const x = 330 + u * 420;
    const y = 1450 - Math.sin(t * Math.PI) * 500;
    return (
      <svg style={{ position: "absolute", left: x - 55, top: y - 55 }} width={110} height={110} viewBox="-55 -55 110 110">
        <g transform={`rotate(${frame * 8})`}>
          <circle r={50} fill="#E63946" />
          <path d="M-50 0 Q0 30 50 0" stroke="white" strokeWidth={8} fill="none" />
        </g>
      </svg>
    );
  }
  if (kind === "brushing") {
    const wob = Math.sin(frame * 0.8) * 18;
    return (
      <svg style={{ position: "absolute", left: px + 20 + wob, top: 1440 }} width={220} height={60} viewBox="0 0 220 60">
        <rect x={60} y={22} width={160} height={16} rx={8} fill="#48CAE4" />
        <rect x={0} y={14} width={70} height={30} rx={8} fill="white" stroke="#48CAE4" strokeWidth={4} />
        <rect x={6} y={4} width={56} height={14} rx={4} fill="#E0FBFC" />
      </svg>
    );
  }
  if (kind === "stars") {
    return (
      <>
        {Array.from({ length: 10 }).map((_, i) => {
          const s = (Math.sin(frame / 7 + i) + 1) / 2;
          return (
            <svg key={i} style={{ position: "absolute", left: 60 + ((i * 103) % 960), top: 120 + ((i * 71) % 250), opacity: 0.5 + s * 0.5 }} width={50} height={50} viewBox="-25 -25 50 50">
              <path d="M0 -22 L6 -6 L22 -6 L9 4 L14 20 L0 10 L-14 20 L-9 4 L-22 -6 L-6 -6 Z" fill="#FFF3B0" />
            </svg>
          );
        })}
      </>
    );
  }
  if (kind === "alarm") {
    const on = Math.floor(frame / 8) % 2 === 0;
    return (
      <svg style={{ position: "absolute", left: 440, top: 120 }} width={200} height={200} viewBox="-100 -40 200 200">
        <rect x={-60} y={-40} width={120} height={30} fill="#E9E9E9" />
        <ellipse cx={0} cy={-10} rx={70} ry={30} fill="#FFFFFF" stroke="#CCCCCC" strokeWidth={4} />
        <circle cx={0} cy={-6} r={12} fill={on ? "#FF3B3B" : "#7A1F1F"} />
        {on && <path d="M-90 30 Q-100 60 -80 90 M90 30 Q100 60 80 90 M-60 50 Q-66 70 -54 88 M60 50 Q66 70 54 88" stroke="#FF3B3B" strokeWidth={8} fill="none" strokeLinecap="round" />}
      </svg>
    );
  }
  if (kind === "smoke") {
    return (
      <>
        {Array.from({ length: 9 }).map((_, i) => (
          <div key={i} style={{ position: "absolute", left: -100 + i * 140 + Math.sin(frame / 20 + i) * 40, top: 80 + (i % 3) * 120 + Math.cos(frame / 25 + i) * 20, width: 300, height: 220, borderRadius: "50%", background: "rgba(120,120,135,0.45)", filter: "blur(18px)" }} />
        ))}
      </>
    );
  }
  if (kind === "candy") {
    return (
      <svg style={{ position: "absolute", left: 600, top: 1180 }} width={140} height={260} viewBox="0 0 140 260">
        <rect x={64} y={110} width={12} height={150} rx={6} fill="#FFFFFF" />
        <circle cx={70} cy={70} r={62} fill="#FF7EB6" />
        <path d="M70 70 m-40 0 a40 40 0 1 0 80 0 a28 28 0 1 0 -56 0 a16 16 0 1 0 32 0" stroke="white" strokeWidth={8} fill="none" />
      </svg>
    );
  }
  if (kind === "hotSun") {
    return (
      <svg style={{ position: "absolute", left: 700, top: 120 }} width={340} height={340} viewBox="-170 -170 340 340">
        {Array.from({ length: 12 }).map((_, i) => (
          <rect key={i} x={-8} y={-160 - Math.sin(frame / 6 + i) * 10} width={16} height={40} rx={8} fill="#FF9F1C" transform={`rotate(${i * 30})`} />
        ))}
        <circle r={110} fill="#FFBF1F" />
        <circle cx={-36} cy={-14} r={10} fill="#7A3E00" />
        <circle cx={36} cy={-14} r={10} fill="#7A3E00" />
        <path d="M-30 30 Q0 54 30 30" stroke="#7A3E00" strokeWidth={8} fill="none" strokeLinecap="round" />
      </svg>
    );
  }
  if (kind === "angry") {
    return (
      <>
        {[0, 1, 2].map((i) => {
          const t = ((frame + i * 20) % 60) / 60;
          return (
            <div key={i} style={{ position: "absolute", left: px - 120 + i * 90, top: 1240 - t * 200, width: 70, height: 70, borderRadius: "50%", background: "rgba(255,90,90,0.6)", opacity: 1 - t, filter: "blur(4px)" }} />
          );
        })}
      </>
    );
  }
  if (kind === "breathIn" || kind === "breathOut") {
    const inhale = kind === "breathIn";
    const t = (frame % 90) / 90;
    return (
      <>
        <Pop at={4} x={px + 260} y={1180}>{inhale ? ICONS.flower : ICONS.candle}</Pop>
        {[0, 1, 2].map((i) => {
          const u = ((t + i / 3) % 1);
          const x = inhale ? px + 200 - u * 140 : px + 70 + u * 140;
          return <div key={i} style={{ position: "absolute", left: x, top: 1230 + i * 26, width: 46, height: 14, borderRadius: 7, background: "rgba(255,255,255,0.85)", opacity: 1 - Math.abs(u - 0.5) }} />;
        })}
      </>
    );
  }
  if (kind === "waves") {
    return (
      <>
        {Array.from({ length: 8 }).map((_, i) => {
          const t = ((frame + i * 11) % 50) / 50;
          return <div key={i} style={{ position: "absolute", left: 80 + i * 125, top: 1390 - Math.sin(t * Math.PI) * 60, width: 18, height: 18, borderRadius: "50%", background: "rgba(255,255,255,0.9)", opacity: 1 - t }} />;
        })}
      </>
    );
  }
  if (kind === "crayons") {
    return (
      <svg style={{ position: "absolute", left: 380, top: 1580 }} width={320} height={120} viewBox="0 0 320 120">
        <rect x={0} y={40} width={320} height={80} rx={10} fill="#FFFFFF" />
        {["#E63946", "#FFB703", "#2A9D8F", "#4A8FE7", "#9B5DE5"].map((c, i) => (
          <g key={i} transform={`translate(${30 + i * 58} 10) rotate(${-10 + i * 5})`}>
            <rect x={0} y={10} width={22} height={70} rx={4} fill={c} />
            <path d="M0 10 L11 -8 L22 10 Z" fill={c} />
          </g>
        ))}
      </svg>
    );
  }
  if (kind === "shadow") {
    const wob = Math.sin(frame / 10) * 6;
    return (
      <svg style={{ position: "absolute", left: 60, top: 820 }} width={360} height={560} viewBox="0 0 360 560">
        <path d={`M180 40 Q${260 + wob} 60 280 200 L320 520 L40 520 L80 200 Q${100 - wob} 60 180 40 Z`} fill="#141236" opacity={0.75} />
        <circle cx={140} cy={180} r={14} fill="#FFF3B0" opacity={0.85} />
        <circle cx={220} cy={180} r={14} fill="#FFF3B0" opacity={0.85} />
      </svg>
    );
  }
  if (kind === "nightlight") {
    return (
      <>
        <div style={{ position: "absolute", inset: 0, background: "radial-gradient(circle at 18% 62%, rgba(255,214,102,0.45) 0%, rgba(255,214,102,0.12) 35%, rgba(0,0,0,0) 60%)" }} />
        <svg style={{ position: "absolute", left: 120, top: 1100 }} width={120} height={180} viewBox="0 0 120 180">
          <rect x={30} y={100} width={60} height={60} rx={10} fill="#FFFFFF" />
          <path d="M60 10 Q100 40 92 80 Q86 106 60 106 Q34 106 28 80 Q20 40 60 10 Z" fill="#FFE066" />
        </svg>
        <svg style={{ position: "absolute", left: 90, top: 1060 }} width={200} height={380} viewBox="0 0 200 380">
          <rect x={60} y={120} width={20} height={240} fill="#8A5A3B" />
          <rect x={140} y={120} width={20} height={240} fill="#8A5A3B" />
          <rect x={50} y={110} width={120} height={24} rx={8} fill="#8A5A3B" />
          <path d="M70 0 Q110 -10 140 10 L160 120 L50 120 Z" fill="#E76F51" />
        </svg>
      </>
    );
  }
  if (kind === "toys" || kind === "toysTidy") {
    const tidy = kind === "toysTidy";
    const p = Math.min(1, frame / 60);
    const toys = [
      { x: 120, y: 1700, c: "#E63946", t: "ball" },
      { x: 300, y: 1800, c: "#FFB703", t: "block" },
      { x: 760, y: 1760, c: "#2A9D8F", t: "car" },
      { x: 900, y: 1640, c: "#4A8FE7", t: "block" },
      { x: 560, y: 1850, c: "#9B5DE5", t: "ball" },
      { x: 200, y: 1600, c: "#FF7EB6", t: "car" },
    ];
    const box = { x: 860, y: 1560 };
    return (
      <svg style={{ position: "absolute", left: 0, top: 0 }} width={1080} height={1920}>
        {tidy && <rect x={box.x - 110} y={box.y} width={220} height={150} rx={16} fill="#E76F51" />}
        {toys.map((t, i) => {
          const x = tidy ? t.x + (box.x - 60 + (i % 3) * 50 - t.x) * Math.min(1, Math.max(0, p * 6 - i)) : t.x;
          const y = tidy ? t.y + (box.y - 10 - t.y) * Math.min(1, Math.max(0, p * 6 - i)) : t.y;
          if (t.t === "ball") return <circle key={i} cx={x} cy={y} r={34} fill={t.c} stroke="white" strokeWidth={5} />;
          if (t.t === "block") return <rect key={i} x={x - 32} y={y - 32} width={64} height={64} rx={8} fill={t.c} stroke="white" strokeWidth={5} />;
          return (
            <g key={i} transform={`translate(${x} ${y})`}>
              <rect x={-50} y={-24} width={100} height={36} rx={12} fill={t.c} />
              <rect x={-26} y={-44} width={52} height={24} rx={8} fill={t.c} />
              <circle cx={-28} cy={14} r={12} fill="#2B2D42" />
              <circle cx={28} cy={14} r={12} fill="#2B2D42" />
            </g>
          );
        })}
        {tidy && <rect x={box.x - 120} y={box.y + 40} width={240} height={110} rx={16} fill="#F4A261" />}
      </svg>
    );
  }
  if (kind === "veggies") {
    return (
      <svg style={{ position: "absolute", left: 300, top: 1150 }} width={480} height={160} viewBox="0 0 480 160">
        <ellipse cx={240} cy={110} rx={230} ry={46} fill="#FFFFFF" stroke="#E0E0E0" strokeWidth={6} />
        <path d="M90 100 L170 70 L170 92 Z" fill="#FB8500" />
        <path d="M120 96 L200 66 L200 88 Z" fill="#FB8500" />
        <g transform="translate(260 70)">
          <rect x={-8} y={10} width={16} height={30} rx={6} fill="#76C893" />
          <circle cx={-14} cy={4} r={16} fill="#2A9D8F" />
          <circle cx={14} cy={4} r={16} fill="#2A9D8F" />
          <circle cx={0} cy={-8} r={18} fill="#34A0A4" />
        </g>
        {[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={340 + (i % 3) * 22} cy={88 + Math.floor(i / 3) * 18} r={10} fill="#FFD60A" />)}
      </svg>
    );
  }
  if (kind === "vase" || kind === "vaseBroken") {
    const broken = kind === "vaseBroken";
    return (
      <svg style={{ position: "absolute", left: 760, top: broken ? 1560 : 1080 }} width={220} height={260} viewBox="0 0 220 260">
        {!broken && (
          <g>
            <rect x={40} y={200} width={140} height={60} rx={8} fill="#7A4A2A" />
            <path d="M80 200 Q50 140 90 100 L130 100 Q170 140 140 200 Z" fill="#4CC9F0" />
            {[0, 1, 2].map((i) => (
              <g key={i} transform={`translate(${90 + i * 20} ${60 - (i % 2) * 20})`}>
                <circle r={16} fill={["#FF7EB6", "#FFD54A", "#FF8C42"][i]} />
                <circle r={6} fill="#FFFFFF" />
              </g>
            ))}
          </g>
        )}
        {broken && (
          <g>
            <path d="M20 200 L60 170 L70 210 Z" fill="#4CC9F0" />
            <path d="M90 210 L120 180 L140 215 Z" fill="#4CC9F0" />
            <path d="M150 205 L190 190 L180 225 Z" fill="#4CC9F0" />
            <circle cx={60} cy={230} r={14} fill="#FF7EB6" />
            <circle cx={170} cy={240} r={14} fill="#FFD54A" />
          </g>
        )}
      </svg>
    );
  }
  if (kind === "clouds" || kind === "rain" || kind === "lightning") {
    return (
      <>
        <div style={{ position: "absolute", inset: 0, background: "rgba(40,48,72,0.35)" }} />
        {Array.from({ length: 6 }).map((_, i) => (
          <div key={i} style={{ position: "absolute", left: -120 + i * 220 + Math.sin(frame / 30 + i) * 30, top: 60 + (i % 2) * 120, width: 360, height: 200, borderRadius: "50%", background: "rgba(90,98,120,0.9)", filter: "blur(6px)" }} />
        ))}
        {kind !== "clouds" && Array.from({ length: 40 }).map((_, i) => {
          const y = ((frame * 28 + i * 211) % 1900);
          return <div key={i} style={{ position: "absolute", left: (i * 97) % 1080, top: y, width: 5, height: 60, borderRadius: 3, background: "rgba(200,225,255,0.8)", transform: "rotate(12deg)" }} />;
        })}
        {kind === "lightning" && frame % 45 < 5 && <div style={{ position: "absolute", inset: 0, background: "rgba(255,255,255,0.55)" }} />}
        {kind === "lightning" && frame % 45 < 8 && (
          <svg style={{ position: "absolute", left: 640, top: 200 }} width={200} height={600} viewBox="0 0 200 600">
            <path d="M120 0 L40 260 L110 260 L30 600 L180 220 L110 220 L170 0 Z" fill="#FFE066" />
          </svg>
        )}
      </>
    );
  }
  if (kind === "windowRain") {
    return (
      <svg style={{ position: "absolute", left: 120, top: 480 }} width={360} height={420} viewBox="0 0 360 420">
        <rect width={360} height={420} fill="#5C677D" opacity={0.85} />
        {Array.from({ length: 24 }).map((_, i) => {
          const y = (frame * 14 + i * 53) % 440 - 20;
          return <rect key={i} x={(i * 37) % 360} y={y} width={4} height={30} rx={2} fill="#CFE3FF" />;
        })}
        <rect x={174} y={0} width={12} height={420} fill="#FFFFFF" />
        <rect x={0} y={204} width={360} height={12} fill="#FFFFFF" />
      </svg>
    );
  }
  if (kind === "rainbow") {
    const s2 = Math.min(1, frame / 30);
    return (
      <svg style={{ position: "absolute", left: 120, top: 480, opacity: s2 }} width={360} height={420} viewBox="0 0 360 420">
        <rect width={360} height={420} fill="#9ED8FF" />
        {["#E63946", "#FB8500", "#FFD60A", "#2A9D8F", "#4A8FE7", "#9B5DE5"].map((c, i) => (
          <path key={i} d={`M${20 + i * 18} 380 A${160 - i * 18} ${160 - i * 18} 0 0 1 ${340 - i * 18} 380`} stroke={c} strokeWidth={18} fill="none" />
        ))}
        <rect x={174} y={0} width={12} height={420} fill="#FFFFFF" />
        <rect x={0} y={204} width={360} height={12} fill="#FFFFFF" />
      </svg>
    );
  }
  if (kind === "bike" || kind === "bikeRide") {
    let bx = px + 120;
    let by = 1470;
    if (kind === "bikeRide") {
      const from = (pokoFrom ?? pokoX) * 1080;
      const t = Math.min(1, frame / Math.max(1, sceneFrames * 0.6));
      const e = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
      bx = from + (px - from) * e - 130;
      by = 1490;
    }
    const spin = kind === "bikeRide" ? frame * 12 : 0;
    return (
      <svg style={{ position: "absolute", left: bx, top: by }} width={260} height={170} viewBox="0 0 260 170">
        {[50, 210].map((cx) => (
          <g key={cx} transform={`translate(${cx} 120) rotate(${spin})`}>
            <circle r={46} stroke="#2B2D42" strokeWidth={10} fill="none" />
            <path d="M-40 0 L40 0 M0 -40 L0 40" stroke="#8D99AE" strokeWidth={4} />
          </g>
        ))}
        <path d="M50 120 L105 50 L180 50 L210 120 M105 50 L130 120 L50 120 M175 30 L200 30 M180 50 L172 30" stroke="#4A8FE7" strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        <rect x={86} y={34} width={46} height={14} rx={7} fill="#2B2D42" />
      </svg>
    );
  }
  if (kind === "picnic") {
    return (
      <svg style={{ position: "absolute", left: 240, top: 1600 }} width={600} height={220} viewBox="0 0 600 220">
        <path d="M40 60 L560 60 L600 200 L0 200 Z" fill="#E63946" />
        {[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M${40 + i * 87} 60 L${i * 100} 200`} stroke="#FFFFFF" strokeWidth={10} opacity={0.6} />)}
        <circle cx={200} cy={120} r={22} fill="#E63946" stroke="#FFFFFF" strokeWidth={4} />
        <rect x={320} y={96} width={70} height={40} rx={8} fill="#F4D58D" />
        <rect x={430} y={80} width={36} height={56} rx={6} fill="#4CC9F0" />
      </svg>
    );
  }
  if (kind === "litter") {
    return (
      <svg style={{ position: "absolute", left: px + 140, top: 1720 }} width={90} height={110} viewBox="0 0 90 110">
        <g transform="rotate(25 45 55)">
          <rect x={20} y={20} width={50} height={80} rx={6} fill="#FFB703" />
          <rect x={20} y={46} width={50} height={22} fill="#FB8500" />
          <rect x={52} y={2} width={6} height={24} fill="#FFFFFF" />
        </g>
      </svg>
    );
  }
  if (kind === "bins") {
    return (
      <svg style={{ position: "absolute", left: 800, top: 1340 }} width={260} height={260} viewBox="0 0 260 260">
        {[{ x: 10, c: "#3A86FF" }, { x: 135, c: "#2EB872" }].map((b) => (
          <g key={b.x}>
            <rect x={b.x} y={50} width={110} height={190} rx={14} fill={b.c} />
            <rect x={b.x - 6} y={30} width={122} height={30} rx={10} fill={b.c} />
            <path d={`M${b.x + 30} 90 L${b.x + 30} 210 M${b.x + 55} 90 L${b.x + 55} 210 M${b.x + 80} 90 L${b.x + 80} 210`} stroke="#FFFFFF" strokeWidth={6} opacity={0.5} />
          </g>
        ))}
      </svg>
    );
  }
  if (kind === "slide") {
    return (
      <svg style={{ position: "absolute", left: 640, top: 1040 }} width={440} height={620} viewBox="0 0 440 620">
        <rect x={40} y={60} width={18} height={560} fill="#FFB703" />
        <rect x={150} y={60} width={18} height={560} fill="#FFB703" />
        {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={40} y={120 + i * 85} width={128} height={12} rx={6} fill="#FB8500" />)}
        <rect x={30} y={40} width={150} height={30} rx={10} fill="#E63946" />
        <path d="M168 60 Q300 120 330 400 Q350 560 440 600 L440 620 Q330 600 300 420 Q270 150 168 92 Z" fill="#4CC9F0" />
      </svg>
    );
  }
  if (kind === "tapOn" || kind === "tapOff") {
    const on = kind === "tapOn";
    const drip = ((frame % 40) / 40);
    return (
      <svg style={{ position: "absolute", left: 590, top: 1180 }} width={60} height={160} viewBox="0 0 60 160">
        {on && Array.from({ length: 6 }).map((_, i) => (
          <rect key={i} x={20 + Math.sin(frame / 3 + i) * 3} y={((frame * 9 + i * 26) % 150)} width={14} height={22} rx={7} fill="#4FC3F7" />
        ))}
        {on && <rect x={22} y={0} width={10} height={160} fill="#81D4FA" opacity={0.7} />}
        {!on && <ellipse cx={27} cy={10 + drip * 120} rx={6} ry={9} fill="#4FC3F7" opacity={1 - drip} />}
      </svg>
    );
  }
  if (kind === "knock") {
    // Front door at the right edge, with knock lines that pulse.
    const k = (frame % 30) < 15;
    return (
      <svg style={{ position: "absolute", left: 800, top: 1010 }} width={280} height={650} viewBox="0 0 280 650">
        <rect x={40} y={0} width={240} height={650} rx={10} fill="#8A5A3B" stroke="#5E3B24" strokeWidth={10} />
        <rect x={80} y={50} width={160} height={220} rx={8} fill="#A0704C" />
        <rect x={80} y={320} width={160} height={260} rx={8} fill="#A0704C" />
        <circle cx={90} cy={340} r={14} fill="#FFD54A" />
        {k && <path d="M20 250 Q-10 290 20 330 M0 220 Q-40 290 0 360" stroke="#FFD54A" strokeWidth={9} fill="none" strokeLinecap="round" />}
      </svg>
    );
  }
  if (kind === "clock") {
    const shake = Math.sin(frame * 1.5) * 8;
    return (
      <svg style={{ position: "absolute", left: 120, top: 1040, transform: `rotate(${shake}deg)` }} width={180} height={190} viewBox="-90 -100 180 190">
        <circle cx={-46} cy={-62} r={22} fill="#FFB703" />
        <circle cx={46} cy={-62} r={22} fill="#FFB703" />
        <circle r={70} fill="#E63946" />
        <circle r={56} fill="#FFFFFF" />
        <path d="M0 0 L0 -40 M0 0 L28 10" stroke="#2B2D42" strokeWidth={7} strokeLinecap="round" />
        <path d="M-50 70 L-60 86 M50 70 L60 86" stroke="#2B2D42" strokeWidth={8} strokeLinecap="round" />
        <path d="M-96 -20 Q-110 0 -96 20 M96 -20 Q110 0 96 20" stroke="#FFB703" strokeWidth={6} fill="none" />
      </svg>
    );
  }
  if (kind === "breakfast" || kind === "table") {
    const isTable = kind === "table";
    const n = isTable ? Math.min(3, 1 + Math.floor(frame / 25)) : 3;
    return (
      <svg style={{ position: "absolute", left: 160, top: 1140 }} width={760} height={170} viewBox="0 0 760 170">
        {isTable && <rect x={0} y={110} width={760} height={40} rx={10} fill="#8A5A3B" />}
        {Array.from({ length: n }).map((_, i) => (
          <g key={i} transform={`translate(${130 + i * 240} 80)`}>
            <ellipse rx={80} ry={24} fill="#FFFFFF" stroke="#E0E0E0" strokeWidth={5} />
            {!isTable && i === 0 && <rect x={-36} y={-24} width={60} height={34} rx={8} fill="#E9C46A" />}
            {!isTable && i === 1 && (<g><ellipse cx={0} cy={-6} rx={36} ry={16} fill="#FFFFFF" /><circle cx={0} cy={-8} r={12} fill="#FFB703" /></g>)}
            {!isTable && i === 2 && <rect x={-20} y={-60} width={40} height={64} rx={8} fill="#F1FAEE" stroke="#A8DADC" strokeWidth={4} />}
            {isTable && <rect x={96} y={-50} width={30} height={52} rx={6} fill="#A8DADC" />}
          </g>
        ))}
      </svg>
    );
  }
  if (kind === "sneeze") {
    const t = Math.min(1, (frame % 45) / 20);
    return (
      <>
        {Array.from({ length: 14 }).map((_, i) => (
          <div key={i} style={{ position: "absolute", left: px + 60 + t * (120 + (i % 5) * 50), top: 1330 + ((i * 37) % 120) - 60 * t, width: 14, height: 14, borderRadius: "50%", background: "rgba(173,232,244,0.9)", opacity: 1 - t * 0.7 }} />
        ))}
      </>
    );
  }
  if (kind === "fireworks") {
    return (
      <>
        {[0, 1, 2, 3].map((i) => {
          const t = ((frame + i * 17) % 50) / 50;
          const cx = 380 + (i % 2) * 300 + (i > 1 ? 40 : -20);
          const cy = 470 + (i % 2 ? 120 : 0) + (i > 1 ? 160 : 0);
          const c = ["#FFE066", "#FF7EB6", "#4CC9F0", "#90EE90"][i];
          return (
            <svg key={i} style={{ position: "absolute", left: cx - 120, top: cy - 120, opacity: 1 - t }} width={240} height={240} viewBox="-120 -120 240 240">
              {Array.from({ length: 12 }).map((_, k) => {
                const a = (k / 12) * Math.PI * 2;
                return <circle key={k} cx={Math.cos(a) * t * 100} cy={Math.sin(a) * t * 100} r={8 - t * 4} fill={c} />;
              })}
            </svg>
          );
        })}
      </>
    );
  }
  if (kind === "medicine") {
    return (
      <svg style={{ position: "absolute", left: 760, top: 1300 }} width={260} height={260} viewBox="0 0 260 260">
        <rect x={0} y={160} width={260} height={30} rx={8} fill="#8A5A3B" />
        <rect x={40} y={190} width={20} height={70} fill="#8A5A3B" />
        <rect x={200} y={190} width={20} height={70} fill="#8A5A3B" />
        <rect x={90} y={70} width={70} height={92} rx={12} fill="#F4A261" opacity={0.9} />
        <rect x={84} y={50} width={82} height={26} rx={6} fill="#FFFFFF" />
        {[["#E63946", 110, 110], ["#4CC9F0", 136, 128], ["#FFD60A", 116, 140], ["#90EE90", 142, 102]].map(([c, x, y], i) => (
          <ellipse key={i} cx={x as number} cy={y as number} rx={9} ry={6} fill={c as string} />
        ))}
      </svg>
    );
  }
  if (kind === "hotStove") {
    const glow = 0.55 + Math.sin(frame / 5) * 0.2;
    return (
      <svg style={{ position: "absolute", left: 700, top: 1000 }} width={260} height={260} viewBox="0 0 260 260">
        <ellipse cx={120} cy={238} rx={80} ry={14} fill="#FF4D4D" opacity={glow} />
        <rect x={60} y={160} width={120} height={70} rx={14} fill="#6C757D" />
        <rect x={170} y={174} width={70} height={14} rx={7} fill="#495057" />
        {[0, 1, 2].map((i) => {
          const t = ((frame + i * 15) % 45) / 45;
          return <path key={i} d={`M${90 + i * 30} ${150 - t * 120} q-14 -20 0 -40 q14 -20 0 -40`} stroke="#FFFFFF" strokeWidth={8} fill="none" strokeLinecap="round" opacity={(1 - t) * 0.8} />;
        })}
      </svg>
    );
  }
  if (kind === "houseNumber") {
    return (
      <svg style={{ position: "absolute", left: 660, top: 800 }} width={320} height={320} viewBox="0 0 320 320">
        <path d="M20 150 L160 30 L300 150 Z" fill="#E76F51" />
        <rect x={50} y={150} width={220} height={160} fill="#FFE8C7" stroke="#E76F51" strokeWidth={6} />
        <rect x={130} y={210} width={60} height={100} rx={6} fill="#8A5A3B" />
        <circle cx={160} cy={110} r={34} fill="#FFFFFF" stroke="#3B1F5C" strokeWidth={6} />
        <text x={160} y={126} textAnchor="middle" fontFamily="Fredoka, sans-serif" fontWeight={700} fontSize={46} fill="#3B1F5C">5</text>
      </svg>
    );
  }
  if (kind === "seatbelt") {
    return (
      <svg style={{ position: "absolute", left: px - 140, top: 1380 }} width={280} height={260} viewBox="0 0 280 260">
        <path d="M40 0 L250 250" stroke="#2B2D42" strokeWidth={26} strokeLinecap="round" opacity={0.9} />
        <rect x={190} y={190} width={46} height={30} rx={6} fill="#ADB5BD" transform="rotate(48 213 205)" />
      </svg>
    );
  }
  if (kind === "scissors") {
    return (
      <svg style={{ position: "absolute", left: px + 70, top: 1440 }} width={110} height={110} viewBox="-55 -55 110 110">
        <g transform="rotate(30)">
          <circle cx={-16} cy={26} r={13} stroke="#F77F00" strokeWidth={8} fill="none" />
          <circle cx={16} cy={26} r={13} stroke="#F77F00" strokeWidth={8} fill="none" />
          <path d="M-10 14 L16 -44 M10 14 L-16 -44" stroke="#ADB5BD" strokeWidth={8} strokeLinecap="round" />
        </g>
      </svg>
    );
  }
  if (kind === "paperStars") {
    return (
      <>
        {[[640, 840], [760, 760], [880, 860], [700, 960], [840, 990]].map(([x, y], i) => (
          <svg key={i} style={{ position: "absolute", left: x, top: y + Math.sin(frame / 15 + i) * 6 }} width={90} height={90} viewBox="-45 -45 90 90">
            <path d="M0 -40 L12 -12 L40 -12 L18 6 L26 36 L0 18 L-26 36 L-18 6 L-40 -12 L-12 -12 Z" fill={["#FFD60A", "#FF7EB6", "#4CC9F0", "#90EE90", "#F77F00"][i]} />
          </svg>
        ))}
      </>
    );
  }
  if (kind === "socket" || kind === "socketCovered") {
    const covered = kind === "socketCovered";
    return (
      <svg style={{ position: "absolute", left: 120, top: 1220 }} width={240} height={300} viewBox="0 0 240 300">
        <rect x={60} y={20} width={120} height={120} rx={16} fill="#FFFFFF" stroke="#CED4DA" strokeWidth={6} />
        {!covered && (<g><rect x={92} y={56} width={14} height={34} rx={4} fill="#495057" /><rect x={134} y={56} width={14} height={34} rx={4} fill="#495057" /></g>)}
        {covered && <rect x={78} y={44} width={84} height={60} rx={10} fill="#FF8FA3" />}
        {!covered && (<g><path d="M30 290 Q10 200 60 180 Q100 165 90 150" stroke="#2B2D42" strokeWidth={8} fill="none" /><rect x={70} y={140} width={40} height={30} rx={6} fill="#2B2D42" /></g>)}
      </svg>
    );
  }
  if (kind === "tablet") {
    const glow = 0.8 + Math.sin(frame / 4) * 0.2;
    return (
      <svg style={{ position: "absolute", left: px - 70, top: 1490 }} width={140} height={110} viewBox="0 0 140 110">
        <rect x={0} y={0} width={140} height={100} rx={12} fill="#2B2D42" />
        <rect x={10} y={10} width={120} height={80} rx={6} fill="#4CC9F0" opacity={glow} />
        <circle cx={50} cy={50} r={12} fill="#FFD60A" />
        <rect x={74} y={40} width={36} height={20} rx={6} fill="#FF7EB6" />
      </svg>
    );
  }
  if (kind === "umbrella") {
    return (
      <svg style={{ position: "absolute", left: px - 40, top: 1040 }} width={520} height={360} viewBox="0 0 520 360">
        <path d="M20 160 Q20 20 260 20 Q500 20 500 160 Q440 130 380 160 Q320 130 260 160 Q200 130 140 160 Q80 130 20 160 Z" fill="#E63946" />
        <path d="M140 160 Q160 60 260 20 M380 160 Q360 60 260 20" stroke="#B71C1C" strokeWidth={6} fill="none" />
        <path d="M260 160 L260 330 Q260 350 240 350" stroke="#2B2D42" strokeWidth={10} fill="none" strokeLinecap="round" />
      </svg>
    );
  }
  if (kind === "puddle") {
    const r = (frame % 30) / 30;
    return (
      <svg style={{ position: "absolute", left: 560, top: 1560 }} width={420} height={160} viewBox="0 0 420 160">
        <ellipse cx={210} cy={80} rx={200} ry={60} fill="#5C7A99" opacity={0.85} />
        <ellipse cx={210} cy={80} rx={60 + r * 120} ry={18 + r * 36} stroke="#CFE3FF" strokeWidth={4} fill="none" opacity={1 - r} />
      </svg>
    );
  }
  if (kind === "teddy" || kind === "teddyGround") {
    const ground = kind === "teddyGround";
    return (
      <svg style={{ position: "absolute", left: ground ? 700 : px + 70, top: ground ? 1700 : 1460, transform: ground ? "rotate(80deg)" : "none" }} width={120} height={140} viewBox="0 0 120 140">
        <circle cx={30} cy={22} r={16} fill="#C98B5B" />
        <circle cx={90} cy={22} r={16} fill="#C98B5B" />
        <circle cx={60} cy={44} r={34} fill="#D9A066" />
        <ellipse cx={60} cy={104} rx={40} ry={36} fill="#D9A066" />
        <circle cx={48} cy={40} r={4} fill="#2B1B2E" />
        <circle cx={72} cy={40} r={4} fill="#2B1B2E" />
        <ellipse cx={60} cy={54} rx={10} ry={7} fill="#F4D58D" />
        {ground && <ellipse cx={60} cy={110} rx={30} ry={14} fill="#7A5230" opacity={0.6} />}
      </svg>
    );
  }
  if (kind === "seed" || kind === "sprout" || kind === "flowerGrow") {
    const grow = kind === "flowerGrow" ? Math.min(1, frame / 60) : kind === "sprout" ? 0.25 : 0;
    const h = 20 + grow * 220;
    return (
      <svg style={{ position: "absolute", left: px + 120, top: 1350 }} width={240} height={360} viewBox="0 0 240 360">
        <ellipse cx={120} cy={330} rx={100} ry={30} fill="#7A5230" />
        {grow > 0 && (
          <g>
            <rect x={116} y={320 - h} width={8} height={h} fill="#2A9D8F" />
            <ellipse cx={100} cy={320 - h * 0.5} rx={22} ry={10} fill="#52B788" transform={`rotate(-30 100 ${320 - h * 0.5})`} />
            <ellipse cx={140} cy={320 - h * 0.6} rx={22} ry={10} fill="#52B788" transform={`rotate(30 140 ${320 - h * 0.6})`} />
          </g>
        )}
        {grow >= 0.9 && (
          <g transform={`translate(120 ${320 - h})`}>
            {[0, 60, 120, 180, 240, 300].map((r) => <ellipse key={r} rx={14} ry={26} transform={`rotate(${r}) translate(0 -22)`} fill="#FF7EB6" />)}
            <circle r={16} fill="#FFD60A" />
          </g>
        )}
        {grow === 0 && <ellipse cx={120} cy={312} rx={10} ry={7} fill="#E9C46A" />}
      </svg>
    );
  }
  if (kind === "sweets") {
    return (
      <svg style={{ position: "absolute", left: 640, top: 1120 }} width={260} height={140} viewBox="0 0 260 140">
        <path d="M40 130 L60 30 L200 30 L220 130 Z" fill="#FF7EB6" />
        {[["#FFD60A", 90, 20], ["#4CC9F0", 130, 10], ["#90EE90", 170, 22], ["#F77F00", 110, 0]].map(([c, x, y], i) => (
          <g key={i} transform={`translate(${x} ${y})`}>
            <circle r={14} fill={c as string} />
            <path d="M-14 0 L-26 -8 L-26 8 Z M14 0 L26 -8 L26 8 Z" fill={c as string} />
          </g>
        ))}
      </svg>
    );
  }
  if (kind === "fruits") {
    return (
      <svg style={{ position: "absolute", left: 600, top: 1150 }} width={320} height={130} viewBox="0 0 320 130">
        <ellipse cx={160} cy={100} rx={150} ry={30} fill="#FFFFFF" stroke="#E0E0E0" strokeWidth={5} />
        <path d="M40 80 Q100 40 170 70 Q100 60 50 92 Z" fill="#FFD60A" />
        {[0, 1, 2, 3].map((i) => <path key={i} d={`M${190 + i * 28} 92 a18 18 0 0 1 24 0 Z`} fill="#F1FAEE" stroke="#E63946" strokeWidth={4} />)}
      </svg>
    );
  }
  if (kind === "mosquito") {
    const a = frame / 6;
    const x = px + Math.cos(a) * 140;
    const y = 1240 + Math.sin(a * 1.7) * 90;
    return (
      <svg style={{ position: "absolute", left: x - 40, top: y - 30 }} width={80} height={60} viewBox="-40 -30 80 60">
        <ellipse cx={0} cy={0} rx={16} ry={8} fill="#3A3A4A" />
        <ellipse cx={-6} cy={-12} rx={12} ry={7} fill="#DDE6F0" opacity={0.8} transform={`rotate(${Math.sin(frame) * 30} -6 -6)`} />
        <ellipse cx={6} cy={-12} rx={12} ry={7} fill="#DDE6F0" opacity={0.8} transform={`rotate(${-Math.sin(frame) * 30} 6 -6)`} />
        <path d="M14 0 L32 6" stroke="#3A3A4A" strokeWidth={3} />
        <path d="M-6 6 L-14 22 M2 6 L0 24 M8 6 L14 22" stroke="#3A3A4A" strokeWidth={2} />
      </svg>
    );
  }
  if (kind === "pail" || kind === "pailCovered") {
    const covered = kind === "pailCovered";
    return (
      <svg style={{ position: "absolute", left: 760, top: 1480 }} width={220} height={200} viewBox="0 0 220 200">
        <path d="M40 60 L180 60 L160 190 L60 190 Z" fill="#4A8FE7" />
        <ellipse cx={110} cy={60} rx={70} ry={16} fill={covered ? "#2B2D42" : "#5C7A99"} />
        {covered && <rect x={36} y={40} width={148} height={20} rx={8} fill="#2B2D42" />}
        <path d="M40 60 Q110 -20 180 60" stroke="#ADB5BD" strokeWidth={6} fill="none" />
      </svg>
    );
  }
  if (kind === "bags") {
    return (
      <svg style={{ position: "absolute", left: 820, top: 1480 }} width={220} height={180} viewBox="0 0 220 180">
        {[{ x: 10, c: "#F4A261" }, { x: 110, c: "#90BE6D" }].map((b) => (
          <g key={b.x}>
            <rect x={b.x} y={60} width={90} height={110} rx={10} fill={b.c} />
            <path d={`M${b.x + 20} 60 Q${b.x + 45} 20 ${b.x + 70} 60`} stroke={b.c} strokeWidth={10} fill="none" />
            <circle cx={b.x + 30} cy={58} r={14} fill="#E63946" />
            <rect x={b.x + 50} y={36} width={16} height={30} fill="#FFD60A" />
          </g>
        ))}
      </svg>
    );
  }
  if (kind === "crib") {
    return (
      <svg style={{ position: "absolute", left: 380, top: 1300 }} width={320} height={300} viewBox="0 0 320 300">
        <rect x={0} y={120} width={320} height={20} rx={8} fill="#E9C46A" />
        <rect x={0} y={240} width={320} height={20} rx={8} fill="#E9C46A" />
        {Array.from({ length: 9 }).map((_, i) => <rect key={i} x={10 + i * 36} y={120} width={10} height={140} fill="#F4D58D" />)}
        <rect x={0} y={60} width={16} height={240} rx={6} fill="#C98B5B" />
        <rect x={304} y={60} width={16} height={240} rx={6} fill="#C98B5B" />
      </svg>
    );
  }
  if (kind.startsWith("clothes")) {
    const piles = [
      { c: "#E63946", show: kind !== "clothes" },
      { c: "#4A8FE7", show: kind === "clothesBlue" || kind === "clothesMore" },
      { c: "#FFD60A", show: kind === "clothesMore" },
      { c: "#2EB872", show: kind === "clothesMore" },
    ];
    return (
      <svg style={{ position: "absolute", left: 40, top: 1560 }} width={1000} height={260} viewBox="0 0 1000 260">
        <path d="M40 120 L200 120 L180 250 L60 250 Z" fill="#C98B5B" />
        {["#E63946", "#4A8FE7", "#FFD60A", "#2EB872"].map((c, i) => <ellipse key={i} cx={80 + i * 30} cy={115 - (i % 2) * 10} rx={34} ry={18} fill={c} />)}
        {piles.map((p, i) => p.show && (
          <g key={i} transform={`translate(${520 + (i % 2) * 220} ${i < 2 ? 40 : 150})`}>
            <rect x={-70} y={0} width={140} height={30} rx={10} fill={p.c} />
            <rect x={-60} y={-24} width={120} height={28} rx={10} fill={p.c} opacity={0.85} />
          </g>
        ))}
      </svg>
    );
  }
  if (kind === "apples" || kind === "apples10" || kind === "applesCount") {
    const nums = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"];
    const now = sceneStart + frame / fps;
    let n = kind === "apples10" ? 10 : 0;
    if (kind !== "apples10") {
      n = words.filter((w) => nums.includes(norm(w.w)) && w.s <= now).length;
      if (kind === "apples") n = Math.min(5, n);
      n = Math.min(10, n);
    }
    return (
      <svg style={{ position: "absolute", left: 140, top: 820 }} width={800} height={330} viewBox="0 0 800 330">
        {Array.from({ length: n }).map((_, i) => (
          <g key={i} transform={`translate(${80 + (i % 5) * 160} ${80 + Math.floor(i / 5) * 160})`}>
            <circle cx={-14} cy={6} r={36} fill="#E63946" />
            <circle cx={14} cy={6} r={36} fill="#E63946" />
            <path d="M0 -26 Q6 -48 20 -54" stroke="#6D4C41" strokeWidth={6} fill="none" />
            <ellipse cx={22} cy={-44} rx={14} ry={7} fill="#52B788" />
            <circle cx={-18} cy={-8} r={8} fill="#FFFFFF" opacity={0.4} />
          </g>
        ))}
      </svg>
    );
  }
  if (kind === "cookies") {
    return (
      <svg style={{ position: "absolute", left: 620, top: 1150 }} width={320} height={130} viewBox="0 0 320 130">
        <ellipse cx={160} cy={100} rx={150} ry={30} fill="#FFFFFF" stroke="#E0E0E0" strokeWidth={5} />
        {[[80, 80], [130, 70], [180, 82], [230, 72], [150, 50], [200, 48]].map(([x, y], i) => (
          <g key={i}>
            <circle cx={x} cy={y} r={26} fill="#D9A066" />
            <circle cx={x - 8} cy={y - 6} r={4} fill="#5C3D2E" />
            <circle cx={x + 8} cy={y + 4} r={4} fill="#5C3D2E" />
          </g>
        ))}
      </svg>
    );
  }
  if (kind === "cake" || kind === "cakeBite" || kind === "cakeGone") {
    // Grandma's birthday cake on a little table: whole, with a bird-sized bite, or just crumbs.
    const bite = kind === "cakeBite";
    const gone = kind === "cakeGone";
    const flick = Math.sin(frame / 3) * 3;
    return (
      <svg style={{ position: "absolute", left: 620, top: 1150 }} width={320} height={500} viewBox="0 0 320 500">
        <rect x={40} y={250} width={240} height={26} rx={10} fill="#8A5A3B" />
        <rect x={70} y={276} width={22} height={224} fill="#7A4E33" />
        <rect x={228} y={276} width={22} height={224} fill="#7A4E33" />
        <ellipse cx={160} cy={246} rx={120} ry={18} fill="#FFFFFF" stroke="#E0E0E0" strokeWidth={5} />
        {gone ? (
          [[110, 238], [150, 242], [190, 236], [130, 232], [175, 244]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={6} fill="#C68B59" />)
        ) : (
          <g>
            <rect x={70} y={150} width={180} height={90} rx={14} fill="#FF8FB1" />
            <rect x={90} y={90} width={140} height={66} rx={12} fill="#FFC2D4" />
            <path d="M70 172 Q95 190 120 172 Q145 190 170 172 Q195 190 220 172 Q235 184 250 172" stroke="#FFFFFF" strokeWidth={10} fill="none" strokeLinecap="round" />
            {[115, 160, 205].map((x, i) => (
              <g key={i}>
                <rect x={x - 5} y={50} width={10} height={42} rx={4} fill={["#4D7CFE", "#FFD84D", "#5DBB63"][i]} />
                <ellipse cx={x} cy={42 + (i % 2 ? flick : -flick) * 0.3} rx={7} ry={12} fill="#FFB703" />
              </g>
            ))}
            {[100, 140, 180, 220].map((x, i) => <circle key={i} cx={x} cy={210} r={9} fill="#E63946" />)}
            {bite && <path d="M230 90 Q206 108 222 126 Q200 140 226 158 L230 158 Z" fill="#F4D3A0" stroke="#E9B87A" strokeWidth={3} />}
            {bite && [[262, 236], [275, 244], [250, 242]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={5} fill="#FFC2D4" />)}
          </g>
        )}
      </svg>
    );
  }
  if (kind === "castle" || kind === "castleBig" || kind === "castleFallen" || kind === "castleSmall") {
    // A sandcastle on the beach: a little one, a grand one with flags and shells, or a heap after the wave.
    const big = kind === "castleBig";
    const small = kind === "castleSmall";
    const fallen = kind === "castleFallen";
    const sand = "#F2C879", dark = "#D9A84E";
    const wave = Math.sin(frame / 8) * 6;
    return (
      <svg style={{ position: "absolute", left: 560, top: 1290 }} width={440} height={380} viewBox="0 0 440 380">
        <ellipse cx={220} cy={352} rx={210} ry={24} fill={dark} opacity={0.5} />
        {fallen ? (
          <g>
            <path d="M40 350 Q120 250 220 280 Q320 240 400 350 Z" fill={sand} />
            <path d="M150 300 l20 -18 l14 20 Z M260 290 l18 -14 l10 18 Z" fill={dark} />
            <circle cx={120} cy={330} r={9} fill="#FFFFFF" /><circle cx={320} cy={335} r={8} fill="#FFB4C8" />
          </g>
        ) : (
          <g>
            <rect x={small ? 160 : 90} y={small ? 270 : 220} width={small ? 120 : 260} height={small ? 80 : 130} fill={sand} stroke={dark} strokeWidth={5} />
            {(small ? [160, 250] : big ? [70, 175, 280] : [90, 300]).map((x, i) => (
              <g key={i}>
                <rect x={x} y={small ? 220 : big ? (i === 1 ? 70 : 140) : 150} width={small ? 30 : 90} height={small ? 130 : big ? (i === 1 ? 280 : 210) : 200} fill={sand} stroke={dark} strokeWidth={5} />
                {[0, 1, 2].map((k) => (
                  <rect key={k} x={x + k * (small ? 10 : 30)} y={(small ? 205 : big ? (i === 1 ? 50 : 120) : 130)} width={small ? 8 : 22} height={22} fill={sand} stroke={dark} strokeWidth={4} />
                ))}
                {big && <g transform={`translate(${x + 45} ${i === 1 ? 50 : 120})`}><rect x={-3} y={-70} width={6} height={70} fill="#7A4E33" /><path d={`M3 -70 L60 ${-56 + wave} L3 -42 Z`} fill={["#FF5FA2", "#4D7CFE", "#FFD84D"][i]} /></g>}
              </g>
            ))}
            <path d={small ? "M205 350 v-34 a15 15 0 0 1 30 0 v34 Z" : "M190 350 v-60 a30 30 0 0 1 60 0 v60 Z"} fill="#B5813A" />
            {big && [[110, 300, "#FFFFFF"], [330, 300, "#FFB4C8"], [220, 190, "#FFFFFF"], [150, 250, "#FFB4C8"], [290, 250, "#FFFFFF"]].map(([x, y, c], i) => (
              <path key={i} d={`M${x} ${y} l12 -14 l12 14 Z`} fill={c as string} />
            ))}
          </g>
        )}
      </svg>
    );
  }
  return null;
};
