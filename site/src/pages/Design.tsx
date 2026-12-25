import { useState } from "react";
import tokens from "../../../design/tokens.json";
import grid from "../../../design/img/logo-grid.svg?url";
import wrong from "../../../design/img/logo-wrong.svg?url";
import settings from "../../../design/img/windows-settings.svg?url";
import answers from "../../../design/img/windows-answers.svg?url";
import three from "../../../design/img/app-three.webp?url";
import { guide, repo } from "../data";
import { PageHeader, Shape, Title } from "../components/Parts";

const blues = [
  ["#0b2fb8", "The family. The logo's tile, the big parts of a website, the main button"],
  ["#08228a", "Pointed at, and around the first screen"],
  ["#1b44d2", "Big shapes on the blue"],
  ["#5b7cf2", "Small marks on the blue"],
  ["#8ea6ff", "Links and the main button in the dark"],
  ["#c3d0ff", "Pale fills"],
  ["#14171a", "Text"],
  ["#ffffff", "Paper, and the logo"],
];

function Swatch({ color, use }: { color: string; use: string }) {
  const [copied, setCopied] = useState(false);
  const copy = () => navigator.clipboard.writeText(color).then(() => { setCopied(true); setTimeout(() => setCopied(false), 1400); }, () => {});
  return <li><button type="button" onClick={copy} style={{ background: color }} className={color === "#ffffff" ? "white" : ""} aria-label={`Copy ${color}`} /><b aria-live="polite">{copied ? "Copied" : color}</b><span>{use}</span></li>;
}

const words = [
  ["Effortlessly capture any region with powerful selection tools.", "Drag over what you want."],
  ["Your recording was saved successfully!", "Recording saved"],
  ["Oops! Something went wrong with your camera.", "The camera could not start. The recording goes on without it."],
  ["Are you sure you want to proceed?", "Delete the original too? It still shows what you blacked out."],
];

const more = [
  ["logo.md", "Logo", "The grid, how a thing becomes a burst, and a script that checks yours and makes all icons."],
  ["color.md", "Color", "Light and dark, for websites and for apps."],
  ["type.md", "Type and motion", "Sizes, spaces, corners, icons, movement, and sounds."],
  ["windows.md", "Windows", "Settings, lists, toasts, and questions on Windows, macOS, and Linux."],
  ["website.md", "Website", "The parts, their order, the first screen, and the pictures."],
  ["words.md", "Words", "Ten rules, many examples, and the words that never appear."],
];

export default function Design() {
  const app = tokens.app.text;
  return (
    <div className="wrap">
      <PageHeader title="Design" picture="design" action={<a className="button" href={`${guide}/README.md`}>Read all of it on GitHub</a>}>How every Odd app, website, and logo looks and speaks. This is the short version.</PageHeader>

      <section className="section">
        <Title>One logo, many holes</Title>
        <p className="lead">Every app has the same blue tile with a white burst on it. The hole in the middle shows what the app is about. The rays, the corners, and the space around are always the same.</p>
        <div className="logo-row" aria-hidden="true">{["odd-snap", "odd-pdfs", "odd-clipboard", "odd-explorer", "odd-suite"].map((name) => <i key={name}><Shape of={name} /></i>)}</div>
        <div className="two paper"><img src={grid} alt="The logo's grid: 108 free at the sides, 157 at the top, a tile corner of 232, and a hole of 328 by 232, on a tile of 1024" loading="lazy" /><img src={wrong} alt="One right logo and nine wrong ones, such as thin rays, an outline, a gradient, and sharp corners" loading="lazy" /></div>
      </section>

      <section className="section">
        <Title>One blue</Title>
        <p className="lead">Blue, white, black, and greys. No gradients. Click a color to copy it.</p>
        <ul className="colors">{blues.map(([color, use]) => <Swatch key={color} color={color} use={use} />)}</ul>
      </section>

      <section className="section">
        <Title>Three fonts</Title>
        <div className="fonts">
          <div><b className="in-oddface">OddMail</b><h3>Oddface</h3><p>For names, very big words, and numbers.</p></div>
          <div><b>Read it here</b><h3>Onest</h3><p>For everything else on a website.</p></div>
          <div><b className="in-system">Open file</b><h3>The font of the system</h3><p>For everything in an app, in {app.small}, {app.text}, {app.subtitle}, and {app.title}.</p></div>
        </div>
      </section>

      <section className="section">
        <Title>The app looks at home</Title>
        <p className="lead">A website is blue and plays around. An app is quiet and takes the colors, the corners, and the order of buttons from the system.</p>
        <img className="wide" src={three} width="1600" height="827" alt="OddSnap's Settings on Windows, macOS, and Linux" loading="lazy" />
        <div className="paper"><img src={settings} alt="The sizes of Settings on the three systems, such as a sidebar of 220 and rows of 68, 37, and 50" loading="lazy" /><img src={answers} alt="Two right questions, with Delete first on Windows and last on Mac and Linux, and a wrong one with Yes and No" loading="lazy" /></div>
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
