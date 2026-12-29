# The command line

Whatever a person can do in the window, a script can do too, just as well. That is a part of every Odd app, like being fast. The code for all of this is in [`cli/`](../cli/README.md), so you only write the commands.

OddSnap started it: `OddSnap.exe capture`, `text`, `pin a.png`. One everyday word for one thing, and no option you have to know. Keep that.

## Names

One command per app, its name in small letters: `oddconverter`, `odduninstaller`, `odddownloader`. OddKeys runs in the browser and has none. No short forms such as `od`, because nobody guesses them.

- **A command is a verb the person would say:** `odddownloader convert talk.mp4 --to mp3`. A list may be a noun: `odduninstaller history`.
- **The word is the one in the window.** If the page says "History", the command is `history`.
- **What you work on comes first, what comes out has `-o`.** Never the result as the first word: it is too easy to write over a file.
- **One main job may do without a verb:** `oddconverter photo.heic --to jpg`.

These commands are the same in every app that has the thing:

| | |
|---|---|
| `settings`, `settings NAME`, `settings NAME VALUE` | shows all, shows one, changes one |
| `open [FILE...]` | opens the window. Nothing else ever does |
| `update`, `update --check` | gets the newest version, or only says if there is one |
| `completions SHELL` | for powershell, bash, zsh, and fish |
| `help [COMMAND]` | the same as `--help` |

## Options

| Option | |
|---|---|
| `-o, --output PATH` | Where the result goes: a file, or a folder for several. `-` writes to a pipe |
| `--json` | One JSON object on each line |
| `--quiet` | No progress and no notes. Results and errors stay |
| `--yes` | Answers every question with yes, also whether a file may be replaced |
| `--dry-run` | Shows what would happen, and changes nothing |
| `--files-from FILE` | Takes the names from a file, one on each line. `-` reads a pipe |
| `-h, --help` and `--version` | |

Your own options are whole words from the window, `--quality`, not `-q`. `--fast` instead of `--compression-level 1`. The value stands behind a space or a `=`. A size is written `10MB`, a time `1:20`, pages `1-3,7`. `--force` is only for something that `--yes` should not do, and the help says what.

**A `-` as a file is what comes through the pipe,** not a list of names. For names there is `--files-from -`. Only where a command takes names and no files at all, as in `odduninstaller remove`, is `-` a list of them.

`*` and `?` work on all systems, also where the terminal doesn't fill them in. Everything behind `--` is a file, even `-odd name.txt`.

## What it writes

**Results go to the normal output, and nothing else does.** Notes, questions, errors, and progress go to the error output. So `odduninstaller list > apps.txt` has only the apps in it.

A command that makes something writes the full path of it, one on each line, so that the next program can go on with it.

**Errors** are one sentence on what happened, with the name of the program in front. A mistake also says where to look:

```
oddconverter: beach.heic: There is no such file.
```
```
odddownloader: There is no option --ouput. Did you mean --output?
See: odddownloader convert --help
```

The rules for errors in [words.md](words.md) hold here too: no "failed", no "invalid", no "sorry". One file that doesn't work never stops the others.

**Progress** is one line that writes over itself and goes away at the end: ` 42 %  beach.mov`. No bars, no spinning. It is only there in a terminal.

**Colors** aren't needed. If you have a good reason for one, only in a terminal and never when `NO_COLOR` is set. Never say something with a color alone.

**Questions** come only in a terminal, and Enter means no: `Replace C:\Pictures\all.zip? [y/N]`. In a script nobody answers, so there it changes nothing, says "Add --yes if you want that", and ends with 3. Something that removes shows first what it would remove.

**Ctrl+C** stops within a second. What was half made is gone, and what was finished stays.

## JSON

One object on each line for each result, as soon as it is there. PowerShell reads that with `| ConvertFrom-Json`, and `jq` reads it as it is.

```
{"file":"C:\\Pictures\\a.heic","output":"C:\\Pictures\\a.jpg","bytes":184320}
{"file":"C:\\Pictures\\b.heic","error":"in-use","message":"Another program has the file open."}
```

- Names are English, in camelCase, and whole words. Sizes are bytes, times are ISO 8601 with their zone, lengths are seconds, paths are full.
- `error` is a short word that never changes. `message` is for people and can change.
- **A field is a promise.** You may add one, but never rename or remove one or give it another meaning. All of them are in `docs/COMMANDS.md`.

## Exit codes

| | |
|---|---|
| 0 | Done |
| 1 | Not, or not all of it: a file did not work, or a search found nothing |
| 2 | The command is wrong. Nothing was done |
| 3 | Nobody said yes. Nothing was changed |
| 130 | Stopped with Ctrl+C |

## Help

`odddownloader` alone shows all commands. `odddownloader help convert` and `odddownloader convert --help` show one, with every option and examples. Each command has at least one example that works when it is copied. It fits in 80 columns.

```
odddownloader gets the video or the sound of a link.

  search WORDS     Looks for videos.
  info LINK        Shows the sizes, chapters, and subtitles.
  convert FILE...  Makes another kind of file.

Examples:
  odddownloader convert talk.mp4 --to mp3
```

The sentence of a command begins with a verb and ends with a period. That of an option begins small and has none.

## Everything is there

`docs/COMMANDS.md` is made from the commands, and a test keeps it current. `docs/FEATURES.md` has every feature of the window beside its command, and a test fails when one has none. What really can't work without a window stands there with one sentence on why.

The window has "Copy as command" where somebody may want to do the same again: beside the finished job, in the history. It copies one line that can be pasted.

## In every new terminal

The command comes with every download, and works in the next terminal that is opened, without admin rights.

| | |
|---|---|
| Windows | The program is in a folder of its own beside the app, `command\odddownloader.exe`. Windows takes `odddownloader.exe` and `OddDownloader.exe` for the same file, so they can't be neighbors. Setup and updates put this folder on the person's own path, and removing the app takes it off |
| Linux | A `.deb` puts it into `/usr/bin`. An AppImage makes a link in `~/.local/bin` on its first start |
| Mac | A link in `~/.local/bin`. A Mac doesn't look there by itself, so Settings offers to add it to `~/.zprofile`, and says so |

Settings has a switch for it: **Use in the terminal.** "Type odddownloader in any new terminal." A portable copy leaves the path alone until this is on.

## On the website

After "Good to know" comes **"In the terminal too"**. One sentence: "Everything OddMail does, a script can do as well." Then three to five commands that somebody would really use, from simple to clever, the last one with a pipe or `--json`.

- A dark plate in `--brand-dark`, radius 16, in the system's font for code: `ui-monospace, "Cascadia Mono", Consolas, monospace`, 16 px. No window drawn around it, no three dots, no `$` in front.
- Each command has a line above it that says in a few words what it does, and a button that copies exactly the command. For 1.4 seconds the button then says "Copied".
- A long command can be scrolled inside its line. It doesn't break, because then nobody knows where the Enter goes.
- Below it a link: "All commands", to `docs/COMMANDS.md`.
- Only commands that work in the version that can be downloaded.

Take [`Commands.tsx`](../site/src/components/Commands.tsx), and see it on [the design page](https://jasperdevs.github.io/odd-suite/design/). The README has the same section with the same commands, each in a block of its own, so that GitHub shows its copy button.
