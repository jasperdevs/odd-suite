# The look of the Odd family

This is how every app, website, and logo of the family looks and speaks. It was taken from [OddSnap](https://getoddsnap.com), measured, not made up. If you never saw OddSnap, look at these three pictures first.

![The first screen of OddSnap's website](img/site-hero.webp)

![OddSnap's Settings on Windows, macOS, and Linux](img/app-three.webp)

![The ten logos in their colors](img/logo-family.svg)

## In twelve lines

1. Every app has one color of its own, and besides it only white, black, and greys. No gradients.
2. Every logo is a white burst on a tile in that color. The hole in the middle shows what the app is about.
3. On the website every heading and big number is in Oddface, and the text is in Onest. The app uses the font of the system. Names have the logo as the O.
4. The website has the app's color and is playful. The app is quiet and looks like a part of the system.
5. In the app the accent is the person's own, never the app's color.
6. Flat: no outlines, no shadows but those of the system, and under a picture on the color. Glass only on a Mac, and there in the same places in every app.
7. On the website things spring. In the app they are short and still.
8. Short sentences, everyday words, what you do and what happens. A joke only about ourselves.
9. Only true things: no made-up numbers, reviews, or downloads.
10. What works in the window also works from the command line. OddKeys, which runs in the browser, is the exception.
11. Each app has one movement of its own, and uses it everywhere on its site.
12. Every picture shows the app on a Mac, dark, with a plain grey sidebar, on its own color.

## What to read

| You make | Read | Take |
|---|---|---|
| a logo or icons | [logo.md](logo.md) | [`logo/logo.py`](logo/logo.py), [`logo/template.svg`](logo/template.svg) |
| a window, a dialog, a toast | [windows.md](windows.md), [type.md](type.md) | [`tokens.xaml`](tokens.xaml) or [`tokens.json`](tokens.json) |
| a website or a page | [website.md](website.md), [color.md](color.md), [type.md](type.md) | [`tokens.css`](tokens.css), [the font](../font/README.md) |
| sure that a website is like the others | [website.md](website.md#check-it) | [`check_site.py`](check_site.py) |
| a link for help | [website.md](website.md#discord) | `https://discord.gg/SbqR2C2wBC` |
| a command for the terminal | [command-line.md](command-line.md) | [the code](../cli/README.md) |
| any text at all | [words.md](words.md) | |
| a picture for a post, a banner | [website.md](website.md#pictures), [color.md](color.md) | the font, `logo.py build` |
| a sound, an animation | [type.md](type.md#motion) | `tokens.json` |

`tokens.json` is the one source of numbers. After a change run `python design/build.py`. `python design/build.py --check` tells you if the made files are old.

To use a file in another repository, copy it and write where it came from. These addresses always give the newest one:

```
https://raw.githubusercontent.com/jasperdevs/odd-suite/main/design/tokens.css
https://raw.githubusercontent.com/jasperdevs/odd-suite/main/design/tokens.xaml
https://raw.githubusercontent.com/jasperdevs/odd-suite/main/design/logo/logo.py
https://raw.githubusercontent.com/jasperdevs/odd-suite/main/font/Oddface-Regular.woff2
```

## The names and colors

One word, two capitals. Each has its color, and [color.md](color.md) has the shades.

| App | Color | |
|---|---|---|
| OddSnap | blue | `#0b2fb8` |
| OddConverter | orange | `#d9480f` |
| OddPDFs | red | `#c2141b` |
| OddClipboard | green | `#0a7d45` |
| OddUninstaller | slate | `#4b5563` |
| OddVoice | purple | `#6d28c9` |
| OddExplorer | teal | `#067a94` |
| OddDownloader | pink | `#c81e78` |
| OddKeys | black | `#14171a` |
| OddSuite, for all of them | black | `#15161a` |

Gold, `#b87900`, is taken by an app that [rests](resting/README.md).

## Is it finished?

Hold your work against this list. Every line is yes or no.

**Logo**
- [ ] `python design/logo/logo.py check your.svg --name OddPDFs` says "This logo passes"
- [ ] At 16 px you still see rays and a hole
- [ ] Beside the other logos (`logo.py compare`) it is as heavy as they are

**App**
- [ ] Looked at on all three systems, or it says where it wasn't
- [ ] Light, dark, and on Windows a contrast theme
- [ ] 100 % and 200 %, and the smallest size of each window
- [ ] Only the text sizes 12, 14, 20, 28, and spaces in steps of 4
- [ ] The accent comes from the system, and one button per window has it
- [ ] The answer buttons say what they do, in the order of the system
- [ ] The [first start](windows.md#first-start) is one window of 520 x 560 with the logo on its color, and asks at most three things
- [ ] The [sidebar](windows.md#the-sidebar) has logo, search, pages, a line, Settings, About, in this order
- [ ] Every list and every window that starts empty has its title and its one sentence
- [ ] Every window can be used without a mouse, and Escape closes it
- [ ] Every button with only an icon has a name
- [ ] With animations off nothing moves
- [ ] No white flash when a window opens

**Website**
- [ ] `data-app` is set, and no blue is left over, unless it is OddSnap
- [ ] Looked at 1440 and 390 wide, in light and dark. Nothing scrolls sideways
- [ ] The first screen says what it is, and the first button is on it, also on a phone
- [ ] The demo shows one whole job, and its last picture makes sense alone
- [ ] Nothing in it means "screenshot", unless it is OddSnap
- [ ] With reduced motion everything stands still and can still be understood
- [ ] No download button for something that isn't released, also not one that only leads to the Downloads page
- [ ] No request to anyone but GitHub, no cookies
- [ ] Every page has its own title and description, and its text without scripts
- [ ] All addresses work under the base path

**Words**
- [ ] No word from the [list](words.md#words-that-dont-appear)
- [ ] No long dash, no semicolon, no exclamation mark
- [ ] No sentence over 20 words
- [ ] Every number has a source, every claim was tried
