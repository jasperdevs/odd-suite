# The shared command line

Every Odd app does everything from the terminal too. How that looks to people is in [`design/command-line.md`](../design/command-line.md). Here is the code for it: you describe a command once, and the reading of options, the help, the completions for four shells, and the page in your repository come from that.

## Take it over

1. Copy `cli/Odd.Commands` into your repository and reference it. When it changes here, copy it again. Change it only here.
2. Make a list of commands beside your engine, like [`Example/Program.cs`](Example/Program.cs), so that the program, the window, and the tests can all use it.
3. Your console project is one line: `return await Commands.Program.RunAsync(args);`
4. Copy the test `The_page_of_commands_is_up_to_date` for your `docs/COMMANDS.md`.

```csharp
new Command("pack FILE...", "Packs files and folders.", PackAsync)
{
    Options = [Option.Output, new("--split SIZE", "cut into parts, such as 100MB"), Option.Yes, Option.Quiet],
    Examples = ["pack holiday", "pack *.jpg -o holiday.zip"],
}

static async Task PackAsync(Run run)
{
    var split = run.Size("--split");
    foreach (var file in run.Files())
        ...
}
```

What stands in the text is what it does: `FILE...` needs one or more, `[ID]` can be missing, `--sort name|size` allows only these two, `--only PATH...` can be given more than once, and `-o, --output` has a short form. A mistake gets its sentence by itself, with "Did you mean".

| You need | Take |
|---|---|
| What was typed | `run.Words` `run.Has` `run.Value` `run.Values` `run.Number` `run.Size` |
| Files, with `*`, `-`, and `--files-from` | `run.Files()`, then `run.OpenRead(file)` |
| Write a file, or to a pipe for `-` | `run.SaveAsync`. It asks before it replaces one, and leaves nothing half-made |
| A result | `run.Result`, as text or with `--json` |
| A note, a file that didn't work, how far it is | `run.Note` `run.Fail` `run.Progress` |
| Ask | `run.Confirm("Remove 3 files?")` |
| Ctrl+C | `run.Stop` |
| Words for your engine's exceptions | `Explain` of the `CommandLine` |
| Old names, or files without a command | `Also` of the `Command`, `Usual` of the `CommandLine` |
| "Copy as command" in the window | `Quoting.Line("odddownloader", words)` |
| The command in every new terminal | `OnPath.Add` and `OnPath.Remove` |

## Quick to start

Publish the program with `-p:PublishAot=true` if your engine allows it. Measured with the example on December 24, 2026, from the start to the end of `oddsample count FILE --json`, the middle of 20 runs on an Intel Core Ultra 7 265K with Windows 11 and .NET 9.0:

| | |
|---|---|
| `PublishAot` | 45 ms |
| `PublishReadyToRun` | 115 ms |
| neither | 130 ms |

What loads libraries only when a command needs them starts sooner too. `--help` should never wait for an engine.

## Check it

```
dotnet test cli/Odd.Commands.Tests
```

GitHub does it on Windows, Mac, and Linux, with PowerShell, bash, zsh, and fish, and there it also puts the command on the path and takes it off again. After changing a command of the example, run it once with `UPDATE_COMMANDS=1`.
