<p align="center"><img src="font/img/names.webp" width="880" alt="OddSnap, OddSuite, OddConverter, OddPDFs, OddClipboard, OddZip, OddUninstaller, OddVoice, OddExplorer, OddDownloader"></p>

# OddSuite

Small free apps, one odd family. Each does one job, on Windows, Mac, and Linux. They are open source, need no account, and work on your own computer.

**[Website](https://jasperdevs.github.io/odd-suite/)** · **[Design language](design/README.md)** · **[Font](font/README.md)**

## The apps

<!-- apps -->
<!-- /apps -->

This table is made from what GitHub says, several times a day. An app without a release has no download, and a website is linked only once it answers.

## In this repository

OddSuite is not an app. It is what the apps share:

| Folder | |
|---|---|
| [`design/`](design/README.md) | How the apps, websites, logos, and texts look and sound, with a script that checks a logo |
| [`font/`](font/README.md) | Oddface, the family's typeface, and the names set in it |
| [`logos/`](logos) | The logo of every app |
| [`site/`](site) | The website |
| [`data/`](data) | Which apps there are, and how far they are |
| [`scripts/`](scripts) | Asks GitHub for the states |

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
