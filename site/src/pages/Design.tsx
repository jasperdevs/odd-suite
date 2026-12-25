import { useState } from "react";
import tokens from "../../../design/tokens.json";
import grid from "../../../design/img/logo-grid.svg?url";
import wrong from "../../../design/img/logo-wrong.svg?url";
import settings from "../../../design/img/windows-settings.svg?url";
import answers from "../../../design/img/windows-answers.svg?url";
import three from "../../../design/img/app-three.webp?url";
import { colors, guide, names, repo, type Speed } from "../data";
import Commands from "../components/Commands";
import Race from "../components/Race";
import { PageHeader, Shape, Title } from "../components/Parts";

/** From core/README.md, "What it brings". */
const walk: Speed = {
  what: "Listing 245,908 files and folders",
  runs: [{ name: "Our part in Rust, 8 threads", ms: 526 }, { name: ".NET 9, 1 thread", ms: 3905 }],
  how: "Measured on December 24, 2026, in C:\\Program Files, with sizes and times. The middle of 5 runs, on an Intel Core Ultra 7 265K with an SSD and Windows 11.",
  source: `${repo}/blob/main/core/README.md#what-it-brings`,
};

const oddsnap = [
  { what: "Choose an area of the screen", line: "OddSnap.exe capture" },
  { what: "Copy text from the screen", line: "OddSnap.exe text" },
  { what: "Edit a picture", line: "OddSnap.exe open photo.png" },
];

function Swatch({ name }: { name: string }) {
  const { color } = colors[name];
  const [copied, setCopied] = useState(false);
  const copy = () => navigator.clipboard.writeText(color).then(() => { setCopied(true); setTimeout(() => setCopied(false), 1400); }, () => {});
  return <li><button type="button" onClick={copy} style={{ background: color }} aria-label={`Copy ${color}, the color of ${name}`}><Shape of={name.replace("Odd", "odd-").toLowerCase()} /></button><b>{name}</b><span aria-live="polite">{copied ? "Copied" : color}</span></li>;
}

const words = [
  ["Effortlessly capture any region with powerful selection tools.", "Drag over what you want."],
  ["Your recording was saved successfully!", "Recording saved"],
  ["Oops! Something went wrong with your camera.", "The camera could not start. The recording goes on without it."],
  ["Are you sure you want to proceed?", "Delete the original too? It still shows what you blacked out."],
];

const more = [
  ["logo.md", "Logo", "The grid, how a thing becomes a burst, and a script that checks yours and makes all icons."],
  ["color.md", "Color", "The shades of every app, light and dark, for websites and for apps."],
  ["type.md", "Type and motion", "Which font goes where, sizes, spaces, corners, icons, movement, and sounds."],
  ["windows.md", "Windows", "Glass, settings, lists, toasts, and questions on Windows, macOS, and Linux."],
  ["website.md", "Website", "The parts, their order, the first screen, and the pictures."],
  ["words.md", "Words", "Ten rules, many examples, and the words that never appear."],
  ["command-line.md", "The command line", "Names, options, errors, JSON, and exit codes that are the same in every app."],
];

export default function Design() {
  const app = tokens.app.text;
  return (
    <div className="wrap">
      <PageHeader title="Design" picture="design" action={<a className="button" href={`${guide}/README.md`}>Read all of it on GitHub</a>}>How every Odd app, website, and logo looks and speaks. This is the short version.</PageHeader>

      <section className="section">
        <Title>One logo, many holes</Title>
        <p className="lead">Every app has the same tile with a white burst on it. The hole in the middle shows what the app is about. The rays, the corners, and the space around are always the same.</p>
        <div className="two paper"><img src={grid} alt="The logo's grid: 108 free at the sides, 157 at the top, a tile corner of 232, and a hole of 328 by 232, on a tile of 1024" loading="lazy" /><img src={wrong} alt="One right logo and nine wrong ones, such as thin rays, an outline, a gradient, and sharp corners" loading="lazy" /></div>
      </section>

      <section className="section">
        <Title>One app, one color</Title>
        <p className="lead">Everything else is white, black, or grey, without gradients. Click a color to copy it.</p>
        <ul className="colors">{names.map((name) => <Swatch key={name} name={name} />)}</ul>
        <p className="quiet after">Each comes in lighter and darker shades for buttons, for text, and for the dark. They are measured, so that everything can be read.</p>
      </section>

      <section className="section">
        <Title>Three fonts</Title>
        <div className="fonts">
          <div><b className="in-oddface">OddMail</b><h3>Oddface</h3><p>For names, headings, and big numbers on a website.</p></div>
          <div><b>Read it here</b><h3>Onest</h3><p>For everything else on a website.</p></div>
          <div><b className="in-system">Open file</b><h3>The font of the system</h3><p>For everything in an app, in {app.small}, {app.text}, {app.subtitle}, and {app.title}.</p></div>
        </div>
      </section>

      <section className="section">
        <Title>The app looks at home</Title>
        <p className="lead">A website has the app's color and plays around. An app is quiet and takes the colors, the corners, and the order of buttons from the system. On a Mac the sidebar and the menus are glass. On Windows and Linux nothing is.</p>
        <img className="wide" src={three} width="1600" height="827" alt="OddSnap's Settings on Windows, macOS, and Linux" loading="lazy" />
        <div className="paper"><img src={settings} alt="The sizes of Settings on the three systems, such as a sidebar of 220 and rows of 68, 37, and 50" loading="lazy" /><img src={answers} alt="Two right questions, with Delete first on Windows and last on Mac and Linux, and a wrong one with Yes and No" loading="lazy" /></div>
      </section>

      <section className="section">
        <Title>Fast is a number</Title>
        <p className="lead">Fast, free, open source, and modern: every app has to be all four. A website shows the first one as a race that plays the measured times. This one is the part that lists folders. Every app can use it.</p>
        <Race speed={walk} />
      </section>

      <section className="section">
        <Title>In the terminal too</Title>
        <p className="lead">What works in the window has to work from a script as well, with the same names for the same things in every app. These are from OddSnap.</p>
        <Commands lines={oddsnap} all="https://github.com/jasperdevs/odd-snap#command-line" />
      </section>

      <section className="section">
        <Title>Short sentences</Title>
        <p className="lead">Say what happens, in everyday words. A joke only about ourselves.</p>
        <table className="words-table"><thead><tr><th>Usual</th><th>Ours</th></tr></thead><tbody>{words.map(([usual, ours]) => <tr key={usual}><td>{usual}</td><td>{ours}</td></tr>)}</tbody></table>
      </section>

      <section className="section">
        <Title>All of it</Title>
        <ul className="guide">{more.map(([file, title, text]) => <li key={file}><a href={`${guide}/${file}`}><h3>{title}</h3><p>{text}</p></a></li>)}</ul>
        <p className="more-links"><a href={`${repo}/blob/main/design/tokens.css`}>tokens.css</a><a href={`${repo}/blob/main/design/tokens.xaml`}>tokens.xaml</a><a href={`${repo}/blob/main/design/tokens.json`}>tokens.json</a><a href={`${guide}/README.md#is-it-finished`}>The checklist</a></p>
      </section>
    </div>
  );
}
