# The website

Every app has a site that is clearly OddSnap's sibling: same frame, same parts, same order. What moves in it is the app's own.

![The first screen of getoddsnap.com](img/site-hero.webp)

React, Vite, TypeScript, one stylesheet written by hand, and Onest from `@fontsource-variable/onest`. No CSS framework, no animation library, no icon package, no analytics, no cookies, no scripts from others. Colors and sizes come from [`tokens.css`](tokens.css), and `<html data-app="OddZip">` says whose colors. OddSnap is blue in these pictures. Yours has the color of your app everywhere you see blue, see [color.md](color.md#say-which-app-it-is).

## Family or your own

| Same on every site | Find your own |
|---|---|
| Header, footer, pages, widths, breakpoints | |
| Greys, Onest, sizes, corners, buttons | the color, from the table |
| The order of the home page | what each part says |
| First screen: your color, two huge logos cut off, name, headline, sentence, two buttons, systems, demo, three steps | how it comes in |
| A demo of one whole job in about 10 seconds | the job |
| Something to try right there | what |
| The logo reacts now and then | how. OddSnap's goes off like a flash |
| Section headings are noticed once when they come into view | how. OddSnap's get selected |
| A pattern of logos in your color beside the title of each page, which shows what the page is about | the patterns |
| "What's so odd about OddMail?" | the answer |
| The last call: "Take your first screenshot" | "[Do] your first [thing]" |

**Don't copy** the white frame with four dots that you see in the picture above, the dragged selection, the pointer that selects headings, or the falling through a selection. They mean "screenshot". Look at what your app does with the hand. OddZip squeezes, OddUninstaller sweeps, OddClipboard stacks. Take that one movement and use it in all those places. Without the frame the color goes to the edges, and `--brand-dark` is only for the box around the demo.

## Discord

The family has one server for all apps: `https://discord.gg/SbqR2C2wBC`. Link it beside every GitHub link, on the first screen excepted, and in the question "Where do I get help?". Only a plain link: no widget, no member count, no script or picture from Discord. Bugs still go to the Issues of the app on GitHub.

## Speed

Fast is a main reason to take an Odd app, so it is measured first and shown second. Until there are numbers, the website says nothing about speed.

**The numbers** are in `docs-internal/SPEED.md` of the app. What may be shown stands between two marks. OddSuite reads it from there, for its website and its README:

```
<!-- speed -->
| Finding a name among 1,000,000 files | Time |
|---|---|
| OddMail 1.0.0 | 8 ms |
| Other App 3.2 | 1.4 s |

Measured on December 24, 2026, on an Intel Core Ultra 7 265K with an SSD and Windows 11. The middle of 5 runs.
<!-- /speed -->
```

The first row is the app. Times are in `ms`, `s`, or `min`. Under the table: when, on what computer, with which files, how often. How to repeat it stands in the same file. The most important table comes first, and only that one appears on OddSuite.

**The picture is a race.** One lane for each, 24 panes that light up while it runs, and a clock at the end that stops at the measured time. It starts when it comes into view, runs as long as it really took, and has "Run again". If the longest took more than 10 seconds or less than half a second, it runs faster or slower and says so: "Shown 10 times faster than it is." When nothing may move, it shows the result. Take [`Race.tsx`](../site/src/components/Race.tsx), and see it on [the design page](https://jasperdevs.github.io/odd-suite/design/). One number alone, such as the time to start, is a counter that runs up to it.

**Fair.** The newest version of the others, their usual settings, the same files, the same computer, in turns. Say it when the other one does more, or when it wins somewhere. Never "fastest", never "up to", and no "2x faster" without both times beside it.

## Measures

| | |
|---|---|
| Widest | 1440, with 20 at the sides |
| Column of text | 43rem |
| Between sections | `clamp(72px, 7.8vw, 112px)` |
| Breakpoints | 900 is the big one: beside each other above it, below each other under it. 640 and 480 for phones |
| Header | 64 high, sticky, one line under it |
| Buttons | 48 high, radius 10, padding 8 x 20, weight 550, pressed `scale(.98)` |
| Cards | radius 16, `--band` on paper, no border, no shadow |

![Two parts in light and dark](img/site-parts.webp)

**Buttons.** One main button per screen. It is filled: `--main` on paper, white on the color. The second has an outline of 1: `--line` on paper, white at 55 % on the color. The icon moves a little when you point at it: a download drops 3 px.

**Header.** The wordmark with the logo as its O, then Downloads, Donate, Discord as an icon, GitHub with the stars. On phones Discord is only in the footer. The wordmark is 34 high, and on phones only the logo stays from it. Without a release there is no Downloads. Over the first screen it is see-through and white.

**Footer.** One line, wordmark, license, then GitHub, Discord, Blog, Changelog, Privacy, language, and "Part of [OddSuite]" once that is up.

## The home page, in order

1. **First screen.** See below.
2. **Highlights.** Two to five features that matter most, each a card with a moving picture (3:2), a short title, one sentence.
3. **Everything it does.** On a band. Names at the left in groups, picture with one sentence at the right. If your app has fewer than ten features, use cards instead.
4. **Make it yours.** What can be changed, with big numbers in `--main`.
5. **Good to know.** Six short facts, each a card with a square picture at the left, three beside each other, on phones below each other. First fast, free, open source, and modern, then two of these: stays on your computer, no account, languages, portable. Only those that are true. Under them the race, see [Speed](#speed).
   Then **in the terminal too**, with commands to copy, see [command-line.md](command-line.md#on-the-website).
6. **A strip of logos** on `--brand-solid`, as a pause.
7. **How it compares.** An honest table with a date and sources. Leave it out until you have tested the others.
8. **What's so odd about it.** The answer to the name, and live numbers with a "?" that says where they are from. Leave out numbers that are 0.
9. **Questions.** `<details>`, open one at a time or many.
10. **The last call** on `--brand-solid`, the button again, and something to play with. It may be a toy, such as a wall of logos that follows the pointer. What works like the app belongs on the first screen.

A new app may start with 1, 2, 5, 9, and 10. Fewer parts that are good beat ten that are thin.

## The first screen

- Ground `--brand-solid`, the same in light and dark. Two huge logos in `--brand-light`, `clamp(180px, 38vw, 820px)` wide, turned by 14°, top right and bottom left, a third of each outside.
- In the middle: the name in [Oddface](../font/README.md) with the logo as its O, about 330 wide, on phones 240. Under it the headline, 2 to 9 words, that says what it is. One sentence, and then the four words: "Fast, free, open source, and modern." Without measured numbers "fast" is left out. Two buttons. The three systems with their logos, filled, 18 px, from [Simple Icons](https://simpleicons.org) or OddSnap's `Icons.tsx`.
- **The demo** under that, 920 wide, 3:2, radius 16, shadow `0 30px 80px rgb(0 0 0 / .35)`. It shows one job from start to end: what you press, what happens, what you get. 8 to 12 seconds, no sound, loops, and the last picture can be read alone.
- Then the same job as three steps in a row, with drawn keys or things.
- **Something to try**, if it can be done in a browser for real: drop a file, press the keys, drag something. It must do what the app does, not show a video of it.
- Parts come in one after the other, 70 ms apart, with the spring.

**Without a release:** no download button and no Downloads page. The main button is GitHub and goes to the app's own repository. The second is "Try it here", if there is something to try, else leave it out. A line under them says "OddMail is in the works." The license is GPL-3.0, as for all.

## The download button

It knows the visitor's system.

| Visitor | Main button on home |
|---|---|
| Windows | the installer itself, Arm64 if the browser says so |
| Mac | the downloads page, because a browser doesn't tell which chip |
| Linux | the downloads page |
| Phone | the downloads page |

On the downloads page the visitor's system comes first, with "(recommended)" at the right file. Version, date, and size come from GitHub's newest release. A saved list is there in case GitHub doesn't answer.

## Other pages

![A page with its pattern](img/site-page.webp)

Each starts with a title and one sentence at the left and the pattern at the right, on `--brand-solid`.

- **Downloads:** newest release per system, what it needs, older versions, the commands for winget and Homebrew if the app is there.
- **Privacy:** one sentence that says it all, then who sees what.
- **Donate:** Ko-fi, PayPal, a star on GitHub.
- **Blog:** guides and comparisons, 43rem wide, each with Questions and Sources at its end.
- **404:** "This page doesn't exist." and "Back to home".

## Pictures

- The real app, made from the real app. No drawn fake window, except for something that can't be photographed. An app that doesn't run yet has a drawn demo of the thing it does, a page, a file, a sound, and not of a window it doesn't have. Change it for the real one as soon as the app runs.
- On `--brand-solid` with one very large logo behind it, a shade lighter. Soft shadow. A big black pointer.
- One thing happens per picture. 1200 x 800, animated WebP under 330 KB, 3 to 9 seconds, plus a still for everyone who wants no motion.
- Everyday content that you made: "Quarterly report", "Invoice 2041", Jane Doe, a red panda. Never real people, real files, or anything from your computer.
- The picture for links is 1280 x 640: your color, the name, one sentence, a piece of the app.

## Phones

![Four parts on a phone](img/site-phone.webp)

At 390 wide nothing scrolls sideways, except a table inside its own box. Buttons are at least 44 high. What shows on hover is always visible. The first button is on the first screen.

## Everyone can use it

Skip link first. Visible focus: 3 px, 3 px away. Text on its ground has a contrast of at least 4.5. With `prefers-reduced-motion` everything stands still and shows its end. A pause button on everything that moves longer than 5 seconds. A logo that reacts for less than 1 second now and then needs none. Patterns are `aria-hidden`.

## Found by search

- Every page is a real HTML file with its own title, description, canonical address, and its text in it, also without scripts.
- Title: "OddMail - a free mail app for Windows, Mac, and Linux", then "Downloads - OddMail".
- `sitemap.xml`, `robots.txt`, `llms.txt`, `404.html`, a manifest, the icons from `logo.py build`, `theme-color` in the app's `solid`.
- JSON-LD: SoftwareApplication with price 0. No ratings.
- Keep the base path in one place, so that an own domain is one line to change.

Right: a first screen in your color with your own movement, one job shown, true numbers. Wrong: a gradient, three equal cards with an emoji each, "Trusted by thousands", a picture of a laptop, a cookie banner, a dark mode switch, a newsletter.
