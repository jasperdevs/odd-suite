# Color

One blue, white, black, and greys. The numbers are in [`tokens.json`](tokens.json). [`tokens.css`](tokens.css) and [`tokens.xaml`](tokens.xaml) are made from it: use those, and never type a color into your code.

![The brand colors](img/color-brand.svg)

- **`#0b2fb8` is the family.** The logo's tile, the big parts of the website, the main button in the light. Every app has this blue. No app has a color of its own.
- The other blues exist only so that something can lie on the blue or be blue on a dark ground. They are never the ground themselves, except `#08228a` around the frame of the first screen.
- `#ff5a4f` is for one small detail, such as a recording dot in a picture. Not for buttons, and never two on a page.
- No gradients. Shadow only under a picture on blue.

## The website

![The website in light and dark](img/color-site.svg)

| Name in the CSS | Light | Dark | For |
|---|---|---|---|
| `--paper` | `#ffffff` | `#101214` | the page |
| `--band` | `#eff3fe` | `#171b20` | every other section, all the way across, and cards on paper |
| `--raised` | `#f3f5fb` | `#1a1d21` | what is chosen or pointed at. Inside a band `#dce4fb` and `#252c35` |
| `--ink` | `#14171a` | `#f1f3f5` | text |
| `--quiet` | `#59616b` | `#a2abb5` | text that explains |
| `--line` | `#dfe3e8` | `#2c3137` | lines of 1 px |
| `--blue` | `#0b2fb8` | `#8ea6ff` | links, the main button, big numbers |
| `--blue-over` | `#08228a` | `#c3d0ff` | the same, pointed at |
| `--on-blue` | `#ffffff` | `#08228a` | text on `--blue` |
| `--faint` | blue at 7.5 % | `#5b7cf2` at 12 % | huge logos behind the text |

- Light or dark follows the system. There is no switch.
- Solid blue parts and pictures are the same in both: the first screen, the last one, the strip of logos.
- In the dark the main button turns pale with dark text. Dark blue on black can't be read.

## The app

The windows are not blue. They have the colors of the system, so that the app looks like a part of it.

![Grounds in the app on each system](img/color-app.svg)

- **Accent:** the person's own, from the system's settings. It fills the main button and switches, and marks the chosen page. Never use the brand's blue for it.
- If the accent can't be read under its text, it is moved lighter or darker in steps of 5 % until the contrast is 5 to 1. If a system has none, use `accentIfNone`.
- **Flat.** No outlines around cards, menus, and toasts, and no shadows but the one the system gives its windows. What opens over a window is told apart by its shade.
- **Contrast themes** of Windows replace every color, and there everything gets its outline of 1 back. Never paint over them.
- The blue appears in the app only where the logo's tile does: the program's icon and the first start.

Right: a grey window with the person's green accent. Wrong: a blue title bar, a blue main button on a PC with a red accent, a card with a border and a shadow.
