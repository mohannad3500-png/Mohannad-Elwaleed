import words from "./words.json";

export type Word = { w: string; s: number; e: number };
export type Chunk = { text: string; start: number; end: number };

const MAX_WORDS = 6;

// Group the narrated words into on-screen chunks of at most 6 words,
// breaking at punctuation and at pauses so each chunk matches what is heard.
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
    let end = g[g.length - 1].e;
    // Hold the chunk until the next one starts if the gap is short, to avoid flicker.
    if (following && following[0].s - end < 0.6) end = following[0].s;
    return { text: g.map((x) => x.w).join(" "), start: g[0].s, end };
  });
};

export const WORDS = words as Word[];
export const CHUNKS = buildChunks(WORDS);
