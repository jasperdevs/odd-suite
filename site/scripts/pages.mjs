/** Writes every page as finished HTML, so that it can be read without scripts, and everything search engines ask for. */
import { mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import path from "node:path";

const root = path.resolve(import.meta.dirname, ".."), out = path.join(root, "dist");
const { render, pages, address, family } = await import(pathToFileURL(path.join(root, "dist-server", "server.js")));
const shell = readFileSync(path.join(out, "index.html"), "utf8");
const font = readdirSync(path.join(out, "assets")).find((file) => /^Oddface-Regular.*\.woff2$/.test(file));
if (!font) throw new Error("The font of the headings is not in dist/assets.");
const escape = (text) => text.replace(/&/g, "&amp;").replace(/"/g, "&quot;").replace(/</g, "&lt;");
const at = (page) => address + (page === "/" ? "" : `${page.slice(1)}/`);
const save = (file, text) => { mkdirSync(path.dirname(path.join(out, file)), { recursive: true }); writeFileSync(path.join(out, file), text); };

const things = JSON.stringify({
  "@context": "https://schema.org",
  "@graph": [
    { "@type": "WebSite", name: "OddSuite", url: address, description: pages["/"].about },
    ...family.filter((app) => app.state === "released" || app.state === "web").map((app) => ({
      "@type": "SoftwareApplication", name: app.name, description: app.about, softwareVersion: app.version ?? undefined, applicationCategory: "UtilitiesApplication", url: app.site ?? app.source,
      operatingSystem: app.open ? "Any, in a browser" : "Windows, macOS, Linux", offers: { "@type": "Offer", price: "0", priceCurrency: "USD" },
    })),
  ],
}).replace(/</g, "\\u003c");

function page(route, { title, about }, index = true) {
  const url = at(route);
  const head = [
    `<title>${escape(title)}</title>`,
    `<link rel="preload" as="font" type="font/woff2" crossorigin href="${new URL(address).pathname}assets/${font}" />`,
    `<meta name="description" content="${escape(about)}" />`,
    index ? `<link rel="canonical" href="${url}" />` : `<meta name="robots" content="noindex" />`,
    ...Object.entries({ type: "website", site_name: "OddSuite", title, description: about, url, image: `${address}assets/social.png`, "image:width": "1280", "image:height": "640", "image:alt": "OddSuite, small free apps for Windows, Mac, and Linux" }).map(([k, v]) => `<meta property="og:${k}" content="${escape(v)}" />`),
    `<meta name="twitter:card" content="summary_large_image" />`,
    ...(route === "/" ? [`<script type="application/ld+json">${things}</script>`] : []),
  ].join("\n    ");
  return shell.replace("<!--head-->", () => head).replace("<!--page-->", () => render(route === "/" || !index ? route : `${route}/`));
}

for (const [route, about] of Object.entries(pages)) save(route === "/" ? "index.html" : `${route.slice(1)}/index.html`, page(route, about));
save("404.html", page("/404", { title: "404 - OddSuite", about: "This page doesn't exist." }, false));
save(".nojekyll", "");
save("robots.txt", `User-agent: *\nAllow: /\nSitemap: ${address}sitemap.xml\n`);
save("sitemap.xml", `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${Object.keys(pages).map((p) => `  <url><loc>${at(p)}</loc></url>`).join("\n")}\n</urlset>\n`);
save("site.webmanifest", JSON.stringify({
  name: "OddSuite", description: pages["/"].about, start_url: new URL(address).pathname, display: "browser", theme_color: "#15161a", background_color: "#15161a",
  icons: [192, 512].map((s) => ({ src: `assets/icon-${s}.png`, sizes: `${s}x${s}`, type: "image/png" })),
}, null, 2));
const state = { released: (a) => `released, version ${a.version}`, web: (a) => `runs in the browser, at ${a.open}`, works: () => "in the works, no download yet", coming: () => "coming, no download yet" };
save("llms.txt", `# OddSuite\n\n> ${pages["/"].about}\n\n## Apps\n\n${family.map((a) => `- [${a.name}](${a.site ?? a.source ?? address}): ${a.about} (${state[a.state](a)})`).join("\n")}\n\n## Pages\n\n${Object.entries(pages).map(([p, { title, about }]) => `- [${title}](${at(p)}): ${about}`).join("\n")}\n`);
rmSync(path.join(root, "dist-server"), { recursive: true });
console.log(`${Object.keys(pages).length + 1} pages in site/dist`);
