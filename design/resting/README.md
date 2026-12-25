# Resting

An app in here is not being worked on, and nothing public shows it. Its name and its color stay reserved, so it can come back as it was. No other app may take them.

| App | Color | Since |
|---|---|---|
| OddZip | gold, `#b87900` | December 25, 2026 |

Its shades are still in [`tokens.json`](../tokens.json), and its name is under `resting` there. The scripts leave out what is in that list, but `check_site.py` and `logo.py` go on guarding the color.

**To wake it up:**

1. Take the name out of `resting` in `design/tokens.json` and run `python design/build.py`.
2. Move `odd-zip.svg` back to `logos/`, and `oddzip-name.svg` to `font/wordmarks/oddzip.svg`.
3. Put its line back into `data/apps.json`, `font/wordmark.py`, `site/scripts/social.py`, and the lists in `design/`. Its picture for the website is in `site/src/components/Scenes.tsx` and `scenes.css` of commit f1ce1d7.
4. Draw the pictures of all logos again and run `python scripts/update.py`.
