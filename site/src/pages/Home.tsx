import { useState, type ReactNode } from "react";
import { Link } from "react-router";
import { chipNames, colors, coming, discord, family, fast, listed, here, names, repo, states, systemNames, systems, useHere, type OddApp } from "../data";
import Field from "../components/Field";
import { ArrowIcon, DownloadIcon, GitHubIcon, systemIcons } from "../components/Icons";
import { AppLinks, Lights, Name, Shape, Tile, Title, useSeen } from "../components/Parts";
import Race from "../components/Race";
import { Scene } from "../components/Scenes";
import Stage from "../components/Stage";

/** The file for the visitor on Windows. Elsewhere it takes a word of help, which is on the downloads page. */
export function DownloadButton({ app }: { app: OddApp }) {
  const { system, chip } = useHere();
  const file = system === "windows" ? app.files.find((f) => f.system === "windows" && f.chip === chip) : undefined;
  return file
    ? <a className="button primary" href={file.url} title={`${app.version} for Windows, ${chipNames("windows", file.chip)}, ${file.mb} MB`}><DownloadIcon />Download</a>
    : <Link className="button primary" to={`/downloads/#${app.repo}`}><DownloadIcon />Download</Link>;
}

export const OpenButton = ({ app }: { app: OddApp }) => <a className="button primary" href={app.open!} aria-label={`Open ${app.name}`}>Open</a>;

function Card({ app }: { app: OddApp }) {
  const [ref, seen] = useSeen<HTMLElement>();
  return (
    <article ref={ref} data-app={app.name}>
      <div className="picture"><Shape of={app.repo} /><Scene of={app.repo} playing={seen} /></div>
      <div className="words">
        <h3><Tile of={app.repo} />{app.name}</h3>
        <p>{app.about}</p>
        <div className="card-links">
          {app.state === "released" ? <DownloadButton app={app} /> : app.open ? <OpenButton app={app} /> : <span className="state">{states[app.state]}</span>}
          <AppLinks app={app} />
        </div>
      </div>
    </article>
  );
}

const facts: { title: string; text: string; picture: ReactNode }[] = [
  { title: "Fast", text: "Half a second to start, and an answer to every click within 0.1. That is the goal, and what we measure is shown here.", picture: <Run /> },
  { title: "Free", text: "No ads and no paid version. Donations help, but nothing waits behind them.", picture: <Beat /> },
  { title: "Open source", text: "The code of every app is public, and so is the code of this website.", picture: <Code /> },
  { title: "Modern", text: "An app that you install takes the fonts, buttons, and colors of your system, light or dark.", picture: <Homes /> },
  { title: "Stays on your computer", text: "No account. Your files stay with you, unless you send them somewhere.", picture: <Monitor /> },
  { title: "In the terminal too", text: "What you install also takes commands, so your scripts can use it as well.", picture: <Prompt /> },
];

const Square = ({ children }: { children: ReactNode }) => <svg viewBox="0 0 100 100" aria-hidden="true"><path fill="currentColor" d="M0 0h100v100H0z" />{children}</svg>;
const Pane = ({ x, y, w = 14, h = 14, className, fill = "#fff", i = 0 }: { x: number; y: number; w?: number; h?: number; className?: string; fill?: string; i?: number }) => <rect x={x} y={y} width={w} height={h} rx="3.500" fill={fill} className={className} style={{ animationDelay: `${i * 0.12}s` }} />;
/* The pictures of the facts are made of windows as well. */
function Run() { return <Square>{[1, 3, 0].map((late, y) => Array.from({ length: 5 }, (_, x) => <Pane key={`${x} ${y}`} x={17 + x * 14} y={26 + y * 18} w={10} h={12} className="write" i={x * (1 + late) + 1} />))}</Square>; }
function Beat() { return <Square><g className="beat">{["01100110", "11111111", "11111111", "01111110", "00111100", "00011000"].flatMap((r, y) => [...r].map((c, x) => c === "1" && <Pane key={`${x} ${y}`} x={16 + x * 8.700} y={24 + y * 8.700} w={7} h={7} />))}</g></Square>; }
function Code() { return <Square>{[[18, 38, 0], [30, 22, 12], [24, 46, 12], [36, 28, 24], [18, 34, 0]].map(([w, w2, x], i) => <g key={i}><Pane x={18 + x} y={20 + i * 13} w={w * 0.6} h={7} fill="var(--brand-pale)" className="write" i={i * 2} /><Pane x={18 + x + w * 0.6 + 5} y={20 + i * 13} w={w2 * 0.7} h={7} className="write" i={i * 2 + 1} /></g>)}</Square>; }
function Monitor() { return <Square><rect x="16" y="20" width="68" height="48" rx="7" fill="none" stroke="#fff" strokeWidth="5" /><path d="M50 68v12M34 81h32" stroke="#fff" strokeWidth="5" strokeLinecap="round" />{[0, 1, 2].map((i) => <Pane key={i} x={27 + i * 17} y={37} className="hop" i={i * 2} />)}</Square>; }
function Homes() { return <Square>{([[20, 3], [38, 9], [56, 14]] as const).map(([y, r], i) => <rect key={i} x={22} y={y} width="56" height="13" rx={r / 2} fill={["#fff", "var(--brand-pale)", "var(--brand-soft)"][i]} className="hop" style={{ animationDelay: `${i * 0.24}s` }} />)}</Square>; }
function Prompt() { return <Square><path d="m22 30 20 20-20 20" fill="none" stroke="#fff" strokeWidth="9" strokeLinecap="round" strokeLinejoin="round" /><Pane x={52} y={62} w={28} h={11} className="blink-on" /></Square>; }

