import { chipNames, coming, released, states, systemNames, systems, useHere, web, type OddApp, type Program } from "../data";
import { AppLinks, PageHeader, Tile } from "../components/Parts";
import { OpenButton } from "./Home";
import { DownloadIcon, systemIcons } from "../components/Icons";

const day = (date: string) => new Date(date).toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" });

function Released({ app }: { app: OddApp }) {
  const { system: here, chip } = useHere();
  // The visitor's system comes first, and its file gets the full button. Nobody knows a Mac's chip, so there it is both.
  const order = [...systems].sort((a, b) => Number(b === here) - Number(a === here));
  const fits = (file: Program) => file.system === here && (here === "mac" || file.chip === chip);
  return (
    <section className="release" id={app.repo} data-app={app.name}>
      <h2><Tile of={app.repo} />{app.name}<small>{app.version}, {day(app.date!)}</small></h2>
      <p className="quiet">{app.about}</p>
      <div className="release-systems">
        {order.filter((s) => app.files.some((f) => f.system === s)).map((s) => (
          <div key={s}>
            <h3>{systemIcons[s]}{systemNames[s]}</h3>
            <ul>
              {app.files.filter((f) => f.system === s).sort((a, b) => Number(fits(b)) - Number(fits(a)) || (a.chip === "x64" ? -1 : 1)).map((file) => (
                <li key={file.url}>
                  <span>{chipNames(s, file.chip)} <small>{file.mb} MB{fits(file) && here !== "mac" ? " (recommended)" : ""}</small></span>
                  <a className={`button ${fits(file) ? "primary" : ""}`} href={file.url} aria-label={`Download ${app.name} for ${systemNames[s]}, ${chipNames(s, file.chip)}`}><DownloadIcon />Download</a>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </div>
      <p className="more-links"><AppLinks app={app} /><a href={`${app.source}/releases`}>Older versions and what changed</a></p>
    </section>
  );
}

export default function Downloads() {
  return (
    <div className="wrap">
      <PageHeader title="Downloads" picture="downloads">Every app is free, for Windows, Mac, Linux, and your browser.</PageHeader>
      {released.map((app) => <Released key={app.repo} app={app} />)}
      {web.map((app) => (
        <section className="release" key={app.repo} id={app.repo} data-app={app.name}>
          <h2><Tile of={app.repo} />{app.name}</h2>
          <p className="quiet">{app.about} There is nothing to install.</p>
          <div className="get open-it"><OpenButton app={app} /></div>
          <p className="more-links"><AppLinks app={app} /></p>
        </section>
      ))}
      {coming.length > 0 && (
        <section className="release">
          <h2>Not here yet</h2>
          <p className="quiet">These have no release, so there is nothing to download. You can follow them on GitHub.</p>
          <ul className="waiting">
            {coming.map((app) => (
              <li key={app.repo} id={app.repo} data-app={app.name}>
                <Tile of={app.repo} />
                <div><h3>{app.name}</h3><p>{app.about}</p></div>
                <span className="state">{states[app.state]}</span>
                <span className="more-links"><AppLinks app={app} /></span>
              </li>
            ))}
          </ul>
        </section>
      )}
    </div>
  );
}
