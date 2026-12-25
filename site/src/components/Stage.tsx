import { useEffect, useRef, useState, type Dispatch, type SetStateAction } from "react";
import { family, states } from "../data";
import { PauseIcon, PlayIcon } from "./Icons";
import { Name, Tile } from "./Parts";
import { Scene } from "./Scenes";

const ROUND = 7000; // one round of a scene

/** All apps on one stage, which takes the color of the one that is shown. Each shows what it does, then the next one comes. A click on a tile, or an arrow key, picks one. */
export default function Stage({ at, setAt }: { at: number; setAt: Dispatch<SetStateAction<number>> }) {
  const [playing, setPlaying] = useState(false);
  const [round, setRound] = useState(0);
  const [waiting, setWaiting] = useState(false);
  const stage = useRef<HTMLDivElement>(null);
  const tiles = useRef<(HTMLButtonElement | null)[]>([]);
  const app = family[at];

  useEffect(() => { setPlaying(!window.matchMedia("(prefers-reduced-motion: reduce)").matches); }, []);
  useEffect(() => {
    const watcher = new IntersectionObserver(([entry]) => setWaiting(!entry.isIntersecting), { threshold: 0.3 });
    watcher.observe(stage.current!);
    return () => watcher.disconnect();
  }, []);
  useEffect(() => {
    if (!playing || waiting) return;
    const next = setTimeout(() => { setAt((now) => (now + 1) % family.length); setRound((now) => now + 1); }, ROUND);
    return () => clearTimeout(next);
  }, [playing, waiting, round, setAt]);

  const pick = (index: number, focus = false) => {
    const now = (index + family.length) % family.length;
    setAt(now);
    setRound((r) => r + 1);
    if (focus) tiles.current[now]?.focus();
  };

  return (
    <div className="stage" ref={stage}>
      <div className="screen" id="stage-screen" role="tabpanel" aria-labelledby={`tab-${app.repo}`}>
        <div className="shown" key={`${app.repo} ${round}`}>
          <Scene of={app.repo} playing={playing && !waiting} />
          <div className="said">
            <Name of={app.name} />
            <p>{app.about}</p>
          </div>
        </div>
        <button type="button" className="playback" onClick={() => setPlaying((now) => !now)} aria-label={playing ? "Pause the demos" : "Play the demos"} title={playing ? "Pause" : "Play"}>
          {playing ? <PauseIcon /> : <PlayIcon />}
        </button>
      </div>
      <div className="dock" role="tablist" aria-label="The apps">
        {family.map((one, i) => (
          <button
            key={one.repo} id={`tab-${one.repo}`} ref={(button) => { tiles.current[i] = button; }} type="button" role="tab" aria-selected={i === at} aria-controls="stage-screen" tabIndex={i === at ? 0 : -1}
            aria-label={`${one.name}, ${states[one.state].toLowerCase()}`} title={one.name} onClick={() => pick(i)}
            onKeyDown={(e) => { if (e.key === "ArrowRight") pick(at + 1, true); if (e.key === "ArrowLeft") pick(at - 1, true); }}
          >
            <Tile of={one.repo} />
          </button>
        ))}
      </div>
    </div>
  );
}