const questions: [string, ReactNode][] = [
  ["What's so odd about them?", "Most apps get more every year: more buttons, more accounts, more ads. These stay small and do one job, which is odd."],
  ["Do I need all of them?", "No. Every app works alone, and none installs another."],
  ["Which ones can I use now?", here.length ? <>{listed(here.map((a) => a.name))}. The others get a button here on the day they are released.</> : "None yet. Each gets a button here on the day it is released."],
  ["When do the others come?", "When they are good. There is no date, but their source code is on GitHub, so you can watch."],
  ["Is there one program that installs everything?", "No. OddSuite is this website, the design, and the font that the apps share. It is not a program."],
  ["Who makes them?", <>The maker of <a href="https://getoddsnap.com/">OddSnap</a>, which was the first of them. The code is public, so you can check it.</>],
  ["How are they paid for?", <>With <Link to="/donate/">donations</Link>. No ads, and nobody gets your data.</>],
  ["Where do I get help?", <>In the <a href={discord}>Discord</a>. It is one server for all apps.</>],
  ["I found a bug. Where do I say it?", "On GitHub, under Issues, in the repository of the app. There it doesn't get lost."],
];

export default function Home() {
  const [at, setAt] = useState(0);
  const [strip, moving] = useSeen<HTMLDivElement>();
  return (
    <>
      <section className="hero on-color" data-app={family[at].name}>
        <div className="ground" aria-hidden="true"><i /><i /><i /><i /></div>
        <div className="bursts" aria-hidden="true"><Lights /><Lights /></div>
        <div className="hero-text">
          <Name of="OddSuite" />
          <h1>Small free apps, one odd family</h1>
          <p>{family.length} apps that each do one job, from screenshots to ZIP files. They have to be fast, free, open source, and modern.</p>
          <div className="get">
            <a className="button primary" href="#apps">See the apps</a>
            <a className="button" href={repo}><GitHubIcon />GitHub</a>
          </div>
          <ul className="systems">{systems.map((s) => <li key={s}>{systemIcons[s]}{systemNames[s]}</li>)}</ul>
        </div>
        <Stage at={at} setAt={setAt} />
        <p className="so-far">{here.length > 0 && <>{listed(here.map((a) => a.name))} {here.length > 1 ? "are" : "is"} here. </>}{coming.length > 0 && <>{coming.length} more {coming.length > 1 ? "are" : "is"} in the works.</>}</p>
      </section>

      <section className="wrap section" id="apps">
        <Title>The apps</Title>
        <div className="apps">{family.map((app) => <Card key={app.repo} app={app} />)}</div>
      </section>

      <div className="band">
        <section className="wrap section">
          <Title>What they all have in common</Title>
          <dl className="facts">
            {facts.map((fact) => <div key={fact.title}><div className="fact-picture">{fact.picture}</div><dt>{fact.title}</dt><dd>{fact.text}</dd></div>)}
          </dl>
          {fast.length > 0 && <div className="races">{fast.map((app) => <Race key={app.repo} speed={app.speed[0]} app={app.name} />)}</div>}
        </section>
      </div>

      <div ref={strip} className={`strip ${moving ? "" : "unseen"}`} aria-hidden="true">
        <div>{[0, 1].map((n) => <span key={n}>{names.map((name) => <i key={name} data-app={name}><Name of={name} /></i>)}</span>)}</div>
      </div>

      <section className="wrap section">
        <Title>Made from the same parts</Title>
        <div className="two">
          <Link to="/design/" className="big-card">
            <div className="swatches" aria-hidden="true">{names.map((name) => <i key={name} style={{ background: colors[name].color }} />)}</div>
            <h3>Design <ArrowIcon /></h3>
            <p>One kind of logo, a color for every app, and short sentences. The whole look is written down for everyone.</p>
          </Link>
          <Link to="/font/" className="big-card">
            <div className="font-picture" aria-hidden="true">Oddface</div>
            <h3>Font <ArrowIcon /></h3>
            <p>The letters of our names, as a typeface of our own. Try it, take it, use it.</p>
          </Link>
        </div>
      </section>

      <section className="wrap section split">
        <Title>Questions</Title>
        <div className="questions">
          {questions.map(([question, answer]) => <details key={question}><summary>{question}</summary><p>{answer}</p></details>)}
        </div>
      </section>

      <Field>
        <h2>Get your first odd app</h2>
        <div className="get">
          <Link className="button primary" to="/downloads/"><DownloadIcon />Downloads</Link>
          <a className="button" href={repo}><GitHubIcon />GitHub</a>
        </div>
      </Field>
    </>
  );
}
