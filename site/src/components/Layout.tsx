import { useEffect, useRef, useState } from "react";
import { Link, NavLink, Outlet, useLocation } from "react-router";
import { discord, pages, repo } from "../data";
import { DiscordIcon, GitHubIcon } from "./Icons";
import { Name, Shape } from "./Parts";

const Brand = () => (
  <Link to="/" className="brand" aria-label="OddSuite, home">
    <Shape of="odd-suite" />
    <Name of="OddSuite" />
  </Link>
);

export default function Layout() {
  const { pathname, hash } = useLocation();
  const path = pathname.replace(/(.)\/$/, "$1");
  const main = useRef<HTMLElement>(null);
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const look = () => setScrolled(window.scrollY > 8);
    look();
    window.addEventListener("scroll", look, { passive: true });
    return () => window.removeEventListener("scroll", look);
  }, []);

  useEffect(() => {
    document.title = pages[path]?.title ?? "404 - OddSuite";
    if (!hash) window.scrollTo(0, 0);
  }, [path, hash]);

  return (
    <>
      <button type="button" className="skip" onClick={() => main.current?.focus()}>Skip to content</button>
      <header className={`nav ${path === "/" ? "over" : ""} ${scrolled ? "scrolled" : ""}`}>
        <div className="wrap">
          <Brand />
          <nav aria-label="Pages">
            <NavLink to="/downloads/">Downloads</NavLink>
            <NavLink to="/design/">Design</NavLink>
            <NavLink to="/font/">Font</NavLink>
            <a href={discord} className="wide-only" aria-label="Discord" title="Discord"><DiscordIcon /></a>
            <a href={repo} aria-label="OddSuite on GitHub" title="GitHub"><GitHubIcon /></a>
          </nav>
        </div>
      </header>
      <main ref={main} tabIndex={-1}><Outlet /></main>
      <footer className="footer">
        <div className="wrap">
          <div>
            <Brand />
            <span>Open source under GPL-3.0.</span>
          </div>
          <div>
            <a href={repo}>GitHub</a>
            <a href={discord}>Discord</a>
            <Link to="/donate/">Donate</Link>
            <Link to="/privacy/">Privacy</Link>
          </div>
        </div>
      </footer>
    </>
  );
}
