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

const ICONS: Record<string, React.ReactNode> = {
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
};

const Icons: React.FC<{ items: IconsProp["items"]; words: Word[]; sceneStart: number }> = ({ items, words, sceneStart }) => {
  const { fps } = useVideoConfig();
  const n = items.length;
  const gap = n <= 3 ? 280 : 240;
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
}> = ({ prop, words, sceneStart, sceneFrames, pokoX }) => {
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
  return null;
};
