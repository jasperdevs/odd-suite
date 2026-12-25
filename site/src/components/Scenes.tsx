import type { CSSProperties, ReactNode } from "react";
import { shapes } from "../data";

/**
 * A small moving picture of what each app does. They are drawn, because most of the apps can't be photographed yet.
 * What stands here is the end of the movement, so without motion each one still tells its story. scenes.css moves it.
 */
// The shades of the app whose part of the page this is in.
const W = "#fff", PALE = "var(--brand-faint)", SOFT = "var(--brand-soft)", MID = "var(--brand-pale)", LIGHT = "var(--brand-light)", DEEP = "var(--brand-dark)", MAIN = "var(--brand-solid)", INK = "#14171a", QUIET = "#59616b";

const Text = ({ x, y, children, size = 15, fill = INK, weight = 550, anchor }: { x: number; y: number; children: ReactNode; size?: number; fill?: string; weight?: number; anchor?: "middle" | "end" }) => (
  <text x={x} y={y} fontSize={size} fill={fill} fontWeight={weight} textAnchor={anchor}>{children}</text>
);
const Mark = ({ of, x, y, size, className, fill = W }: { of: string; x: number; y: number; size: number; className?: string; fill?: string }) => (
  <g transform={`translate(${x} ${y})`}><g className={className}><path transform={`scale(${size / 832}) translate(-512 -512)`} d={shapes[of]} fill={fill} fillRule="evenodd" /></g></g>
);
/** A sheet of paper with a corner folded. */
const Sheet = ({ w = 84, h = 106, fill = W, fold = PALE, children }: { w?: number; h?: number; fill?: string; fold?: string; children?: ReactNode }) => (
  <g transform={`translate(${-w / 2} ${-h / 2})`}>
    <path d={`M8 0H${w - 24}L${w} 24V${h - 8}a8 8 0 0 1-8 8H8a8 8 0 0 1-8-8V8a8 8 0 0 1 8-8Z`} fill={fill} /><path d={`M${w - 24} 0v16a8 8 0 0 0 8 8h16Z`} fill={fold} />
    <g transform={`translate(${w / 2} ${h / 2})`}>{children}</g>
  </g>
);
const Lines = ({ x, y, widths, gap = 15, fill = PALE, h = 7 }: { x: number; y: number; widths: number[]; gap?: number; fill?: string; h?: number }) => <>{widths.map((w, i) => <rect key={i} x={x} y={y + i * gap} width={w} height={h} rx={h / 2} fill={fill} />)}</>;
const Photo = ({ w, h }: { w: number; h: number }) => (
  <g><rect width={w} height={h} rx="6" fill={PALE} /><circle cx={w * 0.72} cy={h * 0.3} r={h * 0.13} fill={W} /><path d={`M0 ${h * 0.85}L${w * 0.32} ${h * 0.42}L${w * 0.56} ${h * 0.7}L${w * 0.72} ${h * 0.55}L${w} ${h * 0.82}V${h - 6}a6 6 0 0 1-6 6H6a6 6 0 0 1-6-6Z`} fill={MID} /></g>
);
const Pointer = ({ className }: { className: string }) => <g className={className}><path d="M0 0v27l6.500-5.500L11 32l5.500-2.400L12 19.500h9Z" fill={INK} stroke={W} strokeWidth="2.200" strokeLinejoin="round" /></g>;
const octave = "CDEFGABC";
const bars = [34, 52, 44, 68, 84, 60];

