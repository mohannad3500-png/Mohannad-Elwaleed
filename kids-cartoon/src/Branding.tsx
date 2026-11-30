import { useEffect, useState } from "react";
import { AbsoluteFill, continueRender, delayRender, staticFile } from "remotion";
import { Bear, Bird, Kitten } from "./characters";

const useFredoka = () => {
  const [handle] = useState(() => delayRender("font"));
  useEffect(() => {
    const face = new FontFace("Fredoka", `url(${staticFile("fonts/Fredoka.ttf")})`, { weight: "300 700" });
    face.load().then((f) => { document.fonts.add(f); continueRender(handle); }).catch(() => continueRender(handle));
  }, [handle]);
};

const Title: React.FC<{ size: number; children: React.ReactNode; color?: string }> = ({ size, children, color = "white" }) => (
  <div
    style={{
      fontFamily: "Fredoka, sans-serif",
      fontWeight: 700,
      fontSize: size,
      lineHeight: 1.05,
      color,
      WebkitTextStroke: `${size * 0.16}px #3B1F5C`,
      paintOrder: "stroke fill",
      textShadow: `0 ${size * 0.08}px 0 rgba(59,31,92,0.4)`,
      textAlign: "center",
    }}
  >
    {children}
  </div>
);

const Hills: React.FC<{ w: number; h: number }> = ({ w, h }) => (
  <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} style={{ position: "absolute", inset: 0 }}>
    <defs>
      <linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#7CC8FF" />
        <stop offset="1" stopColor="#DDF3FF" />
      </linearGradient>
    </defs>
    <rect width={w} height={h} fill="url(#bsky)" />
    <circle cx={w * 0.85} cy={h * 0.2} r={h * 0.12} fill="#FFD84D" />
    {[0.12, 0.45, 0.7].map((x, i) => (
      <g key={i} transform={`translate(${w * x} ${h * (0.15 + i * 0.07)}) scale(${h / 1440})`}>
        <ellipse cx={0} cy={0} rx={150} ry={70} fill="white" />
        <ellipse cx={110} cy={-30} rx={110} ry={80} fill="white" />
        <ellipse cx={220} cy={6} rx={130} ry={66} fill="white" />
      </g>
    ))}
    <ellipse cx={w * 0.2} cy={h * 0.95} rx={w * 0.55} ry={h * 0.35} fill="#8FD47A" />
    <ellipse cx={w * 0.85} cy={h * 0.98} rx={w * 0.5} ry={h * 0.33} fill="#8FD47A" />
    <rect x={0} y={h * 0.82} width={w} height={h * 0.2} fill="#5BB04B" />
  </svg>
);

