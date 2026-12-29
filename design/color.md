# Color

Every app has its own color. The tile, the white burst, the font, and the layout are the same for all, so you know the family by its shapes and the app by its color.

![The nine logos in their colors](img/logo-family.svg)

The numbers are in [`tokens.json`](tokens.json) under `apps`. [`tokens.css`](tokens.css) and [`tokens.xaml`](tokens.xaml) are made from it: use those, and never type a color into your code.

![The shades of every app](img/color-brand.svg)

| Shade | For |
|---|---|
| `color` | the tile of the logo. Always exactly this one |
| `solid` | everything large on the website, the main button in the light, links on paper. The same as `color`, but a little darker for OddConverter, because white text can't be read on its orange |
| `over` | `solid`, pointed at |
| `dark` | around the demo of the first screen |
| `light` | large shapes on `solid`, such as the two huge logos |
| `pale` | small marks on `solid`, a flash |
| `soft`, `onSoft` | links and the main button in the dark, and the text on that button |
| `faint` | pale fills, `soft` pointed at |
| `band`, `raised`, `raisedOnBand` | grounds in the light, with a breath of the color |

- **One app, one color.** On the site of OddDownloader nothing is blue. The color of another app shows up only in that app's own logo or card.
- **OddKeys is the one exception.** It is black and white like the keys of a piano, so it is nearly as black as OddSuite. Between the two only the hole makes the difference. No other app may be black.
- White, black, and the greys are the same for all. No gradients. Shadow only under a picture on the color.
- `#ff5a4f` is for one small detail, such as a recording dot in a picture. Not for buttons, and never two on a page. OddDownloader and OddConverter take white for it.
- `python design/build.py --check` measures the contrast of every pair of text and ground above. All have 4.5.

## Say which app it is

```html
<html data-app="OddDownloader">
```

That is all. Every name in `tokens.css` now has the shade of OddDownloader, light and dark. Without it you get OddSnap. It works on a part of a page too: OddSuite's site puts it on the card of each app.

If you copy OddSnap's style sheet, its names `--blue`, `--blue-over`, `--on-blue`, `--brand`, and `--faint` work as they are, in your color. In new rules write `--main`, `--main-over`, `--on-main`, `--name`, and `--behind`. Then look for blue that is typed in: `#0b2fb8`, `#08228a`, `#1b44d2`, `#5b7cf2`, `#8ea6ff`, `#c3d0ff`, also in pictures, `theme-color`, and the manifest.

## A new app

Choose a color that no other app has, also none that [rests](resting/README.md), and that is easy to tell from its neighbors, also beside them at 16 px. White on it needs a contrast of 3, better 4.5. Add it to `tokens.json` with its shades and run `python design/build.py`. It says which text can't be read.

## The website

![The website in light and dark, here in OddSnap's color](img/color-site.svg)

| Name in the CSS | Light | Dark | For |
|---|---|---|---|
| `--paper` | `#ffffff` | `#101214` | the page |
| `--band` | the app's `band` | `#171b20` | every other section, all the way across, and cards on paper |
| `--raised` | the app's `raised` | `#1a1d21` | what is chosen or pointed at. Inside a band `--raised-on-band` |
| `--ink` | `#14171a` | `#f1f3f5` | text |
| `--quiet` | `#59616b` | `#a2abb5` | text that explains |
| `--line` | `#dfe3e8` | `#2c3137` | lines of 1 px |
| `--main` | `solid` | `soft` | links, the main button, big numbers |
| `--main-over` | `over` | `faint` | the same, pointed at |
| `--on-main` | `#ffffff` | `onSoft` | text on `--main` |
| `--name` | `solid` | `#ffffff` | the wordmark, where it is large |
| `--behind` | `solid` at 7.5 % | `pale` at 12 % | huge logos behind the text |
| `--brand-solid`, `--brand-light` ... | the same in both | | the first screen, the last call, the strip, pictures |

On `--brand-solid`: all text is white, also what is quiet elsewhere. `--brand-faint` is only for very big words. An outline is white at 55 %, and what is pointed at gets white at 16 %.

- Light or dark follows the system. There is no switch.
- Parts and pictures in the full color are the same in both: the first screen, the last call, the strip of logos.
- In the dark the main button turns pale with dark text. A dark color on black can't be read.
- OddSuite is black. In the dark its first screen has almost the color of the page, so there the shapes and the colors of the apps make the difference.

## The app

The windows don't have the color of the app. They have the colors of the system, so that the app looks like a part of it.

![Grounds in the app on each system](img/color-app.svg)

- **Accent:** the person's own, from the system's settings. It fills the main button and switches, and marks the chosen page. Never use the app's own color for it, not even as a start value.
- If the accent can't be read under its text, it is moved lighter or darker in steps of 5 % until the contrast is 5 to 1. If a system has none, use `accentIfNone`.
- **Flat.** No outlines around cards, menus, and toasts, and no shadows but the one the system gives its windows. What opens over a window is told apart by its shade.
- **Contrast themes** of Windows replace every color, and there everything gets its outline of 1 back. Never paint over them.
- The app's color appears only where the logo's tile does: the program's icon and the first start.

Right: OddDownloader as a grey window with the person's green accent. Wrong: a pink title bar, a pink main button on a PC with a blue accent, a card with a border and a shadow.