const scenes: Record<string, ReactNode> = {
  "odd-snap": (
    <>
      <rect x="66" y="38" width="280" height="206" rx="12" fill={W} />
      <Text x={88} y={70} size={17} weight={600}>Third quarter</Text>
      <Lines x={88} y={82} widths={[96]} />
      {bars.map((h, i) => <rect key={i} x={92 + i * 40} y={222 - h * 1.3} width="26" height={h * 1.3} rx="4" fill={i === 4 ? MAIN : PALE} />)}
      <rect className="dim" x="66" y="38" width="280" height="206" rx="12" fill={DEEP} />
      <g className="select"><rect x="196" y="102" width="136" height="130" fill="none" stroke={W} strokeWidth="2.500" /><rect x="196" y="102" width="136" height="130" fill={W} fillOpacity=".2" /></g>
      <Pointer className="snap-pointer" />
      <rect className="flash" width="480" height="300" fill={W} />
      <g className="preview">
        <rect x="300" y="158" width="158" height="122" rx="10" fill={W} stroke={MAIN} strokeWidth="3" />
        {bars.slice(3).map((h, i) => <rect key={i} x={322 + i * 40} y={262 - h} width="28" height={h} rx="4" fill={i === 1 ? MAIN : PALE} />)}
        <circle cx="440" cy="176" r="10" fill={INK} /><path d="m436.500 172.500 7 7m0-7-7 7" stroke={W} strokeWidth="1.800" strokeLinecap="round" />
      </g>
    </>
  ),
  "odd-converter": (
    <>
      <path d="M150 150h180" stroke={LIGHT} strokeWidth="8" strokeLinecap="round" strokeDasharray="1 18" />
      <g transform="translate(92 142)"><g className="goes-in"><Sheet><g transform="translate(-28 -30)"><Photo w={56} h={44} /></g><Text x={0} y={42} size={15} fill={MAIN} weight={650} anchor="middle">HEIC</Text></Sheet></g></g>
      <g transform="translate(388 142)"><g className="comes-out"><Sheet><g transform="translate(-28 -30)"><Photo w={56} h={44} /></g><Text x={0} y={42} size={15} fill={MAIN} weight={650} anchor="middle">JPG</Text></Sheet></g></g>
      <circle cx="240" cy="142" r="70" fill={MAIN} />
      <Mark of="odd-converter" x={240} y={142} size={132} className="convert" />
      <Text x={240} y={256} size={17} fill={PALE} anchor="middle">holiday</Text>
    </>
  ),
  "odd-pdfs": (
    <>
      <rect x="132" y="20" width="216" height="262" rx="10" fill={W} />
      <Text x={156} y={58} size={18} weight={600}>Rental contract</Text>
      <Lines x={156} y={78} widths={[168, 150, 160]} />
      <Text x={156} y={142} size={13} fill={QUIET} weight={400}>Phone 555 0134</Text>
      <Lines x={156} y={156} widths={[164, 120]} />
      <rect className="cover" x="194" y="128" width="70" height="18" rx="3" fill={INK} />
      <path d="M156 252h120" stroke={PALE} strokeWidth="3" strokeLinecap="round" />
      <path className="sign" pathLength={1} d="M164 244c10-26 24-46 26-32s-18 34-8 32 14-22 20-20-6 20 2 18 10-16 16-14 0 14 8 12 10-10 20-10 12 6 24 2" fill="none" stroke={MAIN} strokeWidth="4" strokeLinecap="round" strokeLinejoin="round" />
      <g className="sign-pen"><path d="m0 0 6-16 20-20 10 10-20 20Z" fill={INK} stroke={W} strokeWidth="2" strokeLinejoin="round" /></g>
    </>
  ),
  "odd-clipboard": (
    <>
      <rect x="40" y="38" width="178" height="224" rx="12" fill={W} />
      <Text x={60} y={70} size={17} weight={600}>Letter</Text>
      <Lines x={60} y={84} widths={[136, 110]} />
      <g className="pasted" transform="translate(60 124)"><g className="paste"><Photo w={138} h={86} /></g></g>
      <Lines x={60} y={226} widths={[120, 84]} />
      <g transform="translate(262 38)">
        <rect width="178" height="64" rx="10" fill={W} /><Text x={16} y={29}>See you at eight</Text><Text x={16} y={49} size={12} fill={QUIET} weight={400}>just now</Text>
        <rect y="80" width="178" height="64" rx="10" fill={W} /><g transform="translate(12 92)"><Photo w={62} h={40} /></g><Text x={88} y={109}>Picture</Text><Text x={88} y={129} size={12} fill={QUIET} weight={400}>2m ago</Text>
        <rect y="160" width="178" height="64" rx="10" fill={W} /><rect x="12" y="172" width="40" height="40" rx="8" fill={MAIN} /><Text x={66} y={189}>#0A7D45</Text><Text x={66} y={209} size={12} fill={QUIET} weight={400}>5m ago</Text>
        <rect className="choose" x="-4" y="76" width="186" height="72" rx="13" fill="none" stroke={SOFT} strokeWidth="4" />
      </g>
    </>
  ),
  "odd-zip": (
    <>
      <g transform="translate(112 84)"><g className="squeeze a"><Sheet w={72} h={90}><Lines x={-22} y={-16} widths={[44, 36, 42, 26]} gap={13} /></Sheet></g></g>
      <g transform="translate(240 70)"><g className="squeeze b"><Sheet w={72} h={90}><g transform="translate(-24 -14)"><Photo w={48} h={38} /></g></Sheet></g></g>
      <g transform="translate(368 84)"><g className="squeeze c"><Sheet w={72} h={90}><Lines x={-22} y={-16} widths={[44, 40, 24, 38]} gap={13} /></Sheet></g></g>
      <g transform="translate(240 210)"><g className="zipped">
        <rect x="-70" y="-58" width="140" height="116" rx="14" fill={W} />
        {[-50, -38, -26, -14].map((y, i) => <rect key={y} x={i % 2 ? 0 : -14} y={y} width="14" height="8" rx="2" fill={MAIN} />)}
        <rect x="-13" y="-2" width="26" height="30" rx="7" fill={MAIN} /><rect x="-5" y="8" width="10" height="12" rx="3" fill={W} />
        <Text x={0} y={48} size={14} fill={MAIN} weight={650} anchor="middle">trip.zip</Text>
      </g></g>
    </>
  ),
  "odd-uninstaller": (
    <>
      {([[84, 78], [396, 70], [112, 222], [382, 226], [240, 262]] as const).map(([x, y], i) => (
        <g key={i} className="leftover" style={{ "--i": i } as CSSProperties}>
          <path d={`M240 142L${x} ${y}`} stroke={MID} strokeWidth="3" strokeDasharray="2 9" strokeLinecap="round" />
          <g transform={`translate(${x} ${y})`}>{i % 2 ? <Sheet w={42} h={52}><Lines x={-12} y={-2} widths={[24, 16]} gap={10} h={5} /></Sheet> : <path d="M-28-20h20l7 8h29a5 5 0 0 1 5 5v24a5 5 0 0 1-5 5h-56a5 5 0 0 1-5-5v-32a5 5 0 0 1 5-5Z" fill={SOFT} />}</g>
        </g>
      ))}
      <g transform="translate(240 142)">
        <g className="program"><rect x="-46" y="-46" width="92" height="92" rx="22" fill={W} /><circle r="22" fill={MID} /><rect x="-7" y="-7" width="14" height="14" rx="3" fill={W} /></g>
        <g className="gone"><circle r="44" fill={W} /><path d="m-18 1 13 13 24-27" fill="none" stroke={MAIN} strokeWidth="9" strokeLinecap="round" strokeLinejoin="round" /></g>
      </g>
    </>
  ),
  "odd-voice": (
    <>
      {[22, 46, 70, 38, 88, 60, 96, 52, 78, 40, 64, 30, 18].map((h, i) => <rect key={i} className="loud" style={{ "--i": i } as CSSProperties} x={99 + i * 22} y={92 - h / 2} width="12" height={h} rx="6" fill={i % 3 === 1 ? SOFT : W} />)}
      <rect x="60" y="170" width="360" height="92" rx="12" fill={W} />
      <g className="typed"><Text x={84} y={208} size={20}>The meeting is on Friday.</Text><Text x={84} y={238} size={20}>Bring the plans.</Text></g>
      <rect className="cursor" x="240" y="220" width="2.500" height="24" fill={MAIN} />
    </>
  ),
  "odd-explorer": (
    <>
      <rect x="70" y="24" width="340" height="252" rx="12" fill={W} />
      <rect x="88" y="40" width="304" height="42" rx="9" fill={PALE} fillOpacity=".35" /><circle cx="110" cy="60" r="7" fill="none" stroke={MAIN} strokeWidth="3" /><path d="m115 65 6 6" stroke={MAIN} strokeWidth="3" strokeLinecap="round" />
      <g className="search-word"><Text x={132} y={67} size={18}>invoice</Text></g>
      {["Beach.jpg", "Budget.xlsx", "Notes.txt"].map((name, i) => <g key={name} className="no-match" style={{ "--i": i } as CSSProperties}><rect x="96" y={102 + i * 42} width="22" height="26" rx="4" fill={PALE} /><Text x={132} y={121 + i * 42}>{name}</Text></g>)}
      <g className="match"><rect className="found" x="82" y="92" width="316" height="46" rx="8" fill={PALE} fillOpacity=".6" /><rect x="96" y="102" width="22" height="26" rx="4" fill={MAIN} /><Text x={132} y={121} fill={MAIN} weight={650}>Invoice 2041.pdf</Text></g>
    </>
  ),
  "odd-downloader": (
    <>
      <rect x="70" y="28" width="340" height="52" rx="26" fill={W} />
      <g className="link"><path d="M104 58a8 8 0 0 1 0-8l5-5a8 8 0 0 1 11 11l-2 2m-3-9a8 8 0 0 1 0 8l-5 5a8 8 0 0 1-11-11l2-2" fill="none" stroke={MAIN} strokeWidth="3" strokeLinecap="round" transform="translate(-4 2)" /><Text x={134} y={60} size={17}>https://example.com/video</Text></g>
      <g className="arrive">
        <rect x="140" y="112" width="200" height="126" rx="12" fill={W} /><g transform="translate(152 124)"><Photo w={176} h={102} /></g>
        <circle cx="240" cy="175" r="25" fill={W} /><path d="m233 163 20 12-20 12Z" fill={MAIN} />
      </g>
      <g transform="translate(240 172)"><g className="fetch"><path d="M-16-44h32v40h26L0 44-42-4h26Z" fill={W} stroke={W} strokeWidth="8" strokeLinejoin="round" /></g></g>
      <rect x="140" y="256" width="200" height="10" rx="5" fill={LIGHT} /><rect className="progress" x="140" y="256" width="200" height="10" rx="5" fill={W} />
    </>
  ),
  "odd-keys": (
    <>
      {[...octave].map((letter, i) => <g key={i}><rect x={64 + i * 44} y="172" width="42" height="108" rx="6" fill={W} /><Text x={85 + i * 44} y={268} size={14} fill={QUIET} anchor="middle">{letter}</Text></g>)}
      {[0, 2, 4].map((key, i) => (
        <g key={key} style={{ "--i": i } as CSSProperties}>
          <rect className="falls" x={70 + key * 44} y={[70, 98, 48][i]} width="30" height={[92, 64, 114][i]} rx="7" fill={W} />
          <g className="pressed"><rect x={64 + key * 44} y="172" width="42" height="108" rx="6" fill={MID} /><Text x={85 + key * 44} y={268} size={14} fill={INK} weight={700} anchor="middle">{octave[key]}</Text></g>
        </g>
      ))}
      {[0, 1, 3, 4, 5].map((i) => <path key={i} d={`M${94 + i * 44} 168h26v64a5 5 0 0 1-5 5h-16a5 5 0 0 1-5-5Z`} fill={INK} />)}
    </>
  ),
};

const told: Record<string, string> = {
  "odd-snap": "An area of a chart is selected and becomes a picture",
  "odd-converter": "A HEIC picture goes in and a JPG comes out",
  "odd-pdfs": "A phone number in a contract gets blacked out, then the contract is signed",
  "odd-clipboard": "A picture that was copied earlier is chosen and pasted into a letter",
  "odd-zip": "Three files are squeezed into one ZIP file",
  "odd-uninstaller": "An app disappears together with the files around it",
  "odd-voice": "Spoken words are typed",
  "odd-explorer": "A few letters are typed and only the right file is left",
  "odd-downloader": "A link is pasted and the video arrives",
  "odd-keys": "Three notes fall onto the keys of a piano, and each key is pressed in time",
};

export const Scene = ({ of, playing = true }: { of: string; playing?: boolean }) => (
  <svg className={`scene ${of} ${playing ? "" : "paused"}`} viewBox="0 0 480 300" role="img" aria-label={told[of]}>{scenes[of]}</svg>
);
