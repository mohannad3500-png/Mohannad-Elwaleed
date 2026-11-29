import { AbsoluteFill } from "remotion";
import { ICONS } from "./props";

// Contact sheet of every icon, for checking new drawings: npx remotion still iconsheet out/icons.png
export const IconSheet: React.FC = () => (
  <AbsoluteFill style={{ background: "#DDF3FF", display: "flex", flexWrap: "wrap", alignContent: "flex-start", padding: 10 }}>
    {Object.entries(ICONS).map(([k, v]) => (
      <div key={k} style={{ width: 200, height: 230, textAlign: "center", fontSize: 22, fontFamily: "sans-serif" }}>
        {v}
        <div>{k}</div>
      </div>
    ))}
  </AbsoluteFill>
);
