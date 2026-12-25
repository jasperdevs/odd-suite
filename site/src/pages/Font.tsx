import { useEffect, useRef, useState, type CSSProperties } from "react";
import otf from "../../../font/Oddface-Regular.otf?url";
import ttf from "../../../font/Oddface-Regular.ttf?url";
import woff2 from "../../../font/Oddface-Regular.woff2?url";
import { colors, names, repo } from "../data";
import { Name, PageHeader, Title } from "../components/Parts";
import { DownloadIcon } from "../components/Icons";

const samples = ["Small free apps", "Take your first screenshot", "0123456789", "Größe, garçon, Łódź", "What's so odd?"];
const rows = ["ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz", "0123456789", ".,:;!?¡¿…'\"‘’“”«»-–()[]{}/\\&@#%*§¶", "+−×÷=<>≤≥~€$£¥¢©®™°←↑→↓✓∞", "ÀÁÂÃÄÅÆÇČĐÉÊËĚĞÍÎİŁÑŇÓÔÖØŐŒŘŚŠŞȘŤȚÚÜŮŰÝŹŻŽÞ", "àáâãäåæçčđéêëěğíîıłñňóôöøőœřśšßşșťțúüůűýźżžþ"];

export default function Font() {
  const [text, setText] = useState(samples[0]);
  const [size, setSize] = useState(112);
  const [ground, setGround] = useState<string | null>("OddSnap");
  const [letter, setLetter] = useState("d");
  const field = useRef<HTMLTextAreaElement>(null);

  // The field is as high as its text.
  useEffect(() => {
    const fit = () => { const f = field.current!; f.style.height = "auto"; f.style.height = `${f.scrollHeight}px`; };
    fit();
    document.fonts.ready.then(fit);
    window.addEventListener("resize", fit);
    return () => window.removeEventListener("resize", fit);
  }, [text, size]);

  return (
    <div className="wrap">
      <PageHeader title="Oddface" picture="font" action={
        <div className="get">
          <a className="button primary" href={ttf} download="Oddface-Regular.ttf"><DownloadIcon />Download TTF</a>
          <a className="button" href={otf} download="Oddface-Regular.otf">OTF</a>
          <a className="button" href={woff2} download="Oddface-Regular.woff2">WOFF2</a>
        </div>
      }>The letters of the OddSnap name, made into a whole typeface: heavy, square, and a little uneven. Free to use for anything.</PageHeader>

      <section className="section try-section">
        <Title>Try it</Title>
        <div className={`try ${ground ? "full on-color" : ""}`} data-app={ground ?? undefined} style={{ "--try": `${size}px` } as CSSProperties}>
          <textarea ref={field} rows={1} value={text} onChange={(e) => setText(e.target.value)} aria-label="Your own text in Oddface" spellCheck={false} placeholder="Type something" />
        </div>
        <div className="try-tools">
          <label>Size <input type="range" min={24} max={220} value={size} onChange={(e) => setSize(Number(e.target.value))} /> <output>{size} px</output></label>
          <div className="grounds" role="group" aria-label="Color">{[...names, null].map((name) => <button key={name ?? "paper"} type="button" aria-pressed={name === ground} aria-label={name ? `The color of ${name}` : "Paper"} title={name ?? "Paper"} onClick={() => setGround(name)} style={{ background: name ? colors[name].color : "var(--band)" }} />)}</div>
          <div className="samples">{samples.map((s) => <button key={s} type="button" aria-pressed={s === text} onClick={() => setText(s)}>{s}</button>)}</div>
        </div>
      </section>

      <section className="section">
        <Title>Thick stems, cut corners</Title>
        <p className="lead">d, S, n, a, and p come from OddSnap's name. The others are drawn after them, so they belong together. No line is quite level.</p>
        <div className="letters">
          <div className="one-letter" aria-live="polite"><span>{letter}</span><small>U+{letter.codePointAt(0)!.toString(16).toUpperCase().padStart(4, "0")}</small></div>
          <div className="all-letters">
            {rows.map((row) => <div key={row}>{[...row].map((c) => <button key={c} type="button" aria-pressed={c === letter} onClick={() => setLetter(c)} onPointerEnter={(e) => { if (e.pointerType === "mouse") setLetter(c); }}>{c}</button>)}</div>)}
          </div>
        </div>
      </section>

      <section className="section">
        <Title>The names</Title>
        <p className="lead">The logo of an app is the O of its name. You find these as SVG <a href={`${repo}/tree/main/font/wordmarks`}>on GitHub</a>.</p>
        <div className="names">{names.map((name) => <i key={name} data-app={name}><Name of={name} /></i>)}</div>
      </section>

      <section className="section split">
        <Title>Good to know</Title>
        <dl className="parts">
          <div><dt>What it is for</dt><dd>Names, headings, and big numbers, from 19 px, as on this page. For text to read we take Onest, which you see here.</dd></div>
          <div><dt>Languages</dt><dd>467 characters, for most languages with Latin letters, from Czech to Vietnamese. There is no Greek and no Cyrillic.</dd></div>
          <div><dt>License</dt><dd><a href={`${repo}/blob/main/font/OFL.txt`}>SIL Open Font License 1.1</a>. Use it for anything, also in things you sell. It may not be sold alone.</dd></div>
          <div><dt>How it is made</dt><dd>By a <a href={`${repo}/tree/main/font/source`}>script</a> from the corners of every letter. It makes them a little uneven, rounds the corners, and measures the space between them.</dd></div>
        </dl>
      </section>
    </div>
  );
}
