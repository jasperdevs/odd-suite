# Oddface

The letters of the OddSnap name, made into a whole typeface: heavy, square, a little uneven, with cut corners. Every heading and every big number on the websites of the family is set in it, and so are the names.

![Oddface](img/letters.webp)

![The eleven names, each with its logo as the O](img/names.webp)

| File | For |
|---|---|
| [`Oddface-Regular.woff2`](Oddface-Regular.woff2) | websites, 40 KB |
| [`Oddface-Regular.ttf`](Oddface-Regular.ttf) | Windows, apps, most programs |
| [`Oddface-Regular.otf`](Oddface-Regular.otf) | drawing programs |
| [`wordmarks/`](wordmarks) | the eleven names as SVG, in the color of the text around them |

## Use it

```css
@font-face {
  font-family: Oddface;
  src: url("Oddface-Regular.woff2") format("woff2");
  font-display: swap;
}
h1, h2, h3, .number { font-family: Oddface, "Onest Variable", system-ui, sans-serif; font-weight: 400; letter-spacing: 0; }
```

- There is one weight. Always write `font-weight: 400`, or the browser makes it fatter.
- 19 px or more. Below that take Onest.
- `letter-spacing: 0`. The space between letters is made for big words.
- Headings, big numbers, names. Never a paragraph, a button, or a menu, and never in the windows of an app. More in [`design/type.md`](../design/type.md).
- White on the app's color, the app's color on white, or the color of the text. No outline, shadow, or gradient.

## The name of an app

The logo is the O. This writes it, with the right size and distance:

```
pip install fonttools uharfbuzz numpy pillow       wordmark.py doesn't run without them
python font/wordmark.py OddMail oddmail-square.svg oddmail-name.svg
python font/wordmark.py OddMail oddmail-square.svg oddmail-name-white.svg --color "#ffffff"
```

All names have the same height, so one CSS height makes their letters equally large. The logo is a path of its own with the class `burst`, so a website can turn it. In running text the name is typed: OddMail.

## What is in it

467 characters: A to Z, numbers, punctuation, symbols, a few arrows, and every accent for Croatian, Czech, Danish, Dutch, English, Estonian, Finnish, French, German, Hungarian, Icelandic, Indonesian, Italian, Latvian, Lithuanian, Norwegian, Polish, Portuguese, Romanian, Serbian in Latin letters, Slovak, Slovenian, Spanish, Swedish, Turkish, and Vietnamese. Numbers are all equally wide. Pairs such as To, AV, and Ly are moved together.

There is no Cyrillic and no Greek. All headings in those languages have the font of the text, never two fonts in one line.

## Make it again

`source/letters.py` has the corners of every letter. d, S, n, a, and p are OddSnap's own, unchanged. `source/build.py` makes each letter a little uneven, always in the same way, rounds the corners, measures the space, and writes the three files.

```
pip install "fonttools[woff,pathops]" numpy
python font/source/build.py
python font/source/look.py some-folder      pictures of all letters
fontbakery check-googlefonts font/Oddface-Regular.ttf
```

FontBakery 1.1.0 (`check-googlefonts`, December 24, 2026): 109 passed, none failed, 13 hints. Most of those are about things that are meant so, such as lines that are not quite straight, or that only matter for Google Fonts.

## License

[SIL Open Font License 1.1](OFL.txt). Use it for anything, also in things you sell. It may not be sold alone.
