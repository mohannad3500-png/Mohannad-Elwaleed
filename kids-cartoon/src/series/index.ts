import type { SeriesScript, SeriesTiming } from "../Series";
import s01e01 from "../../series/s01e01.json";
import s01e01Timing from "./s01e01.timing.json";

// Add each new series episode here after running scripts/voice_series.py for it.
export const SERIES: { script: SeriesScript; timing: SeriesTiming }[] = [
  { script: s01e01 as unknown as SeriesScript, timing: s01e01Timing as unknown as SeriesTiming },
];
