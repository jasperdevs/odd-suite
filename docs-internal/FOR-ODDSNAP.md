# For OddSnap

Found while the design language was taken from OddSnap 0.11.1 in December 2026. Nothing in OddSnap was changed. Paths are in `odd-snap/src/OddSnap` unless they say `site/`. Most of it comes from reading the code. What was not seen running says so.

## Worth doing first

1. **Enter deletes at once.** In a question the red button has the focus and is the default. Give the focus to Cancel when the answer is dangerous. `UI/ThemedConfirmDialog.cs`
2. **Screen readers hear "Toast title".** The name of the text is that fixed word, the real text is only its help text. `UI/ToastWindow.xaml:202-213`
3. **A chosen card in History has no outline.** The brush turns to the accent, but its thickness stays 0. Only the small check shows it. `UI/Settings/Media/SettingsWindow.MediaCard.cs:279`
4. **No focus ring on cards in History and rows in Recent captures.** Only the shade changes. Same file, `:98`, and `UI/RecentCapturesWindow.cs:239`
5. **English words in every language:** "Open history item actions", "Upload error", "Upload URL", and others on History's cards. Same file, `:97-106, 292, 552, 571, 689`
6. **"Mute capture sounds" mutes all sounds**, and every plain toast plays the capture sound even if nothing was captured. `UI/ToastWindow.Static.cs:53-58`

## Smaller things in the app

7. The buttons of the first start have the main one last on Windows, all questions there have it first. `UI/SetupWizard.xaml:212-216`
8. "Recent captures" and "History" have the same folder icon in the tray menu. `UI/TrayIcon.cs:69-70`
9. Two reds for recording: `#E83838` and `#EF4444`.
10. The red recording dot is drawn into a template picture on the Mac, which has no colors. It should then look white or black. Not seen, only read. `OddSnap.Desktop/UI/TrayIcon.Desktop.cs:18, 86`
11. A long text in History is 74 high at first and 80 after "Show less".
12. General has sliders on Windows and Linux and a gear on the Mac. Stickers has a smiley and a person.
13. Status lines start at three different places: 4, 16, 36.
14. Settings says 640 high, the code never makes it more than 634.
15. Contrast themes work only on Windows.
16. Leftover code: `LoadStaticFluentIcons` does nothing, and `DangerButton` says red but sets only a size.

## Words

17. 15 texts still say "hotkey", the website says "shortcut". The first start has both on one page.
18. The way to a setting has three forms: "Settings -> Uploads", "Settings > Stickers", "Settings → OCR". The website's is the best: "In settings, under Tools".
19. "Fullscreen capture", "Full screen capture", "Fullscreen", "Whole screen" are one thing. So are "Scroll capture" and "Scrolling capture", "Save directory" and "Save folder", "OCR copied" and "Text copied".
20. "cancelled" once, else "canceled". "JPG quality" beside "JPEG". A long dash in three error texts.
21. Reset asks three times in a row. Once is enough.

## Website

22. The two big logos and the O go off every 9 s, but the film is 10.07 s long and takes its shot at 5.8 s. If both had the same length, the flash would come with the shot.
23. The manifest says `theme_color` white, the page says `#0b2fb8`.
24. The headline says "app", the title, the picture for links, and the manifest say "tool".
25. The blog can only be reached from the footer and the comparison.
26. A comment in `site/src/i18n/index.ts` speaks of a pixel font that is gone.

## Once OddSuite is up

27. A link "Part of OddSuite" in the footer, and OddSuite in the README.
28. The name of the app could use the font Oddface instead of the drawn path. It is made from the same letters, so nothing would look different.
