import { useEffect, useRef, useState, type CSSProperties, type ReactNode } from "react";
import { colorOf, family, shapes, wordmarks, type OddApp } from "../data";

/** The logo of an app on its tile. */
export const Tile = ({ of, className = "" }: { of: string; className?: string }) => (
  <svg className={`tile ${className}`} viewBox="0 0 1024 1024" aria-hidden="true"><rect width="1024" height="1024" rx="232" fill={colorOf(of)} /><path fill="#fff" fillRule="evenodd" d={shapes[of]} /></svg>
);

/** Only the shape of a logo, in the color of the text around it. */
export const Shape = ({ of }: { of: string }) => <svg className="shape" viewBox="96 96 832 832" aria-hidden="true"><path fill="currentColor" fillRule="evenodd" d={shapes[of]} /></svg>;

/** A name in the family's font, with the logo as its O. */
export const Name = ({ of }: { of: string }) => <span className="name" dangerouslySetInnerHTML={{ __html: wordmarks[of.toLowerCase()] }} />;

/** The four windows of OddSuite's logo. A light goes from one to the next: that is this site's own movement. */
const panes = [[338, 360], [543, 360], [543, 543], [338, 543]];
export const Lights = () => (
  <svg className="lights" viewBox="96 96 832 832" aria-hidden="true">
    <path fill="currentColor" fillRule="evenodd" d={shapes["odd-suite"]} />
    {panes.map(([x, y], i) => <rect key={i} x={x - 4} y={y - 4} width="151" height="129" rx="22" style={{ "--i": i } as CSSProperties} />)}
  </svg>
);

/** Runs what is in it only while it can be seen. */
export function useSeen<T extends Element>(once = false) {
  const ref = useRef<T>(null);
  const [seen, setSeen] = useState(false);
  useEffect(() => {
    const watcher = new IntersectionObserver(([entry]) => {
      setSeen(entry.isIntersecting);
      if (entry.isIntersecting && once) watcher.disconnect();
    }, { threshold: 0.15 });
    watcher.observe(ref.current!);
    return () => watcher.disconnect();
  }, [once]);
  return [ref, seen] as const;
}

/** Whether the visitor wants nothing to move. */
export function useStill() {
  const [still, setStill] = useState(false);
  useEffect(() => { setStill(window.matchMedia("(prefers-reduced-motion: reduce)").matches); }, []);
  return still;
}

/** The title of a section. A window lights up behind it, once, when it comes into view. */
export function Title({ children }: { children: ReactNode }) {
  const [ref, seen] = useSeen<HTMLHeadingElement>(true);
  return <h2 ref={ref} className={seen ? "title seen" : "title"}><span>{children}</span></h2>;
}

/** Pictures made of windows with and without light. A # is lit, a number is lit in the color of that app, the rest is dark. */
export const pictures = {
  downloads: ["..............", "......##......", "......##......", "....######....", ".....####.....", "......##......", "...########..."],
  design: ["..............", ".00.11.22.33..", ".00.11.22.33..", "..............", ".44.55.66.77..", ".44.55.66.77..", ".............."],
  font: ["....###.......", "...#...#......", "...#...#.####.", "...#####.#..#.", "...#...#.#..#.", "...#...#.####.", ".............."],
  donate: ["....##..##....", "...########...", "...########...", "....######....", ".....####.....", "......##......", ".............."],
  privacy: [".....####.....", "....##..##....", "....##..##....", "...########...", "...###..###...", "...###..###...", "...########..."],
  missing: ["..............", ".#.#.###.#.#..", ".#.#.#.#.#.#..", ".###.#.#.###..", "...#.#.#...#..", "...#.###...#..", ".............."],
} as const;

export function Windows({ picture }: { picture: keyof typeof pictures }) {
  const [ref, seen] = useSeen<HTMLDivElement>();
  return (
    <div ref={ref} className={`windows ${seen ? "" : "unseen"}`} aria-hidden="true">
      {pictures[picture].flatMap((row, y) => [...row].map((c, x) => <i key={`${x} ${y}`} className={c === "." ? "" : "lit"} data-app={family[Number(c)]?.name} style={{ "--d": `${((x + y * 0.8) * 0.09).toFixed(2)}s` } as CSSProperties} />))}
    </div>
  );
}

export function PageHeader({ title, picture, action, children }: { title: string; picture: keyof typeof pictures; action?: ReactNode; children: ReactNode }) {
  return (
    <header className="page-header">
      <div>
        <h1>{title}</h1>
        <p>{children}</p>
        {action}
      </div>
      <Windows picture={picture} />
    </header>
  );
}

/** Where an app can be had. Nothing here that doesn't exist. */
export function AppLinks({ app }: { app: OddApp }) {
  return (
    <>
      {app.site && <a href={app.site}>Website</a>}
      {app.source && <a href={app.source}>Source code</a>}
    </>
  );
}
