import { useEffect, useState } from "react";
import list from "../../data/family.json";
import tokens from "../../design/tokens.json";
import where from "../address.json";

export const address = where.address;
export const repo = "https://github.com/jasperdevs/odd-suite";
export const discord = "https://discord.gg/SbqR2C2wBC";
export const guide = `${repo}/blob/main/design`;

export type System = "windows" | "mac" | "linux";
export type State = "released" | "web" | "works" | "coming";
export interface Program { system: System; chip: "x64" | "arm64"; url: string; mb: number }
/** One measurement: the app first, then what it was measured against. Read from docs-internal/SPEED.md of the app. */
export interface Speed { what: string; runs: { name: string; ms: number }[]; how: string; source: string }
export interface OddApp { name: string; repo: string; about: string; speed: Speed[]; state: State; source: string | null; site: string | null; open: string | null; version: string | null; date: string | null; files: Program[]; stars: number }

/** Made by scripts/update.py from what GitHub says. The README uses the same file. */
export const family = list as OddApp[];
export const released = family.filter((app) => app.state === "released");
/** These run in the browser, so there is nothing to download. */
export const web = family.filter((app) => app.state === "web");
export const here = [...released, ...web];
export const coming = family.filter((app) => !here.includes(app));
/** The apps that have measured how fast they are. */
export const fast = family.filter((app) => app.speed.length > 0);
export const states: Record<State, string> = { released: "Released", web: "In your browser", works: "In the works", coming: "Coming" };

export const systems: System[] = ["windows", "mac", "linux"];
export const systemNames: Record<System, string> = { windows: "Windows", mac: "Mac", linux: "Linux" };
export const chipNames = (system: System, chip: string) => (system === "mac" ? (chip === "arm64" ? "Apple silicon" : "Intel") : chip === "arm64" ? "Arm64" : "x64");

/** The color of every app. In the page itself data-app="OddPDFs" is enough, see design/color.md. */
export const colors: Record<string, { color: string; pale: string }> = tokens.apps;
export const names = [...family.map((app) => app.name), "OddSuite"];
const nameOf = Object.fromEntries([...family.map((app) => [app.repo, app.name]), ["odd-suite", "OddSuite"]]);
export const colorOf = (repo: string) => colors[nameOf[repo]].color;

/** The shape of each logo without its tile, on a square of 1024. */
const files = import.meta.glob<string>("../../logos/*.svg", { query: "?raw", import: "default", eager: true });
export const shapes = Object.fromEntries(Object.entries(files).map(([file, svg]) => [/([\w-]+)\.svg$/.exec(file)![1], /evenodd" d="([^"]+)"/.exec(svg)![1]]));

const marks = import.meta.glob<string>("../../font/wordmarks/*.svg", { query: "?raw", import: "default", eager: true });
export const wordmarks = Object.fromEntries(Object.entries(marks).map(([file, svg]) => [/(\w+)\.svg$/.exec(file)![1], svg.replace(/<title>.*?<\/title>/, "")]));

/** "A, B, and C" */
export const listed = (words: string[]) => (words.length < 3 ? words.join(" and ") : `${words.slice(0, -1).join(", ")}, and ${words.at(-1)}`);

/** The visitor's system. Nothing on a phone, and nothing until the page runs, because the page is made before anyone visits it. */
export function useHere() {
  const [here, setHere] = useState<{ system?: System; chip?: "x64" | "arm64" }>({});
  useEffect(() => {
    const agent = navigator.userAgent;
    if (/Android|iPhone|iPad/i.test(agent)) return;
    const system: System | undefined = /Windows/i.test(agent) ? "windows" : /Macintosh/i.test(agent) && navigator.maxTouchPoints < 2 ? "mac" : /Linux|X11/i.test(agent) ? "linux" : undefined;
    // Every Mac tells websites that it has Intel, so there nobody knows.
    if (system) setHere({ system, chip: system === "mac" ? undefined : /arm64|aarch64/i.test(agent) ? "arm64" : "x64" });
  }, []);
  return here;
}

const what = "Small free apps for Windows, Mac, and Linux that each do one job. Open source, no account, and they work on your own computer.";
export const pages: Record<string, { title: string; about: string }> = {
  "/": { title: "OddSuite - free apps for Windows, Mac, and Linux", about: what },
  "/downloads": { title: "Downloads - OddSuite", about: "Every Odd app that you can use now, for Windows, Mac, Linux, and your browser, and what is in the works." },
  "/design": { title: "Design - OddSuite", about: "How the Odd apps, their websites, and their logos look and speak: colors, sizes, words, and the rules of the logo." },
  "/font": { title: "Oddface, the font - OddSuite", about: "Oddface is the typeface of the Odd family: heavy, square, and a little uneven. Try it here. It is free under the SIL Open Font License." },
  "/donate": { title: "Donate - OddSuite", about: "The Odd apps are free, and donations help keep them that way." },
  "/privacy": { title: "Privacy - OddSuite", about: "This website has no analytics, no cookies, and nothing from anyone else in it." },
};
