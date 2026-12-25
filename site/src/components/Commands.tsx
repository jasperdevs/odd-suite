import { useState } from "react";

export interface Line { what: string; line: string }

/** Commands to copy. See "On the website" in design/command-line.md. */
export default function Commands({ lines, all }: { lines: Line[]; all: string }) {
  const [copied, setCopied] = useState("");
  const copy = (line: string) => navigator.clipboard.writeText(line).then(() => { setCopied(line); setTimeout(() => setCopied(""), 1400); }, () => {});
  return (
    <div className="commands on-color">
      <ul>
        {lines.map(({ what, line }) => (
          <li key={line}>
            <span>{what}</span>
            <code tabIndex={0}>{line}</code>
            <button type="button" className="button" onClick={() => copy(line)} aria-label={`Copy ${line}`}><span aria-live="polite">{copied === line ? "Copied" : "Copy"}</span></button>
          </li>
        ))}
      </ul>
      <a href={all}>All commands</a>
    </div>
  );
}
