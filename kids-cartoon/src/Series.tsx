import { AbsoluteFill, Audio, Easing, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Background } from "./backgrounds";
import { BEARS, Mood } from "./characters";
import { BEHIND, CastMember, Character, FPS, Floaters, IconsProp, transitionStyle, useFont } from "./Episode";
import { Prop } from "./props";
import type { Word } from "./Subtitles";

// A long, widescreen episode where every character speaks in their own voice.
// The world is still drawn on the 1080x1920 stage the short episodes use; a virtual camera frames it
// in 16:9 and cuts between a wide shot, medium shots and close-ups of whoever is talking.

export type SeriesLine = { who: string; text: string; mood?: Mood; sfx?: string; action?: CastMember["action"] };
export type SeriesScene = { bg: string; cast: CastMember[]; props?: (string | IconsProp)[]; lines: SeriesLine[] };
export type SeriesScript = { id: string; title: string; lesson?: string; scenes: SeriesScene[] };
type LineT = { who: string; s: number; e: number; words: Word[]; mood?: Mood; action?: CastMember["action"] };
type ColdT = { scene: number; start: number; end: number; lines: LineT[]; teaser: LineT | null };
export type SeriesTiming = { duration: number; intro: [number, number]; cold: ColdT | null; title: { s: number; e: number }; scenes: { start: number; end: number; lines: LineT[] }[] };

const W = 1920, H = 1080, STAGE_W = 1080, GROUND = 1650;
const WIDE_S = W / STAGE_W;

type Shot = { s: number; cx: number; cy: number };
const WIDE: Shot = { s: WIDE_S, cx: 540, cy: GROUND - 0.92 * (H / WIDE_S) + H / WIDE_S / 2 };

const clamp = (v: number, a: number, b: number) => Math.min(b, Math.max(a, v));

const charHead = (c: CastMember) => {
  if (c.who === "tiki") return (c.y ?? 0.62) * 1920;
  if (c.who === "mimi") return GROUND - 120;
  return GROUND - 338 * (BEARS[c.who]?.size ?? 1) * 0.62;
};

const shotOn = (c: CastMember, s: number): Shot => {
  const vw = W / s, vh = H / s;
  const x = (c.toX ?? c.x) * STAGE_W;
  return { s, cx: clamp(x, vw / 2, STAGE_W - vw / 2), cy: Math.min(charHead(c) + vh * 0.08, GROUND + 40 - vh / 2) };
};

const twoShot = (a: CastMember, b: CastMember): Shot => {
  const xa = (a.toX ?? a.x) * STAGE_W, xb = (b.toX ?? b.x) * STAGE_W;
  const span = Math.abs(xa - xb) + 420;
  const s = clamp(W / span, WIDE_S, 2.4);
  const vw = W / s, vh = H / s;
  return { s, cx: clamp((xa + xb) / 2, vw / 2, STAGE_W - vw / 2), cy: Math.min((charHead(a) + charHead(b)) / 2 + vh * 0.1, GROUND + 40 - vh / 2) };
};

// Choose a camera set-up for every line, the way a cartoon editor would.
const pickShot = (scene: SeriesScene, li: number): Shot => {
  const line = scene.lines[li];
  const cast = scene.cast.map((c) => (c.who === "tiki" && c.y === undefined ? { ...c, y: 0.62 } : c));
  const sp = cast.find((c) => c.who === line.who);
  if (li === 0 || !sp || cast.length === 1 && li % 3 === 0) return WIDE;
  const prev = scene.lines[li - 1];
  const other = cast.find((c) => c.who === prev.who && c.who !== line.who);
  const pattern = (li * 7 + scene.lines.length) % 5;
  if (line.action || line.sfx) return WIDE;               // big moments play wide
  if (pattern === 0 && other) return twoShot(sp, other);
  if (pattern === 1 || pattern === 3) return shotOn(sp, 2.85); // close-up
  if (pattern === 4 && cast.length > 2) return WIDE;
  return shotOn(sp, 2.25);                                 // medium
};

