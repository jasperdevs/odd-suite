# The logo

Every app of the family has the same tile with one white shape on it. The tile has the color of the app. The shape is a burst: thick rays around a hole. The color and the hole say which app it is.

All numbers are pixels of a tile of 1024 x 1024. They were measured from OddSnap's own logo.

![The nine logos in their colors](img/logo-family.svg)

![The grid](img/logo-grid.svg)

## The rules

| Rule | Number | OddSnap |
|---|---|---|
| Tile | exactly the app's `color` from [color.md](color.md), one flat color | `#0b2fb8` |
| Shape | exactly `#ffffff`, one connected piece | |
| Tile corner | 232, that is 22.66 % of the side | 232 |
| Space at the edge | never less than 92 | 108 at the sides, 157 at the top and bottom |
| Size | the longer side of the shape is at least 700 | 808 x 710 |
| Weight | 22 to 38 % of the tile is white | 29 % |
| Rays | at least 4 that stick out, better 6 to 8 | 8: four long and slanted, four short and straight |
| End of a ray | 78 wide, cut straight across | 78 |
| Foot of a ray | about 207 wide, so it gets thinner by more than half | 207 |
| Length of a ray | 157 short, 293 long | |
| Wall around the hole | 69 to 87 | |
| Thinnest white part | never less than 40, better 60 | 69 |
| Holes | one, or two if the thing needs it. OddSuite's four are the exception | 1 |
| Hole | at least 1.9 % of the tile, so it stays open at 16 px | 7.2 %, 328 x 232 |
| Corners | 21 where the shape sticks out, 31 where it goes in, 24 in the hole | |

![One ray](img/logo-ray.svg)

No gradient, shadow, outline, thin line or second color, in no version. The hole shows the tile. There is no light and dark logo either: the tile is the same on every background.

## From a thing to a burst

![From a thing to a burst in four steps](img/logo-steps.svg)

1. **Choose the thing** your app is about: a page, a folder, a clipboard. It must be clear as a flat shape with no detail inside. Draw it as the hole, about 330 wide.
2. **Put a wall around it**, 69 to 87 thick. A part of the thing may stick out of the wall: the clip of a clipboard, the neck of a microphone.
3. **Add the rays.** The four slanted ones are the longest. A ray may become a part of the thing: OddConverter's two rays are arrows. But at least four have to stay rays.
4. **Round every corner** with the three radii. `logo.py draw` does that for you.

Then look at it at 16 px. If you can't tell what it is, take something away.

## Right and wrong

![One right and nine wrong logos](img/logo-wrong.svg)

## Make yours

You need Python with Pillow and numpy.

**From corners** is the easiest way. Copy [`logo/oddsnap.json`](logo/oddsnap.json) and move the points. You give the right half from top to bottom, and the tool mirrors it and rounds the corners. Leave out `"mirror"` and give all points if your shape has no equal halves.

```
python logo/logo.py draw    mine.json mine.svg --name OddDownloader
python logo/logo.py check   mine.svg --name OddDownloader
python logo/logo.py compare logo/oddsnap.svg mine.svg side-by-side.png
python logo/logo.py build   mine.svg out --name OddDownloader
```

The name decides the color. Without one, `check` looks up whose color the tile has. If your logo is on the wrong tile, for example a blue one, `python logo/logo.py color old.svg new.svg --name OddDownloader` changes only that. An app that isn't in the table yet takes `--color "#5f7a0a"` as well.

**From a drawing program:** open [`logo/template.svg`](logo/template.svg), replace the white path, and delete the group with the help lines.

`check` measures the tile, margins, size, weight, number of rays, thinnest part, and holes, and it finds sharp corners. The width and length of the rays, the wall, and the three radii it does not measure: take them from the table. `FAIL` is a broken rule. `look` is a hint. It works for a finished square png too. It can't tell whether the logo is any good, so look at the picture from `compare`. OddSnap's and yours should look as if one person drew them on the same day.

[`oddmail.json`](logo/oddmail.json) is the example from the pictures above, for an app that doesn't exist. Its olive is not in the table, so it needs `--color`.

## Small sizes

![Above: only made smaller. Below: how it has to be.](img/logo-small.png)

Above, the logo is only made smaller: the hole gets blurry edges. Below is what `build` makes: up to 32 px the shape is up to 11 % larger and moved so that its edges lie on whole pixels. OddSnap's icon does the same. From 40 px on it is the plain logo.

## Tray and menu bar

![Tray icons](img/logo-tray.svg)

There is no tile here, only the shape in one color, and it fills the whole room.

| Where | Color | File |
|---|---|---|
| Windows | white when the taskbar is dark, black when it is light. It follows `SystemUsesLightTheme`, not the app's theme. | `app/tray/white-*.png`, `black-*.png` |
| Mac | black, marked as a template image. macOS colors it. | `app/mac/menuTemplate.png` and `@2x` |
| Linux | white in a dark panel, black in a light one | `app/linux/symbolic` |

When the app is busy, a red dot goes over the lower right corner: 20 of 64 wide, with 3 of space around it.

Inside the app, for example at the top of Settings, it is also the shape without the tile: `app/*_on_dark.png` and `*_on_light.png`.

## Which file goes where

| File from `build` | For |
|---|---|
| `app/<name>.ico` | Windows: 16, 20, 24, 32, 40, 48, 64, 128, 256 |
| `app/<name>.icns` | Mac. The tile is 824 of 1024 with a corner of 187, as Apple wants it. |
| `app/linux/` | Icon theme sizes 16 to 512, one that scales, one symbolic |
| `<name>-square.png` and `.svg` | README, stores, social pictures |
| `site/` | `favicon.ico`, `favicon.svg`, `apple-touch-icon.png`, icons for the manifest, `logo.svg` in white, and `burst.svg` in the app's `light` for the big shapes behind text |
| `logo-path.txt` | The shape as a path, for `LOGO` in `Logo.tsx` |

`site/apple-touch-icon.png` and `icon-maskable-512.png` have square corners on purpose: the phone rounds them.

## The name

The logo is the O of the name. The other letters come from the family's font, [Oddface](../font/README.md), which is drawn from OddSnap's name. Don't type an O and don't put the tile in the name: the shape stands there in the color of the letters. [`font/wordmark.py`](../font/wordmark.py) writes it for you, and the eleven names are in [`font/wordmarks`](../font/wordmarks).
