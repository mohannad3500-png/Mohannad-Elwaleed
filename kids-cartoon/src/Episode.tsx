import { useEffect, useState } from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  Sequence,
  continueRender,
  delayRender,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Background } from "./backgrounds";
import { Bear, Bird, BEARS, Kitten, Mood } from "./characters";
import { Prop } from "./props";
import { SubtitleLine, Word, buildChunks } from "./Subtitles";

export type CastMember = {
  who: string;
  x: number;
  y?: number;
  toX?: number;
  mood?: Mood;
  action?: "walk" | "wave" | "jump" | "fly" | "dance";
  bpm?: number;
  speaking?: boolean;
  hat?: boolean;
  helmet?: boolean;
};
export type IconsProp = { kind: "icons"; items: { icon: string; word: string }[] };
export type SceneScript = { bg: string; cast: CastMember[]; props?: (string | IconsProp)[]; text: string };
export type EpisodeScript = { id: string; title: string; scenes: SceneScript[] };
export type Timing = { duration: number; scenes: { start: number; end: number; words: Word[] }[] };

export const FPS = 30;
const CHAR_GROUND = 1650;
const BEHIND = ["knock", "crib", "pail", "pailCovered", "sweets", "fruits", "cookies", "medicine", "socket", "socketCovered", "houseNumber", "paperStars", "hotStove", "slide", "bins", "picnic", "table", "breakfast", "car", "trafficLight", "trafficLightGreen", "tower", "towerFallen", "vase", "shadow", "windowRain", "rainbow", "veggies", "nightlight"];

const useFont = () => {
  const [handle] = useState(() => delayRender("Loading Fredoka"));
  useEffect(() => {
    const face = new FontFace("Fredoka", `url(${staticFile("fonts/Fredoka.ttf")})`, { weight: "300 700" });
    face
      .load()
      .then((f) => {
        document.fonts.add(f);
        continueRender(handle);
      })
      .catch(() => continueRender(handle));
  }, [handle]);
};

const Character: React.FC<{ c: CastMember; sceneFrames: number; words: Word[]; sceneStart: number; seed: number }> = ({
  c,
  sceneFrames,
  words,
  sceneStart,
  seed,
}) => {
  const frame = useCurrentFrame();
  const walkEnd = Math.max(1, Math.round(sceneFrames * 0.6));
  const moving = c.toX !== undefined;
  const fx = moving
    ? interpolate(frame, [0, walkEnd], [c.x, c.toX as number], {
        extrapolateRight: "clamp",
        easing: Easing.inOut(Easing.quad),
      })
    : c.x;
  const walking = (c.action === "walk" || moving) && frame < walkEnd;
  const now = sceneStart + frame / FPS;
  const talking = !!c.speaking && words.some((w) => now >= w.s && now <= w.e + 0.08);
  const flip = moving && (c.toX as number) < c.x ? -1 : 1;

  if (c.who === "tiki") {
    const y = (c.y ?? 0.5) * 1920 + Math.sin(frame / 9) * 22;
    return (
      <div style={{ position: "absolute", left: fx * 1080 - 100, top: y - 88, transform: `scaleX(-1)` }}>
        <Bird talking={talking} />
      </div>
    );
  }

  if (c.who === "mimi") {
    const hop = walking ? -Math.abs(Math.sin(frame * 0.5)) * 20 : 0;
    return (
      <div style={{ position: "absolute", left: fx * 1080 - 110, top: CHAR_GROUND - 198 + hop, transform: `scaleX(${-flip})` }}>
        <Kitten mood={c.mood} />
      </div>
    );
  }

  const size = BEARS[c.who].size;
  const w = 260 * size;
  const h = 338 * size;
  const bob = walking ? -Math.abs(Math.sin(frame * 0.45)) * 14 : Math.sin(frame / 14 + seed) * 3;
  const jump = c.action === "jump" ? -Math.abs(Math.sin(frame / 9)) * 90 : 0;
  // Dancing: a little hop on every beat and a sway from side to side, in time with the song.
  const dancing = c.action === "dance";
  const beat = dancing ? (now * (c.bpm ?? 100)) / 60 + seed * 0.25 : 0;
  const hop = dancing ? -Math.abs(Math.sin(Math.PI * beat)) * 38 : 0;
  const sway = dancing ? Math.sin((Math.PI * beat) / 2) * 7 : 0;
  return (
    <div
      style={{
        position: "absolute",
        left: fx * 1080 - w / 2,
        top: CHAR_GROUND - h + bob + jump + hop,
        transform: `scaleX(${flip}) rotate(${sway}deg)`,
        transformOrigin: "50% 100%",
      }}
    >
      <Bear who={c.who} mood={c.mood} walking={walking} waving={c.action === "wave" || (dancing && Math.floor(beat / 2) % 2 === 0)} talking={talking} seed={seed} sunHat={c.hat} helmet={c.helmet} />
    </div>
  );
};

