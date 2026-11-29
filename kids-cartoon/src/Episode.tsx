import { useEffect, useState } from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  Sequence,
  continueRender,
  delayRender,
  interpolate,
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

const Scene: React.FC<{ s: SceneScript; t: Timing["scenes"][number]; frames: number }> = ({ s, t, frames }) => {
  const frame = useCurrentFrame();
  const fade = interpolate(frame, [0, 8], [0, 1], { extrapolateRight: "clamp" });
  const zoom = 1 + (frame / frames) * 0.04;
  // Draw characters standing further back first.
  // Props that belong in the scenery are drawn behind the characters.
  const isBehind = (p: string | IconsProp) => typeof p === "string" && BEHIND.includes(p);
  const behind = (s.props ?? []).filter(isBehind);
  const front = (s.props ?? []).filter((p) => !isBehind(p));
  const poko = s.cast.find((c) => c.who === "poko");
  const pokoX = poko ? (poko.toX ?? poko.x) : 0.5;
  const cast = [...s.cast].sort((a, b) => (a.who === "tiki" ? 1 : 0) - (b.who === "tiki" ? 1 : 0));
  return (
    <AbsoluteFill style={{ opacity: fade, transform: `scale(${zoom})`, transformOrigin: "50% 80%" }}>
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
        const from = Math.round(t.start * fps);
        const frames = Math.round(t.end * fps) - from;
        return (
          <Sequence key={i} from={from} durationInFrames={frames}>
            <Scene s={s} t={t} frames={frames} />
          </Sequence>
        );
      })}
      <Audio src={staticFile(`${script.id}/voice.wav`)} />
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