export const Logo: React.FC = () => {
  useFredoka();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 40%, #FFE66D 0%, #FFB703 70%)" }}>
      <div style={{ position: "absolute", left: 62, top: 150, transform: "scale(2.6)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood="happy" />
      </div>
      <div style={{ position: "absolute", left: 540, top: 190, transform: "scale(0.95) scaleX(-1)" }}>
        <Bird />
      </div>
    </AbsoluteFill>
  );
};

export const Banner: React.FC = () => {
  useFredoka();
  // YouTube shows only the middle 1546x423 on every device, so everything important sits there.
  return (
    <AbsoluteFill>
      <Hills w={2560} h={1440} />
      <div style={{ position: "absolute", left: 507, top: 520, width: 1546, height: 423, display: "flex", alignItems: "center", justifyContent: "center", gap: 40 }}>
        <div style={{ transform: "scale(1.2)" }}>
          <Bear who="poko" mood="happy" waving />
        </div>
        <div>
          <Title size={180}>Poko &amp; Tiki</Title>
          <Title size={66} color="#FFE14D">Fun stories that teach kids</Title>
          <Title size={66} color="#FFE14D">life &amp; safety skills</Title>
        </div>
        <div style={{ transform: "scale(1.1) scaleX(-1)" }}>
          <Bird />
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const CompilationThumb: React.FC = () => {
  useFredoka();
  return (
    <AbsoluteFill>
      <Hills w={1280} h={720} />
      <div style={{ position: "absolute", left: 40, top: 150, transform: "scale(1.5)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood="happy" waving />
      </div>
      <div style={{ position: "absolute", left: 60, top: 70, transform: "scaleX(-1)" }}>
        <Bird />
      </div>
      <div style={{ position: "absolute", left: 470, right: 30, top: 110 }}>
        <Title size={112}>10 Safety</Title>
        <Title size={112}>Stories</Title>
        <Title size={84} color="#FFE14D">for Kids!</Title>
      </div>
    </AbsoluteFill>
  );
};

export const CompilationThumb2: React.FC = () => {
  useFredoka();
  return (
    <AbsoluteFill>
      <Hills w={1280} h={720} />
      <div style={{ position: "absolute", left: 10, top: 230, transform: "scale(1.25)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood="happy" waving />
      </div>
      <div style={{ position: "absolute", left: 250, top: 320, transform: "scale(1.0)", transformOrigin: "0 0" }}>
        <Bear who="bobo" mood="happy" />
      </div>
      <div style={{ position: "absolute", left: 160, top: 560 }}>
        <Kitten />
      </div>
      <div style={{ position: "absolute", left: 60, top: 60, transform: "scaleX(-1)" }}>
        <Bird />
      </div>
      <div style={{ position: "absolute", left: 520, right: 30, top: 120 }}>
        <Title size={104}>10 More</Title>
        <Title size={104}>Life Lessons</Title>
        <Title size={84} color="#FFE14D">for Kids!</Title>
      </div>
    </AbsoluteFill>
  );
};

export const CompilationThumb3: React.FC = () => {
  useFredoka();
  return (
    <AbsoluteFill>
      <Hills w={1280} h={720} />
      <div style={{ position: "absolute", left: 20, top: 200, transform: "scale(1.35)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood="happy" helmet waving />
      </div>
      <div style={{ position: "absolute", left: 300, top: 330, transform: "scale(1.0)", transformOrigin: "0 0" }}>
        <Bear who="lulu" mood="happy" />
      </div>
      <div style={{ position: "absolute", left: 60, top: 50, transform: "scaleX(-1)" }}>
        <Bird />
      </div>
      <div style={{ position: "absolute", left: 540, right: 30, top: 130 }}>
        <Title size={108}>10 Good</Title>
        <Title size={108}>Habits</Title>
        <Title size={84} color="#FFE14D">for Kids!</Title>
      </div>
    </AbsoluteFill>
  );
};

export const CompilationThumb4: React.FC = () => {
  useFredoka();
  return (
    <AbsoluteFill>
      <Hills w={1280} h={720} />
      <div style={{ position: "absolute", left: 20, top: 200, transform: "scale(1.35)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood="brave" waving />
      </div>
      <div style={{ position: "absolute", left: 300, top: 320, transform: "scale(1.0)", transformOrigin: "0 0" }}>
        <Bear who="bobo" mood="happy" />
      </div>
      <div style={{ position: "absolute", left: 60, top: 50, transform: "scaleX(-1)" }}>
        <Bird />
      </div>
      <div style={{ position: "absolute", left: 540, right: 30, top: 130 }}>
        <Title size={108}>10 Safety</Title>
        <Title size={108}>Lessons</Title>
        <Title size={84} color="#FFE14D">for Kids!</Title>
      </div>
    </AbsoluteFill>
  );
};

export const CompilationThumb5: React.FC = () => {
  useFredoka();
  return (
    <AbsoluteFill>
      <Hills w={1280} h={720} />
      <div style={{ position: "absolute", left: 20, top: 200, transform: "scale(1.35)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood="happy" waving />
      </div>
      <div style={{ position: "absolute", left: 300, top: 330, transform: "scale(1.0)", transformOrigin: "0 0" }}>
        <Bear who="lulu" mood="happy" />
      </div>
      <div style={{ position: "absolute", left: 60, top: 50, transform: "scaleX(-1)" }}>
        <Bird />
      </div>
      <div style={{ position: "absolute", left: 540, right: 30, top: 130 }}>
        <Title size={108}>10 Kind</Title>
        <Title size={108}>Habits</Title>
        <Title size={84} color="#FFE14D">for Kids!</Title>
      </div>
    </AbsoluteFill>
  );
};

export const CompilationThumb6: React.FC = () => {
  useFredoka();
  return (
    <AbsoluteFill>
      <Hills w={1280} h={720} />
      <div style={{ position: "absolute", left: 20, top: 200, transform: "scale(1.35)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood="happy" waving />
      </div>
      <div style={{ position: "absolute", left: 300, top: 300, transform: "scale(1.0)", transformOrigin: "0 0" }}>
        <Bear who="grandma" mood="happy" />
      </div>
      <div style={{ position: "absolute", left: 60, top: 50, transform: "scaleX(-1)" }}>
        <Bird />
      </div>
      <div style={{ position: "absolute", left: 560, right: 30, top: 130 }}>
        <Title size={104}>10 Learning</Title>
        <Title size={104}>Stories</Title>
        <Title size={84} color="#FFE14D">for Kids!</Title>
      </div>
    </AbsoluteFill>
  );
};

export const CompilationThumb7: React.FC = () => {
  useFredoka();
  return (
    <AbsoluteFill>
      <Hills w={1280} h={720} />
      <div style={{ position: "absolute", left: 20, top: 200, transform: "scale(1.35)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood="happy" waving />
      </div>
      <div style={{ position: "absolute", left: 300, top: 300, transform: "scale(1.0)", transformOrigin: "0 0" }}>
        <Bear who="teacher" mood="happy" />
      </div>
      <div style={{ position: "absolute", left: 60, top: 50, transform: "scaleX(-1)" }}>
        <Bird />
      </div>
      <div style={{ position: "absolute", left: 560, right: 30, top: 130 }}>
        <Title size={104}>10 Fun</Title>
        <Title size={104}>Lessons</Title>
        <Title size={84} color="#FFE14D">for Kids!</Title>
      </div>
    </AbsoluteFill>
  );
};

// Thumbnail used for compilation 8 onwards: Poko, one guest and a three-line title.
export const CompilationThumbX: React.FC<{ line1: string; line2: string; guest: string }> = ({ line1, line2, guest }) => {
  useFredoka();
  return (
    <AbsoluteFill>
      <Hills w={1280} h={720} />
      <div style={{ position: "absolute", left: 20, top: 200, transform: "scale(1.35)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood="happy" waving />
      </div>
      <div style={{ position: "absolute", left: 300, top: 310, transform: "scale(1.0)", transformOrigin: "0 0" }}>
        <Bear who={guest} mood="happy" />
      </div>
      <div style={{ position: "absolute", left: 60, top: 50, transform: "scaleX(-1)" }}>
        <Bird />
      </div>
      <div style={{ position: "absolute", left: 560, right: 30, top: 130 }}>
        <Title size={104}>{line1}</Title>
        <Title size={104}>{line2}</Title>
        <Title size={84} color="#FFE14D">for Kids!</Title>
      </div>
    </AbsoluteFill>
  );
};

// One consistent thumbnail style for every long video: Poko's big expressive face, two or three words,
// and the same thick yellow frame every time (only the background colour changes with the theme).
export const FaceThumb: React.FC<{ words: string; mood: "happy" | "sad" | "surprised" | "thinking" | "brave"; bg: string }> = ({ words, mood, bg }) => {
  useFredoka();
  return (
    <AbsoluteFill style={{ background: bg }}>
      <AbsoluteFill style={{ background: "radial-gradient(circle at 30% 45%, rgba(255,255,255,0.45), rgba(255,255,255,0) 60%)" }} />
      <div style={{ position: "absolute", left: -70, top: -40, transform: "scale(3.3)", transformOrigin: "0 0" }}>
        <Bear who="poko" mood={mood} />
      </div>
      <div style={{ position: "absolute", left: 640, right: 50, top: 0, bottom: 0, display: "flex", flexDirection: "column", justifyContent: "center", gap: 6 }}>
        {words.split("\n").map((w, i) => (
          <Title key={i} size={i === 0 ? 150 : 120} color={i === 0 ? "white" : "#FFE14D"}>{w}</Title>
        ))}
      </div>
      <AbsoluteFill style={{ border: "26px solid #FFD23F", boxShadow: "inset 0 0 0 8px #3B1F5C" }} />
    </AbsoluteFill>
  );
};
