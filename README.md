<p align="center"><img src="font/img/names.webp" width="880" alt="OddSnap, OddSuite, OddConverter, OddPDFs, OddClipboard, OddZip, OddUninstaller, OddVoice, OddExplorer, OddDownloader, OddKeys"></p>

# OddSuite

Small free apps, one odd family. Each does one job, on Windows, Mac, and Linux, and has to be **fast, free, open source, and modern**. OddKeys does its job in your browser. They need no account and work on your own computer.

Fast is a number here: an app shows its speed below as soon as it is measured. And what works in the window of an app that you install has to work [from the command line](design/command-line.md) too.

**[Website](https://jasperdevs.github.io/odd-suite/)** · **[Design language](design/README.md)** · **[Font](font/README.md)** · **[Discord](https://discord.gg/SbqR2C2wBC)**

## The apps

<!-- apps -->
| | App | | State | |
|---|---|---|---|---|
| <img src="logos/odd-snap.svg" width="48" alt=""> | **OddSnap** | Take screenshots and recordings, and edit them. | [Download 0.11.0](https://github.com/jasperdevs/odd-snap/releases/latest)<br>Windows, Mac, Linux | [Website](https://getoddsnap.com/) · [Source](https://github.com/jasperdevs/odd-snap) |
| <img src="logos/odd-converter.svg" width="48" alt=""> | **OddConverter** | Turn pictures, videos, sounds, PDFs, and tables into another format.<br>100 HEIC photos to JPG: OddConverter 1.0.0 41.1 s, ImageMagick 7.1.2-25 1.6 min. [Measured](https://github.com/jasperdevs/odd-converter/blob/HEAD/docs-internal/SPEED.md) | In the works | [Website](https://jasperdevs.github.io/odd-converter/) · [Source](https://github.com/jasperdevs/odd-converter) |
| <img src="logos/odd-pdfs.svg" width="48" alt=""> | **OddPDFs** | Read, sign, organize, and black out PDFs.<br>Finding a word on the last of 3,000 pages: OddPDFs 0.1.0 5.1 s, Firefox 162.0 7.1 s, SumatraPDF 3.6.1 9.3 s, Microsoft Edge 159.0 36.7 s. [Measured](https://github.com/jasperdevs/odd-pdfs/blob/HEAD/docs-internal/SPEED.md) | In the works | [Website](https://jasperdevs.github.io/odd-pdfs/) · [Source](https://github.com/jasperdevs/odd-pdfs) |
| <img src="logos/odd-clipboard.svg" width="48" alt=""> | **OddClipboard** | Find everything you copied again. | In the works | [Website](https://jasperdevs.github.io/odd-clipboard/) · [Source](https://github.com/jasperdevs/odd-clipboard) |
| <img src="logos/odd-zip.svg" width="48" alt=""> | **OddZip** | Open and make ZIP files and other archives.<br>Unpacking a ZIP with 3,520 files of all kinds, 380 MB: OddZip 0.1.0 1.4 s, 7-Zip 26.06 4.1 s, Windows Explorer 13 s. [Measured](https://github.com/jasperdevs/odd-zip/blob/HEAD/docs-internal/SPEED.md) | In the works | [Website](https://jasperdevs.github.io/odd-zip/) · [Source](https://github.com/jasperdevs/odd-zip) |
| <img src="logos/odd-uninstaller.svg" width="48" alt=""> | **OddUninstaller** | Remove apps, and what they leave behind.<br>Finding what belongs to Notepad++: OddUninstaller 0.1.0 1.4 s, Bulk Crap Uninstaller 6.3 30.7 s. [Measured](https://github.com/jasperdevs/odd-uninstaller/blob/HEAD/docs-internal/SPEED.md) | [Download 0.1.0](https://github.com/jasperdevs/odd-uninstaller/releases/latest)<br>Windows, Mac, Linux | [Website](https://jasperdevs.github.io/odd-uninstaller/) · [Source](https://github.com/jasperdevs/odd-uninstaller) |
| <img src="logos/odd-voice.svg" width="48" alt=""> | **OddVoice** | Hold a shortcut, talk, and your words are typed.<br>Nine seconds of talking, until the text is there: OddVoice 940 ms, Handy with OddVoice's model 1.5 s, Handy 2.2 s. [Measured](https://github.com/jasperdevs/odd-voice/blob/HEAD/docs-internal/SPEED.md) | In the works | [Website](https://jasperdevs.github.io/odd-voice/) · [Source](https://github.com/jasperdevs/odd-voice) |
| <img src="logos/odd-explorer.svg" width="48" alt=""> | **OddExplorer** | Browse your files, and find any of them while you type. | In the works | [Website](https://jasperdevs.github.io/odd-explorer/) · [Source](https://github.com/jasperdevs/odd-explorer) |
| <img src="logos/odd-downloader.svg" width="48" alt=""> | **OddDownloader** | Paste a link and get the video or the sound.<br>Opening the app on Windows: OddDownloader 0.1.0 491 ms, Parabolic 2026.5.0 487 ms, Open Video Downloader 3.2.1 1.02 s, ytDownloader 4.3.0 253 ms. [Measured](https://github.com/jasperdevs/odd-downloader/blob/HEAD/docs-internal/SPEED.md) | In the works | [Website](https://jasperdevs.github.io/odd-downloader/) · [Source](https://github.com/jasperdevs/odd-downloader) |
| <img src="logos/odd-keys.svg" width="48" alt=""> | **OddKeys** | Learn piano in your browser, with a teacher that listens. | [Open](https://jasperdevs.github.io/odd-keys/play/)<br>In your browser | [Website](https://jasperdevs.github.io/odd-keys/) · [Source](https://github.com/jasperdevs/odd-keys) |
<!-- /apps -->

This table is made from what GitHub says, several times a day. An app without a release has no download, and a website is linked only once it answers.

## In this repository

OddSuite is not an app. It is what the apps share:

| Folder | |
|---|---|
| [`design/`](design/README.md) | How the apps, websites, logos, and texts look and sound, with a script that checks a logo |
| [`font/`](font/README.md) | Oddface, the family's typeface, and the names set in it |
| [`core/`](core/README.md) | The Rust start for every app: the border to C#, and what several apps need |
| [`cli/`](cli/README.md) | The command line for every app: options, help, and completions |
| [`logos/`](logos) | The logo of every app |
| [`site/`](site) | The website |
| [`data/`](data) | Which apps there are, and how far they are |
| [`scripts/`](scripts) | Asks GitHub for the states |

## Help

Ask in the [Discord](https://discord.gg/SbqR2C2wBC). It is one server for all apps. A bug goes to the Issues of the app it is in, so that it doesn't get lost.

## Work on it

```
python scripts/update.py          the table above, data/family.json and the logos
cd site && npm install
npm run dev                       the website
npm run build                     all pages as HTML, in site/dist
```

The address of the website is in one place, [`site/address.json`](site/address.json). For an own domain, change it there and set the domain in the settings of GitHub Pages.

## License

[GPL-3.0](LICENSE), and [SIL Open Font License 1.1](font/OFL.txt) for the font. The apps have their own.