const SceneView: React.FC<{ sc: SeriesScene; t: SeriesTiming["scenes"][number]; frames: number; k: number }> = ({ sc, t, frames, k }) => {
  const frame = useCurrentFrame();
  const now = t.start + frame / FPS;
  const cast0 = sc.cast.map((c) => (c.who === "tiki" && c.y === undefined ? { ...c, y: 0.62 } : c));
  // current line (or the last one started) decides the camera
  let li = 0;
  t.lines.forEach((l, i) => { if (now >= l.s - 0.05) li = i; });
  const line = t.lines[li];
  const shot = pickShot({ ...sc, cast: cast0 }, li);
  const lineFrames = Math.max(1, (line.e - line.s) * FPS);
  const p = clamp((now - line.s) * FPS / lineFrames, 0, 1);
  const s = shot.s * (1 + 0.035 * p);
  const tx = W / 2 - shot.cx * s, ty = H / 2 - shot.cy * s;
  const allWords = t.lines.flatMap((l) => l.words);
  const cast = cast0.map((c) => {
    const mine = t.lines.filter((l) => l.who === c.who);
    let mood = c.mood;
    mine.forEach((l) => { if (l.mood && now >= l.s) mood = l.mood; });
    const acting = mine.find((l) => l.action && now >= l.s && now <= l.e);
    return { c: { ...c, mood, speaking: true, action: acting ? acting.action : c.action }, words: mine.flatMap((l) => l.words) };
  });
  const isBehind = (pp: string | IconsProp) => typeof pp === "string" && BEHIND.includes(pp);
  const behind = (sc.props ?? []).filter(isBehind);
  const front = (sc.props ?? []).filter((pp) => !isBehind(pp));
  const poko = cast0.find((c) => c.who === "poko");
  const pokoX = poko ? (poko.toX ?? poko.x) : 0.5;
  const order = [...cast].sort((a, b) => (a.c.who === "tiki" ? 1 : 0) - (b.c.who === "tiki" ? 1 : 0));
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#7CC8FF", ...transitionStyle(k, frame) }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, transformOrigin: "0 0", transform: `translate(${tx}px, ${ty}px) scale(${s})` }}>
        <Background kind={sc.bg} />
        {behind.map((pp, i) => (
          <Prop key={`b${i}`} prop={pp} words={allWords} sceneStart={t.start} sceneFrames={frames} pokoX={pokoX} pokoFrom={poko ? poko.x : 0.5} />
        ))}
        {order.map(({ c, words }, i) => (
          <Character key={c.who} c={c} sceneFrames={frames} words={words} sceneStart={t.start} seed={i * 2} />
        ))}
        {front.map((pp, i) => (
          <Prop key={i} prop={pp} words={allWords} sceneStart={t.start} sceneFrames={frames} pokoX={pokoX} pokoFrom={poko ? poko.x : 0.5} />
        ))}
      </div>
      <div style={{ position: "absolute", inset: 0, transform: "scale(1.78)", transformOrigin: "50% 50%", opacity: 0.6 }}>
        <Floaters seed={k} />
      </div>
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 55%, rgba(0,0,0,0) 65%, rgba(40,20,70,0.2) 100%)" }} />
    </AbsoluteFill>
  );
};

const font = "Fredoka, sans-serif";
const pill: React.CSSProperties = {
  fontFamily: font, fontWeight: 700, color: "white", borderRadius: 70, border: "10px solid #3B1F5C",
  boxShadow: "0 10px 0 rgba(59,31,92,0.35)", textAlign: "center",
};

// Stage seen wide, for the intro and end card.
const WideStage: React.FC<{ bg: string; cast: CastMember[] }> = ({ bg, cast }) => (
  <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, transformOrigin: "0 0",
    transform: `translate(${W / 2 - WIDE.cx * WIDE_S}px, ${H / 2 - WIDE.cy * WIDE_S}px) scale(${WIDE_S})` }}>
    <Background kind={bg} />
    {cast.map((c, i) => <Character key={c.who} c={c} sceneFrames={9999} words={[]} sceneStart={0} seed={i * 3} />)}
  </div>
);

const Intro: React.FC<{ frames: number }> = ({ frames }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame: frame - 3, fps, config: { damping: 8, stiffness: 160 } });
  const beat = 1 + Math.abs(Math.sin((Math.PI * frame) / 15)) * 0.05;
  const out = interpolate(frame, [frames - 15, frames], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const dancers: CastMember[] = [
    { who: "poko", x: 0.22, mood: "happy", action: "dance", bpm: 120 },
    { who: "lulu", x: 0.42, mood: "happy", action: "dance", bpm: 120 },
    { who: "bobo", x: 0.62, mood: "happy", action: "dance", bpm: 120 },
    { who: "kai", x: 0.82, mood: "happy", action: "dance", bpm: 120 },
    { who: "tiki", x: 0.5, y: 0.67, action: "fly" },
  ];
  const stars = Array.from({ length: 14 });
  return (
    <AbsoluteFill style={{ opacity: out, overflow: "hidden" }}>
      <WideStage bg="park" cast={dancers} />
      {stars.map((_, i) => {
        const a = (i / stars.length) * Math.PI * 2 + frame / 40;
        const r = 430 + Math.sin(frame / 10 + i) * 30;
        return <div key={i} style={{ position: "absolute", left: W / 2 + Math.cos(a) * r - 20, top: 330 + Math.sin(a) * r * 0.45 - 20,
          fontSize: 46, opacity: pop }}>⭐</div>;
      })}
      <div style={{ position: "absolute", top: 120, left: 0, right: 0, display: "flex", justifyContent: "center",
        transform: `scale(${pop * beat}) rotate(${Math.sin(frame / 12) * 2}deg)` }}>
        <div style={{ ...pill, background: "#FF8A00", fontSize: 150, padding: "10px 70px 22px", WebkitTextStroke: "4px #3B1F5C" }}>
          Poko <span style={{ color: "#FFE14D" }}>&amp;</span> Tiki
        </div>
      </div>
    </AbsoluteFill>
  );
};

