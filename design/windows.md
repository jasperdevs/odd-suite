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

## Settings

![Settings with their sizes on the three systems](img/windows-settings.svg)

- **Window:** 800 x 634, never smaller than 500 x 440. It opens in the middle of the screen.
- **Sidebar:** logo without the tile, 40 x 36, name, version, search, then the pages. On Windows the title bar says "Settings" in 12. Mac has the search first. The chosen page has a grey ground and, on Windows only, a pill of 3 x 16 in the accent.
- **Order of pages:** General first, then one page per part of the app, then a line, then what is kept (History), a line, and About last.
- **General** always starts with these sections: Startup, Appearance, your own, Sound, Back up and reset.
- **About** has Updates, Help, Links, Support, Uninstall. The first two rows of Links are "GitHub", with "The source code. Report a bug here.", and "Discord", with "Ask a question or talk to others." It opens `https://discord.gg/SbqR2C2wBC` in the browser. At the end the logo, the version, and one line: "Free and open source screenshot tool".
- **A row** is a title, one sentence, and one control at the right. Two controls are two rows. Windows gives each row its own card with an icon of 20, and leaves 4 between them. Mac and Linux join the rows of a section into one box and show no icons.
- **Switches** are the system's own control. Windows puts the word On or Off at the left of it, Mac and Linux don't. Text and marks on the accent are white in the light and black in the dark on Windows, white on the others.
- **A change works at once.** There is no Save or Apply. A row that opens something is one big button with an arrow at its end.
- **Search** finds settings by title and sentence from the second letter, shows up to 8 with "Page > Section" under them, jumps to the row, and marks it for 1.2 s. Nothing found: "No matching settings".
- **Narrow**, under 760: the sidebar goes away and slides over the page from a menu button.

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

Two lines in the middle, a bit above the center, at most 300 wide. No picture, no icon, no button, unless something went wrong and can be tried again.

> **No captures yet**
> Screenshots will appear here after capture.

If a search finds nothing, name that: "No screenshots match your search". An error: "**Couldn't load captures.** Your files are fine. Try again." with [Retry].

If your app starts with nothing, like OddZip or OddPDFs, the empty window is the place to drop a file. It has one sentence and one button: "Drop a file here, or choose one." The whole window takes the drop.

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

- One window of 520 x 672 with three or four steps, and four dots that show where you are.
- "Skip setup" is always there. "Back", "Next", and on the last step "Get started".
- **1. Welcome to OddMail**, with the logo and the one choice that matters most. **2. How it works**, a small moving picture and up to four steps. **3.** Choices, already set to what most people want. **4. You're all set!**, and where to find the app again.
- An app that is only a window, with no shortcut and no tray icon, needs no first start. It opens empty and says what to do.
- Closing it is fine. Nothing is asked twice, and nothing here asks for an account, an email, or a donation.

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