// Each new scene comes in with its own transition, in a fixed order, so every cut feels lively.
const TRANSITION = 10;
const WIDE = ["stars", "alarm", "smoke", "hotSun", "clouds", "rain", "lightning", "rainbow", "fireworks", "balloon", "windowRain", "trafficLight", "trafficLightGreen", "clock"];
const transitionStyle = (k: number, frame: number): React.CSSProperties => {
  if (k === 0) return {};
  const p = interpolate(frame, [0, TRANSITION], [0, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  if (p >= 1) return {};
  switch (k % 4) {
    case 1: // wipe from the right
      return { clipPath: `inset(0 0 0 ${(1 - p) * 100}%)` };
    case 2: // iris opening from the middle
      return { clipPath: `circle(${p * 120}% at 50% 62%)` };
    case 3: // slide in
      return { transform: `translateX(${(1 - p) * 100}%)` };
    default: // pop
      return { opacity: p, transform: `scale(${0.82 + 0.18 * p})` };
  }
};

// Soft floating sparkles in front of the scenery, so every shot has a little gentle movement.
const Floaters: React.FC<{ seed: number }> = ({ seed }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {Array.from({ length: 12 }).map((_, i) => {
        const r = (n: number) => ((Math.sin((i + 1) * 12.9898 * n + seed * 78.233) * 43758.5453) % 1 + 1) % 1;
        const x = r(1) * 1080 + Math.sin(frame / (40 + r(2) * 30) + i) * 30;
        const y = ((r(3) * 1500 - frame * (0.6 + r(4) * 0.8)) % 1500 + 1500) % 1500 + 120;
        const size = 10 + r(5) * 18;
        return (
          <div
            key={i}
            style={{
              position: "absolute", left: x, top: y, width: size, height: size, borderRadius: "50%",
              background: "white", opacity: 0.18 + 0.2 * Math.abs(Math.sin(frame / 20 + i)), filter: "blur(1.5px)",
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

const Scene: React.FC<{ s: SceneScript; t: Timing["scenes"][number]; frames: number; k: number }> = ({ s, t, frames, k }) => {
  const frame = useCurrentFrame();
  // A gentle camera: closer on the characters than the full set, slowly pushing in, and leaning towards whoever talks.
  // Scenes with something up in the sky keep a wider shot so it stays in frame.
  const wide = (s.props ?? []).some((p) => typeof p === "string" && WIDE.includes(p));
  const zoom = interpolate(frame, [0, frames], wide ? [1.0, 1.05] : [1.22, 1.3], { extrapolateRight: "clamp" });
  const now = t.start + frame / FPS;
  const speaker = s.cast.find((c) => c.speaking && c.who !== "tiki" && t.words.some((w) => now >= w.s - 0.3 && now <= w.e + 0.3));
  const bears = s.cast.filter((c) => c.who !== "tiki");
  const centre = bears.length ? bears.reduce((a, c) => a + (c.toX ?? c.x), 0) / bears.length : 0.5;
  const target = speaker ? 0.5 * centre + 0.5 * (speaker.toX ?? speaker.x) : centre;
  const focus = Math.min(0.62, Math.max(0.38, target));
  // Draw characters standing further back first.
  // Props that belong in the scenery are drawn behind the characters.
  const isBehind = (p: string | IconsProp) => typeof p === "string" && BEHIND.includes(p);
  const behind = (s.props ?? []).filter(isBehind);
  const front = (s.props ?? []).filter((p) => !isBehind(p));
  const poko = s.cast.find((c) => c.who === "poko");
  const pokoX = poko ? (poko.toX ?? poko.x) : 0.5;
  const cast = [...s.cast].sort((a, b) => (a.who === "tiki" ? 1 : 0) - (b.who === "tiki" ? 1 : 0));
  return (
    <AbsoluteFill style={{ overflow: "hidden", ...transitionStyle(k, frame) }}>
      <AbsoluteFill style={{ transform: `scale(${zoom})`, transformOrigin: `${focus * 100}% 80%` }}>
        <Background kind={s.bg} />
        {behind.map((p, i) => (
          <Prop key={`b${i}`} prop={p} words={t.words} sceneStart={t.start} sceneFrames={frames} pokoX={pokoX} pokoFrom={poko ? poko.x : 0.5} />
        ))}
        {cast.map((c, i) => (
          <Character key={c.who} c={c} sceneFrames={frames} words={t.words} sceneStart={t.start} seed={i * 2} />
        ))}
        {front.map((p, i) => (
          <Prop key={i} prop={p} words={t.words} sceneStart={t.start} sceneFrames={frames} pokoX={pokoX} pokoFrom={poko ? poko.x : 0.5} />
        ))}
      </AbsoluteFill>
      <Floaters seed={k} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 62%, rgba(40,20,70,0.22) 100%)" }} />
    </AbsoluteFill>
  );
};

const pill: React.CSSProperties = {
  fontFamily: "Fredoka, sans-serif", fontWeight: 700, color: "white", borderRadius: 60, border: "8px solid #3B1F5C",
  boxShadow: "0 8px 0 rgba(59,31,92,0.35)", textAlign: "center",
};

// The first seconds: the show's name and today's story, so a scrolling viewer knows at once what they are watching.
const TitleCard: React.FC<{ title: string }> = ({ title }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = spring({ frame, fps, config: { damping: 11, stiffness: 160 } });
  const out = interpolate(frame, [70, 82], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.cubic) });
  return (
    <div style={{ position: "absolute", top: 50, left: 60, right: 60, display: "flex", flexDirection: "column", alignItems: "center", gap: 12,
      transform: `translateY(${-out * 420}px) scale(${0.6 + 0.4 * inP})`, opacity: inP }}>
      <div style={{ ...pill, background: "#FF8A3D", fontSize: 44, padding: "8px 34px", transform: "rotate(-3deg)" }}>Poko &amp; Tiki</div>
      <div style={{ ...pill, background: "#4D7CFE", fontSize: 66, lineHeight: 1.1, padding: "16px 40px" }}>{title}</div>
    </div>
  );
};

// The last seconds: a friendly reminder that there is a new story every day.
const EndCard: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = spring({ frame, fps, config: { damping: 9, stiffness: 170 } });
  const pulse = 1 + Math.abs(Math.sin((Math.PI * frame) / 20)) * 0.04;
  return (
    <div style={{ position: "absolute", top: 60, left: 60, right: 60, display: "flex", justifyContent: "center", transform: `scale(${inP * pulse})` }}>
      <div style={{ ...pill, background: "#FF3B5C", fontSize: 60, lineHeight: 1.1, padding: "18px 44px", transform: "rotate(-2deg)" }}>
        New story every day!
        <div style={{ fontSize: 44, fontWeight: 600, color: "#FFE14D" }}>Subscribe for more</div>
      </div>
    </div>
  );
};

export const Episode: React.FC<{ script: EpisodeScript; timing: Timing }> = ({ script, timing }) => {
  useFont();
  const { fps } = useVideoConfig();
  const chunks = buildChunks(timing.scenes.flatMap((s) => s.words));
  return (
    <AbsoluteFill style={{ backgroundColor: "#7CC8FF" }}>
      {script.scenes.map((s, i) => {
        const t = timing.scenes[i];
        // Each scene starts a moment early so its transition plays over the end of the one before.
        const lead = i === 0 ? 0 : TRANSITION;
        const from = Math.round(t.start * fps) - lead;
        const frames = Math.round(t.end * fps) - from;
        return (
          <Sequence key={i} from={from} durationInFrames={frames}>
            <Scene s={s} t={{ ...t, start: t.start - lead / fps }} frames={frames} k={i} />
          </Sequence>
        );
      })}
      <Audio src={staticFile(`${script.id}/voice.wav`)} />
      {!script.id.startsWith("song") ? (
        <>
          <Sequence from={0} durationInFrames={84}>
            <TitleCard title={script.title} />
          </Sequence>
          <Sequence from={Math.max(0, Math.round(timing.duration * fps) - 75)}>
            <EndCard />
          </Sequence>
        </>
      ) : null}
      {script.id.startsWith("song") ? (
        <div
          style={{
            position: "absolute", top: 150, left: 0, right: 0, display: "flex", justifyContent: "center",
          }}
        >
          <div
            style={{
              background: "#FF5FA2", color: "white", fontFamily: "Fredoka, sans-serif", fontWeight: 700, fontSize: 64,
              padding: "14px 44px", borderRadius: 60, border: "8px solid #3B1F5C", boxShadow: "0 8px 0 rgba(59,31,92,0.35)",
              transform: `rotate(-3deg) scale(${1 + Math.abs(Math.sin((Math.PI * useCurrentFrame()) / 18)) * 0.04})`,
            }}
          >
            Sing along!
          </div>
        </div>
      ) : null}
      {chunks.map((c, i) => {
        const from = Math.round(c.start * fps);
        return (
          <Sequence key={`sub${i}`} from={from} durationInFrames={Math.max(1, Math.round(c.end * fps) - from)}>
            <SubtitleLine chunk={c} fpsStart={from} />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
