# Type, spacing, icons, motion, sounds

## Three fonts

| Font | For | Never for |
|---|---|---|
| **[Oddface](../font/README.md)** | on the website every `h1`, `h2`, and `h3`, the titles of the small facts, every big number, and the name | text, buttons, menus, anything under 19 px, and the windows of the app |
| **Onest** | everything else on the website: text, buttons, menus, tabs, tables, questions, a `small` inside a heading | headings, the app |
| **The system's own** | everything in the app, titles of pages too: Segoe UI Variable, San Francisco, Adwaita Sans | the website, except in languages Onest doesn't have |

![The same three parts, right and wrong](img/type-headings.webp)

It is the same on every site since December 24, 2026, and OddSnap's [`index.css`](https://github.com/jasperdevs/odd-snap/blob/main/site/src/index.css) is the model. In the app Oddface is only in the drawn name.

Onest comes from the npm package `@fontsource-variable/onest`. Without npm, take the woff2 from [Google Fonts](https://fonts.google.com/specimen/Onest) and put it beside your page. Never load it from there.

Oddface has one weight and its own spacing. So a heading always has weight 400 and `letter-spacing: 0`. With 600 the browser makes it fatter by itself, and that looks smeared. What would be smaller than 19 px, such as a heading in release notes, stays in Onest with 600.

```css
@font-face { font-family: Oddface; src: url("./fonts/Oddface-Regular.woff2") format("woff2"); font-display: swap; }

html:not(:lang(ar), :lang(bg), :lang(el), :lang(he), :lang(hi), :lang(ja), :lang(ko), :lang(ru), :lang(th), :lang(uk), :lang(zh))
  :is(h1, h2, h3, .facts dt, .amounts dd, .numbers dd):not(.notes h3, .sources h2) {
  font-family: Oddface, "Onest Variable", system-ui, sans-serif; font-weight: 400; letter-spacing: 0;
}
:is(h1, h2, h3) small { font-family: "Onest Variable", system-ui, "Segoe UI", sans-serif; }
```

- **Preload it**, or the headings jump: `<link rel="preload" as="font" type="font/woff2" crossorigin href="...">`.
- **Measure late.** What depends on how wide a heading is, such as a frame around it, waits for `document.fonts.load("1em Oddface")`.
- **Look for long words.** Oddface is wider than Onest. Try "Uninstaller" and the longest German heading at 320 px.
- **Eleven languages have letters that Oddface doesn't have:** Arabic, Bulgarian, Greek, Hebrew, Hindi, Japanese, Korean, Russian, Thai, Ukrainian, and Chinese. There all headings and numbers have the font of the text. Never two fonts in one heading.

[`check_site.py`](check_site.py) finds what isn't so, see [website.md](website.md#check-it).

Onest has no Arabic, Greek, Hebrew, Hindi, Japanese, Korean, Thai, or Chinese, and OddSnap uses the system's font for Vietnamese too. Those pages use it for all text, with no letter spacing and a line height of 1.25 in headings. A word in two fonts is hard to read.

## Sizes on the website

| | Size | Line | Spacing | Weight |
|---|---|---|---|---|
| First headline, Oddface | 36 to 62 px, `clamp(2.25rem, 5.2vw, 3.875rem)` | 1.08 | 0 | 400 |
| Headline of a page, Oddface | 36 to 56 px | 1.04 | 0 | 400 |
| Section, Oddface | 28 to 40 px | 1.14 | 0 | 400 |
| Small heading, title of a fact, Oddface | 19 to 22 px | 1.3 | 0 | 400 |
| Text | 17 px | 1.6 | 0 | 400 |
| Under a headline | 19 px, at most 34em wide | 1.6 | 0 | 400 |
| Quiet | 15 px | 1.6 | 0 | 400 |
| Button | 17 px | 1.25 | 0 | 550 |
| Big number, Oddface | 40 to 64 px, `--main` | 1.1 | 0 | 400 |

## Sizes in the app

These are from OddSnap's `Sizes.cs`. There are no others, and OddSnap has a test that fails when a window uses one.

| | Size |
|---|---|
| Text, buttons, menus, headings (headings are semibold, not larger) | 14 |
| Descriptions, notes, labels | 12 |
| Question of a dialog, title of a small window | 20 |
| Title of a page | 28 |
| Buttons, fields, lists, title bar, menu rows: height | 32 |
| From the edge of a window to what is in it | 24 |
| From the edge of a small floating window | 16 |
| Width of a dialog | 448 |
| Width of a button that answers a question | 96 |
| Every other space | a multiple of 4. Only what belongs very close together has 2. |

Write these numbers everywhere. macOS and GNOME change them for all windows at once, in one place: text times 0.93 on a Mac (14 becomes 13, 12 becomes 11) and times 1.05 on Linux.

## Corners

| | Website | Windows | Mac | Linux |
|---|---|---|---|---|
| Window, toast, question | | 8 | 16 | 12 |
| Card | 16 | 4 | 12 | 12 |
| Menu, and a row in it | | 8, 4 | 13, 8 | 15, 9 |
| Button, field | 10 | 4 | 10 | 9 |
| Everything else | 12, small rows 8, keys 6 | | | |

Before macOS 26 windows have 10 and buttons 6.

## Icons

- **App:** outlines from the system's own family: Segoe Fluent Icons on Windows, SF Symbols on a Mac, Microsoft's Fluent System Icons (MIT) on Linux and for tools. One color, the color of the text. The filled one shows that a button is pointed at or switched on. 16 alone on a button, 14 beside text, 12 beside small text, 10 in title bars, 20 when it is a picture on a toolbar.
- **Website:** 18 px on a grid of 24, a line of 2 with round ends, `currentColor`. Logos of systems and services are filled.
- One icon per thing, the same one everywhere. Never an icon alone when a word fits.
- No emoji as icons. No colored icons, except the logo of another service.

## Motion

Movement shows where something came from. It is short, and it never makes anyone wait.

| | Time | Curve |
|---|---|---|
| Something on the website comes in | 600 ms, from 26 px below at 96 % | spring `cubic-bezier(0.3, 1.7, 0.5, 1)` |
| A frame or a picture is drawn | 900 ms | slow `cubic-bezier(0.2, 0.7, 0.2, 1)` |
| Color of a button | 150 ms | |
| Parts of the first screen, one after the other | 70 ms apart | |
| A loop, like the logo going off | 9 s, still for most of it | |
| App: another page | 200 ms, a push of 28 px, no fade | `cubic-bezier(0.1, 0.9, 0.2, 1)` |
| App: toast in, then out | 140 ms fade, 150 ms slide | ease out, ease in |
| App: buttons that come in when you point | 150 ms | ease out |

- On the website things **spring**: they go a little too far and come back. In the app they don't.
- Everything stops with `prefers-reduced-motion`, with the system's own setting, and with "Disable animations" in the app. A moving picture then shows its still.
- What moves by itself for longer than 5 seconds has a pause button, and stops while nobody can see it. The logo that reacts now and then needs none if it moves for less than 1 second at a time.

## Sounds

Few, short, and quiet. A sound says that what you asked for is done, or that something stopped.

| | |
|---|---|
| Length | 80 to 180 ms |
| Level | about -26 dBFS on average, much quieter than music |
| Shape | one or two soft tones, starting and ending without a click |
| Done, started | the tone goes up |
| Stopped, failed | the tone goes down |

- For the result, for an error, and for the start and end of a recording. Not for a click, a page, a hover, or the start of the app.
- One switch turns them all off. OddSnap also lets you choose other packs.
- Make them yourself from tones, so that no license is needed.
- An alarm or a timer is the exception: a sound the person asked for goes on until they stop it, and may be louder. It has its own switch and volume.
- Nothing on the website has a sound.
