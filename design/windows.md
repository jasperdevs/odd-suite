# Windows of the app

One layout, three faces. The app looks at home on each system: same pages, same rows, same words, but the fonts, controls, colors, corners, and the order of buttons are the system's. Nothing in a window has the color of the logo.

![OddSnap's Settings on Windows, macOS, and Linux](img/app-three.webp)

Colors and corners per system are in [`tokens.json`](tokens.json) under `app`. Text sizes, spaces, icons, motion, and sounds are in [type.md](type.md). Here all numbers are pixels at 100 %.

**How to build it.** Write each window once. Put every difference between systems into one place (OddSnap has `Look` and `Theme`), never an "if Windows" in a window. Take the system's own control where there is one, and draw only what is missing. On Windows that is WPF with WPF-UI.

## In every window

- **Flat.** One ground, cards a shade lighter. No outline, no gradient, no shadow but the system's. See-through only on a Mac, and only where [Glass](#glass) says so.
- **Grey and one accent**, which is the person's own. It fills one button per window at most, and marks what is chosen or switched on.
- **No flash.** Show a window only when its first picture is drawn.
- **Keyboard:** everything can be reached with Tab, in the order you read. Escape closes. A visible ring shows where you are.
- **Screen readers:** every button with only an icon has a name. A toast is read out with its real words.
- Text may be 40 % longer in another language, and Arabic and Hebrew mirror the window.
- Everything works at 100 to 200 % and in the smallest size of the window.

| | Windows | Mac | Linux |
|---|---|---|---|
| Title bar | 32, no icon, buttons 46 x 32 | the system's, 52 with Liquid Glass, else 32 | 46, title bold in the middle |
| Corner of the window | 8, by the system | 16, before macOS 26 it was 10 | 12 |
| Sidebar, menus | same solid ground | [the system's glass](#glass) | solid, sidebar a shade different |
| Font, titles too | Segoe UI Variable | San Francisco | Adwaita Sans |
| What it does / Cancel | first / last | last / first | last / first |
| Main text, small text | 14, 12 | 13, 11 | 14.7, 12.6 |

## Glass

On a Mac every Odd app has glass in the same places. On Windows and Linux none has any.

![Right and wrong glass](img/windows-glass.webp)

| | Mac | Windows and Linux |
|---|---|---|
| Sidebar, in the main window and in Settings | glass | solid |
| Toolbar on top, if the app has no sidebar | glass | solid |
| Menus, pop-ups, floating panels, toasts | glass | solid |
| Lists, pages, cards, text, everything you read | **solid** | solid |
| Mica, acrylic, blur | | **never** |

- **Don't draw your own.** Take `Glass`, `GlassBrush`, and `Desktop.Current.Glass` from `OddSnap.Toolkit`. The system puts its own material behind the window, and yours only leaves a hole for it. A picture of a blur is not glass.
- **The model is `PutSidebarOnGlass`** in OddSnap's [`SettingsWindow.Desktop.cs`](https://github.com/jasperdevs/odd-snap/blob/main/src/OddSnap.Desktop/UI/SettingsWindow.Desktop.cs):

| Sidebar | Around it | Corner | Above the first thing |
|---|---|---|---|
| macOS 26 | 8 | 18 | 46 |
| macOS 27 and later | 0 | 0 | 52 |
| before macOS 26, the system's blurred material | 0 | 0 | 40 |

- At its sides the content of the sidebar has 10. When the window is narrow, the sidebar lies under the title bar, and above the first thing there are 10.
- **"Reduce transparency" makes it solid.** Then it has the color of the sidebar in `tokens.json`. Text on glass can be read in both, over a white and over a black wallpaper.
- Nothing on the glass has the color of the app. What shines through is what lies behind the window. No tint, no fill.
- **A picture made in memory has nothing behind the hole.** Put plain grey there: `#26272B`, in the light look `#ECECEE`, one even color to the edges of the window. See [Pictures](website.md#pictures).

Right: a glass sidebar with a solid list beside it. Wrong: a sidebar in the color of the app, a see-through list, a glass card on glass, Mica on Windows because it is there, a blurred picture as a background, an app with glass only in Settings.

## The sidebar

![The sidebar of a main window with its sizes, and two wrong ones](img/windows-sidebar.svg)

There is one sidebar, in Settings and in every main window that has pages. From top to bottom:

| | Windows | Mac | Linux |
|---|---|---|---|
| Width | 220 | 232 | 220 |
| 1. Logo without the tile, 40 x 36, name in 14 semibold, under it the version in 12: "v0.1.0" | first | second | first |
| 2. Search | second, 32 high | first, 28 high, under the three buttons | second |
| 3. The app's own pages, the main one first | 36 high | 32 | 38 |
| 4. A line, then "Settings" and "About" | the same | the same | the same |

- **The search is always there and never moves.** In a main window it finds what the window is about, "Find an app" or "Find a download", and in Settings it finds settings. A page has no second search.
- **Settings is one page here,** with its groups under each other. "General", "Files", and "Sites" are groups on it, not pages in the sidebar. An app without a sidebar opens [Settings](#settings) as a window of its own, and there every group is a page.
- **The version** has a "v" in front, everywhere.
- **The page** beside it starts with its title in 28. What filters or sorts comes under that at the right, a quiet line such as "168 apps, 106.6 GB" at the left.
- **Narrow**, under 760: the sidebar goes away and slides over the page from a menu button.
- The places and folders of OddExplorer are its content, not pages. Its Settings have this sidebar like all others.

Right: logo, search, pages, a line, Settings, About. Wrong: no search, Settings spread over three pages, a version without "v", an own order.

## Settings

![Settings with their sizes on the three systems](img/windows-settings.svg)

- **Window:** 800 x 634, never smaller than 500 x 440. It opens in the middle of the screen.
- **[Sidebar](#the-sidebar):** the same as in a main window. Here the pages are the groups of the settings. On Windows the title bar says "Settings" in 12. Mac has the search first. The chosen page has a grey ground and, on Windows only, a pill of 3 x 16 in the accent.
- **Order of pages:** General first, then one page per part of the app, then a line, then what is kept (History), a line, and About last.
- **General** always starts with these sections: Startup, Appearance, your own, Sound, Back up and reset.
- **About** has Updates, Help, Links, Support, Uninstall. The first two rows of Links are "GitHub", with "The source code. Report a bug here.", and "Discord", with "Ask a question or talk to others." It opens `https://discord.gg/SbqR2C2wBC` in the browser. At the end the logo, the version, and one line: "Free and open source screenshot tool".
- **A row** is a title, one sentence, and one control at the right. Two controls are two rows. Windows gives each row its own card with an icon of 20, and leaves 4 between them. Mac and Linux join the rows of a section into one box and show no icons.
- **Switches** are the system's own control. Windows puts the word On or Off at the left of it, Mac and Linux don't. Text and marks on the accent are white in the light and black in the dark on Windows, white on the others.
- **A change works at once.** There is no Save or Apply. A row that opens something is one big button with an arrow at its end.
- **Search** finds settings by title and sentence from the second letter, shows up to 8 with "Page > Section" under them, jumps to the row, and marks it for 1.2 s. Nothing found: "No matching settings".

Right: "**Countdown.** Time to get ready before recording starts." with a list at the right. Wrong: a tab bar on top, a tree, a gear inside Settings, a row with a paragraph, an OK button.

## Lists

![History, Recent captures, a page with a picture of the thing you change, a small window with a preview](img/app-parts.webp)

- **Pictures** are cards, 148 to 220 wide so that a row is full. Picture on top, name in 14, then when: "Just now", "12m ago". A pointed-at card gets one shade lighter, and a button with three dots comes in at the top right in 150 ms.
- **Rows** are 52 high or more, with a small picture of 64 x 44 or an icon at the left, name, time, and up to two buttons at the right.
- **Groups** are "Today", "Yesterday", then dates.
- A click opens. Delete deletes, Ctrl+C copies, dragging gives the file. "Select" turns on choosing many.
- Filters are in one row above the list, search under them. At the bottom one quiet line: "5 captures · 20.3 KB".
- Long lists load what can be seen. Nothing jumps when more comes in.

**Deleting** goes to the Recycle Bin or Trash if it can. Then it needs no question, or only one. Never three.

## Empty

![An empty list, an empty window that takes files, and a wrong one](img/windows-empty.svg)

One empty page for all: in the middle, a bit above the center, on the plain ground of the page.

| | In a window | In a small part: a pop-up, a panel, a page of Settings |
|---|---|---|
| Title | 20, semibold | 14, semibold, quiet |
| Sentence | 14, quiet, 4 below, at most 360 wide | 12, quiet, 4 below, at most 300 wide |
| Button | 16 below, the main one, only if it does the first thing | none |

- **A list** says what will be there, and how it gets there: "**No downloads yet.** Copy the address of a video and paste it above."
- **A window that starts with a file** says what to do: "**Drop files here.** Pictures, videos, sounds, PDFs, and tables." with the button "Choose files". The whole window takes the drop, and gets one shade lighter while a file is over it. No box and no dashed line around the words.
- **A search** without a result names that: "**No downloads match your search**", without a button.
- **An error** says what is safe and what to do: "**Couldn't load downloads.** Your files are fine." with the button "Try again".
- No picture, no icon, no joke, no tip about something else. An offer such as the right-click menu belongs to the first start and to Settings.

## Toasts

![Right and wrong toasts](img/windows-toasts.svg)

- 196 to 360 wide, 8 from the edges, bottom right on the screen with the pointer. Padding 16 at the left, else 12.
- They fade in for 140 ms without moving and slide out for 150 ms.
- They stay 4 seconds, 10 if there is a button, and as long as the pointer is on them. One that rings, such as a timer that is up, stays until it is answered.
- **One at a time.** A new one takes the place of the old one.
- A good result has no color and no check mark. An error has the error icon of the system, a warning its warning icon.
- If the result is a picture or a file, the toast *is* the picture, up to 332 x 220, and it can be dragged into another app. Its buttons of 32 x 32 come in when you point at it.
- It never takes the keyboard away from what you are doing.

## Questions

![Right and wrong questions](img/windows-answers.svg)

- 448 wide, as high as the text. No title bar. In the middle of the window that asks.
- Title 20, text 14, padding 24, buttons at least 96 x 32 with 8 between them.
- **The buttons say what they do:** "Delete" and "Cancel". Never "Yes", "No", or "OK".
- A dangerous one is red, in the red of the system.
- Escape cancels. Enter does what the main button says, but if that is dangerous, Cancel has the focus.
- Ask only if something is lost for good. Better: do it, and offer "Undo" in the toast.

## First start

![The first start on Windows and on a Mac, and the second page of an app with a shortcut](img/windows-start.svg)

Every app has it, and it is the same window in all of them. It takes ten seconds: who has read nothing and presses "Start" has an app that works.

| | |
|---|---|
| Window | **one**, 520 x 560, always that size, in the middle of the screen. No name in the title bar, only the button to close |
| Edges | 32 at the sides, 28 above the logo, 24 below the buttons. On a Mac and on Linux the logo starts under the title bar |
| Logo | on its tile, in the app's color, 56 x 56, at the left. 12 below it the title |
| Title | "Welcome to OddMail", 28 |
| Sentence | 4 below, 14, quiet, two lines at most: what you do and what you get |
| Questions | 20 below, one to three rows, as in [Settings](#settings) but without icons: title, one sentence, one control |
| Buttons | lower right, 96 x 32, 8 between them. The main one is always the last, on every system, because these go forward. In a [question](#questions) it is as the system has it |
| Dots | lower left, 8 x 8, only if there are two pages |

- **One page.** Its button is "Start".
- **A second page only for an app that you call with a shortcut.** It is "Try it": the shortcut in a row where it can be changed, and a place where the person presses it for real and sees what comes. The first page then has "Next", the second "Back" and "Start". One small line says where the app is afterwards: "OddMail waits next to the clock." No page that only explains, and no "You're all set!".
- **No "Skip setup".** Everything is set to what most people want, so "Start" is skipping. Closing the window does the same, but changes nothing in the system. Neither asks again.
- **Never two windows.** The main window opens when this one is closed, not behind it. Text that doesn't fit scrolls, and the buttons stay where they are.
- **A file comes first.** Who opens the app by double-clicking a file, from the right-click menu, or from the terminal gets the job done. The first start waits for the next time the app is opened by itself.
- **After an update** nobody sees it who used the app before.

### Which questions

Ask only if all three are true. Everything else goes to Settings with a good default.

1. The app can't find it out by itself.
2. If the guess is wrong, most people are annoyed on the first day.
3. It can be answered without having used the app.

| App | First page | Second page |
|---|---|---|
| OddConverter | Show in the right-click menu | |
| OddPDFs | Open PDFs with OddPDFs | |
| OddZip | When an archive is opened, show in the right-click menu, open archives with OddZip | |
| OddUninstaller | Quiet uninstallers | |
| OddDownloader | Save to, the helpers it needs | |
| OddClipboard | Start when you sign in | Shortcut, then paste something |
| OddVoice | What you speak, the speech model, start when you sign in | Shortcut, then say something |
| OddExplorer | Which files it finds, start when you sign in | Shortcut, then find a file |

A permission that a Mac or Linux needs is one more row on the page where it is used, with "Allow". Not here: updates, sounds, dark pages, your name, a history, the terminal, an account, an email, a donation.

**Something to download first,** such as a speech model, is a row as well: what it is for, its size, and the button "Download". Nothing is loaded before that is pressed. Then the row shows how far it is, with "Cancel". "Start" works in the meantime, the download goes on, and the main window shows the same row until it is done. If it was not taken, the app asks when it is needed.

Right: logo on its color, one sentence, one question, "Start". Wrong: the logo without its tile, a window as high as its text, two windows, four pages, a question about updates, "Later" beside "Get them".

## Tray and menu bar

- The burst without the tile. White on a dark taskbar, black on a light one, a template picture on a Mac. The app's color isn't there. `logo.py build` makes them all.
- A click does the main thing. The person can change that in Settings. The menu has what the app does first, a line, its windows, a line, "Quit" last.
- Only an app that does something in the background has an icon there.
- A small red dot at the lower right shows that something is running, such as a recording.

## What's new

After an update, once, at the lower right, 16 from the edges, 448 wide: logo, "What's new in OddMail", the short list, and "Close". It never takes the focus. New people don't see it.

## Your main window

Settings are the pattern for quiet windows. The window where the work happens belongs to your app and may look different, but:

- the content is the biggest thing, and tools stay at the edge
- a tool is an icon of 20 in a button of 32, with its name and shortcut in a tip
- one main button, at the place where your eye ends
- progress shows what is being done and how far, and can be canceled: "Making it smaller... 40%"
- a long job goes on when you look at something else, and says so in a toast when it's done
