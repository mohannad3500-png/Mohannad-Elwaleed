import { spring, useCurrentFrame, useVideoConfig } from "remotion";

export type Word = { w: string; s: number; e: number };
export type Chunk = { words: Word[]; start: number; end: number };

const MAX_WORDS = 6;

// At most 6 words on screen, breaking at punctuation and pauses so the line matches the voice.
export const buildChunks = (list: Word[]): Chunk[] => {
  const groups: Word[][] = [];
  let cur: Word[] = [];
  list.forEach((word, i) => {
    cur.push(word);
    const next = list[i + 1];
    const punct = /[.,?!;:]$/.test(word.w);
    const gap = next !== undefined && next.s - word.e > 0.2;
    if (cur.length === MAX_WORDS || punct || gap || next === undefined) {
      groups.push(cur);
      cur = [];
    }
  });
  return groups.map((g, i) => {
    const following = groups[i + 1];
    let end = g[g.length - 1].e + 0.15;
    if (following && following[0].s - end < 0.6) end = following[0].s;
    return { words: g, start: g[0].s, end };
  });
};

// One subtitle line; the word being spoken right now turns yellow so kids can follow along.
export const SubtitleLine: React.FC<{ chunk: Chunk; fpsStart: number }> = ({ chunk, fpsStart }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const now = fpsStart / fps + frame / fps;
  const pop = spring({ frame, fps, config: { damping: 13, stiffness: 230, mass: 0.6 } });
  return (
    <div
      style={{
        position: "absolute",
        top: 390,
        left: 70,
        right: 70,
        textAlign: "center",
        fontFamily: "Fredoka, sans-serif",
        fontWeight: 650,
        fontSize: 92,
        lineHeight: 1.12,
        transform: `scale(${0.85 + pop * 0.15})`,
        WebkitTextStroke: "16px #3B1F5C",
        paintOrder: "stroke fill",
        textShadow: "0 8px 0 rgba(59,31,92,0.35)",
      }}
    >
      <span
        style={{
          display: "inline-block", background: "rgba(59,31,92,0.78)", borderRadius: 48, padding: "14px 34px 20px",
          boxShadow: "0 10px 30px rgba(59,31,92,0.25)",
        }}
      >
      {chunk.words.map((w, i) => (
        <span key={i} style={{ color: now >= w.s && now < w.e + 0.05 ? "#FFE14D" : "white" }}>
          {w.w}
          {i < chunk.words.length - 1 ? " " : ""}
        </span>
      ))}
      </span>
    </div>
  );
};
