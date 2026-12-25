# The look of the Odd family

This is how every app, website, and logo of the family looks and speaks. It was taken from [OddSnap](https://getoddsnap.com), measured, not made up. If you never saw OddSnap, look at these three pictures first.

![The first screen of OddSnap's website](img/site-hero.webp)

![OddSnap's Settings on Windows, macOS, and Linux](img/app-three.webp)

![How the logo is built](img/logo-grid.svg)

## In ten lines

1. One blue, `#0b2fb8`, white, black, greys. No gradients.
2. Every logo is a white burst on a blue tile. The hole in the middle shows what the app is about.
3. Names are set in Oddface with the logo as the O. Website text is Onest. The app uses the font of the system.
4. The website is blue and playful. The app is quiet and looks like a part of the system.
5. In the app the accent is the person's own, never our blue.
6. Flat: no outlines, no shadows but those of the system, and under a picture on blue.
7. On the website things spring. In the app they are short and still.
8. Short sentences, everyday words, what you do and what happens. A joke only about ourselves.
9. Only true things: no made-up numbers, reviews, or downloads.
10. Each app has one movement of its own, and uses it everywhere on its site.

## What to read

| You make | Read | Take |
|---|---|---|
| a logo or icons | [logo.md](logo.md) | [`logo/logo.py`](logo/logo.py), [`logo/template.svg`](logo/template.svg) |
| a window, a dialog, a toast | [windows.md](windows.md), [type.md](type.md) | [`tokens.xaml`](tokens.xaml) or [`tokens.json`](tokens.json) |
| a website or a page | [website.md](website.md), [color.md](color.md), [type.md](type.md) | [`tokens.css`](tokens.css), [the font](../font/README.md) |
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

## The names

OddSnap, OddConverter, OddPDFs, OddClipboard, OddZip, OddUninstaller, OddVoice, OddExplorer, OddDownloader, and OddSuite for all of them. One word, two capitals.

## Is it finished?

Hold your work against this list. Every line is yes or no.

**Logo**
- [ ] `python design/logo/logo.py check your.svg` ends with "passes"
- [ ] At 16 px you still see rays and a hole
- [ ] Beside the other logos (`logo.py compare`) it is as heavy as they are

**App**
- [ ] Looked at on all three systems, or it says where it wasn't
- [ ] Light, dark, and on Windows a contrast theme
- [ ] 100 % and 200 %, and the smallest size of each window
- [ ] Only the text sizes 12, 14, 20, 28, and spaces in steps of 4
- [ ] The accent comes from the system, and one button per window has it
- [ ] The answer buttons say what they do, in the order of the system
- [ ] Every list has its two empty lines
- [ ] Every window can be used without a mouse, and Escape closes it
- [ ] Every button with only an icon has a name
- [ ] With animations off nothing moves
- [ ] No white flash when a window opens

**Website**
- [ ] Looked at 1440 and 390 wide, in light and dark. Nothing scrolls sideways
- [ ] The first screen says what it is, and the first button is on it, also on a phone
- [ ] The demo shows one whole job, and its last picture makes sense alone
- [ ] Nothing in it means "screenshot", unless it is OddSnap
- [ ] With reduced motion everything stands still and can still be understood
- [ ] No download button for something that isn't released
- [ ] No request to anyone but GitHub, no cookies
- [ ] Every page has its own title and description, and its text without scripts
- [ ] All addresses work under the base path

**Words**
- [ ] No word from the [list](words.md#words-that-dont-appear)
- [ ] No long dash, no semicolon, no exclamation mark but the one
- [ ] No sentence over 20 words
- [ ] Every number has a source, every claim was tried