// The question that ends the cold open, big on screen so it reads even with the sound off.
const Teaser: React.FC<{ text: string }> = ({ text }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = spring({ frame, fps, config: { damping: 9, stiffness: 170 } });
  return (
    <div style={{ position: "absolute", top: 70, left: 0, right: 0, display: "flex", justifyContent: "center", transform: `scale(${inP}) rotate(-2deg)` }}>
      <div style={{ ...pill, background: "#FF3B5C", fontSize: 84, padding: "16px 56px 24px", maxWidth: 1700, lineHeight: 1.1 }}>{text}</div>
    </div>
  );
};

const TitleCard: React.FC<{ title: string; frames: number }> = ({ title, frames }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = spring({ frame, fps, config: { damping: 10, stiffness: 150 } });
  const out = interpolate(frame, [frames - 10, frames], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 45%, #FFE66D 0%, #FFB703 75%)", opacity: out, alignItems: "center", justifyContent: "center" }}>
      {Array.from({ length: 16 }).map((_, i) => (
        <div key={i} style={{ position: "absolute", left: "50%", top: "45%", width: 2400, height: 90, background: "rgba(255,255,255,0.18)",
          transformOrigin: "0 50%", transform: `rotate(${i * 22.5 + frame * 0.6}deg)` }} />
      ))}
      <div style={{ ...pill, background: "#4D7CFE", fontSize: 120, padding: "24px 80px 34px", maxWidth: 1600, lineHeight: 1.1,
        transform: `scale(${0.5 + 0.5 * inP}) rotate(-2deg)` }}>{title}</div>
    </AbsoluteFill>
  );
};

const EndCard: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = spring({ frame, fps, config: { damping: 9, stiffness: 160 } });
  const wavers: CastMember[] = [
    { who: "poko", x: 0.35, mood: "happy", action: "wave" },
    { who: "lulu", x: 0.65, mood: "happy", action: "wave" },
    { who: "tiki", x: 0.5, y: 0.62, action: "fly" },
  ];
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <WideStage bg="sunset" cast={wavers} />
      <div style={{ position: "absolute", top: 90, left: 0, right: 0, display: "flex", justifyContent: "center", transform: `scale(${inP})` }}>
        <div style={{ ...pill, background: "#FF3B5C", fontSize: 96, padding: "18px 60px 26px", transform: "rotate(-2deg)" }}>
          See you next time!
          <div style={{ fontSize: 60, color: "#FFE14D" }}>Subscribe for new episodes</div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const Series: React.FC<{ script: SeriesScript; timing: SeriesTiming }> = ({ script, timing }) => {
  useFont();
  const introS = Math.round(timing.intro[0] * FPS);
  const introF = Math.round(timing.intro[1] * FPS);
  const cold = timing.cold;
  const coldF = cold ? introS : 0;
  const coldLines = cold ? (cold.teaser ? [...cold.lines, cold.teaser] : cold.lines) : [];
  const firstScene = Math.round(timing.scenes[0].start * FPS);
  const total = Math.ceil(timing.duration * FPS);
  const lastEnd = Math.round(timing.scenes[timing.scenes.length - 1].end * FPS);
  return (
    <AbsoluteFill style={{ backgroundColor: "#7CC8FF" }}>
      {cold ? (
        <Sequence from={0} durationInFrames={coldF}>
          <SceneView sc={{ ...script.scenes[cold.scene], lines: coldLines.map((l) => ({ who: l.who, text: "", action: l.action, sfx: (l as { sfx?: string }).sfx })) }}
            t={{ start: 0, end: cold.end, lines: coldLines }} frames={coldF} k={0} />
          {cold.teaser ? (
            <Sequence from={Math.round(cold.teaser.s * FPS)}><Teaser text={cold.teaser.words.map((w) => w.w).join(" ").replace(/\?.*$/, "?")} /></Sequence>
          ) : null}
        </Sequence>
      ) : null}
      <Sequence from={introS} durationInFrames={introF - introS}><Intro frames={introF - introS} /></Sequence>
      <Sequence from={introF} durationInFrames={firstScene - introF}><TitleCard title={script.title} frames={firstScene - introF} /></Sequence>
      {script.scenes.map((sc, i) => {
        const t = timing.scenes[i];
        const lead = i === 0 ? 0 : 10;
        const from = Math.round(t.start * FPS) - lead;
        const frames = Math.round(t.end * FPS) - from;
        return (
          <Sequence key={i} from={from} durationInFrames={frames}>
            <SceneView sc={sc} t={{ ...t, start: t.start - lead / FPS }} frames={frames} k={i} />
          </Sequence>
        );
      })}
      <Sequence from={lastEnd} durationInFrames={total - lastEnd}><EndCard /></Sequence>
      <Audio src={staticFile(`${script.id}/mix.wav`)} />
    </AbsoluteFill>
  );
};
