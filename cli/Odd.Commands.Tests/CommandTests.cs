using System.Diagnostics;
using System.Text;
using Example;

namespace Odd.Commands.Tests;

public sealed class CommandTests : IDisposable
{
    private readonly string _root = Directory.CreateTempSubdirectory("odd-commands-").FullName;
    private static CancellationToken Stop => TestContext.Current.CancellationToken;

    public void Dispose() => Directory.Delete(_root, recursive: true);

    private string Write(string name, string text)
    {
        var path = Path.Combine(_root, name);
        Directory.CreateDirectory(Path.GetDirectoryName(path)!);
        File.WriteAllText(path, text);
        return path;
    }

    /// <summary>In a pipe, or with <paramref name="answers"/> in a terminal.</summary>
    private static async Task<(int Code, string Out, string Error)> Do(string[] typed, string? answers = null, string? input = null, Stream? result = null)
    {
        var (output, error) = (new StringWriter { NewLine = "\n" }, new StringWriter { NewLine = "\n" });
        using var terminal = new Terminal(output, error, answers, input is null ? null : new MemoryStream(Encoding.UTF8.GetBytes(input)), result);
        var code = await Sample.Program.RunAsync(typed, terminal, Stop);
        return (code, output.ToString(), error.ToString());
    }

    [Fact]
    public async Task Options_can_stand_anywhere_and_in_both_forms()
    {
        var (a, b) = (Write("a.txt", "1\n"), Write("b.txt", "1\n2\n"));
        foreach (var typed in new string[][] { ["count", "--sort", "lines", a, b], ["count", a, b, "--sort=lines"], ["count", a, "--sort", "LINES", "--", b] })
        {
            var (code, text, _) = await Do(typed);
            Assert.Equal((0, $"       2  {b}\n       1  {a}\n"), (code, text));
        }
    }

    [Theory]
    [InlineData("There is no command \"cuont\". Did you mean count?", "cuont")]
    [InlineData("There is no option --josn. Did you mean --json?", "count", "a", "--josn")]
    [InlineData("There is no option -x.", "count", "a", "-x")]
    [InlineData("FILE is missing.", "count")]
    [InlineData("\"6\" is too much.", "wait", "5", "6")]
    [InlineData("--sort can be name or lines, not \"size\".", "count", "a", "--sort", "size")]
    [InlineData("--sort needs something after it: --sort name|lines.", "count", "a", "--sort")]
    [InlineData("--sort needs something after it: --sort name|lines.", "count", "a", "--sort", "--json")]
    [InlineData("--sort is there twice.", "count", "a", "--sort", "name", "--sort", "lines")]
    [InlineData("--json takes no value.", "count", "a", "--json=1")]
    [InlineData("--limit needs a size such as 10MB, not \"much\".", "join", "-", "-o", "new.txt", "--limit", "much")]
    public async Task A_mistake_says_what_to_change(string message, params string[] typed)
    {
        Directory.SetCurrentDirectory(_root);
        var (code, text, error) = await Do(typed);
        Directory.SetCurrentDirectory(Path.GetTempPath());
        Assert.Equal((2, ""), (code, text));
        Assert.StartsWith($"oddsample: {message}\nSee: oddsample", error);
        Assert.Empty(Directory.GetFiles(_root));
    }

    [Theory]
    [InlineData("10MB", 10_000_000)]
    [InlineData("1.5 GiB", 1_610_612_736)]
    [InlineData("500k", 500_000)]
    [InlineData("7", 7)]
    [InlineData("7B", 7)]
    public async Task Sizes_are_read(string text, long bytes)
    {
        long? size = null;
        var program = new CommandLine("x", "x", new Command("size", "Sizes.", run => { size = run.Size("--limit"); return Task.CompletedTask; })
            { Options = [new("--limit SIZE", "x")], Examples = ["size"] });
        using var terminal = new Terminal(TextWriter.Null, TextWriter.Null);
        Assert.Equal(0, await program.RunAsync(["size", "--limit", text], terminal, Stop));
        Assert.Equal(bytes, size);
    }

    [Fact]
    public async Task Wildcards_work_on_every_system()
    {
        Write("x/a.txt", "");
        Write("x/B.txt", "");
        Write("y/c.txt", "");
        Write("y/.hidden.txt", "");
        Write("y/c.png", "");
        var (code, text, _) = await Do(["count", Path.Combine(_root, "?", "*.txt")]);
        Assert.Equal(0, code);
        Assert.Equal(["a.txt", "B.txt", "c.txt"], text.Trim().Split('\n').Select(l => Path.GetFileName(l)));
        (code, _, var error) = await Do(["count", Path.Combine(_root, "*.zip")]);
        Assert.Equal((1, $"oddsample: {Path.Combine(_root, "*.zip")}: Nothing fits.\n0 files.\n"), (code, error));
    }

    [Fact]
    public async Task One_bad_file_does_not_stop_the_others()
    {
        var (good, bad) = (Write("good.txt", "1\n"), Path.Combine(_root, "bad.txt"));
        var (code, text, error) = await Do(["count", bad, good, "--quiet"]);
        Assert.Equal((1, $"       1  {good}\n", $"oddsample: {bad}: There is no such file.\n"), (code, text, error));
    }

    [Fact]
    public async Task Json_is_one_object_on_each_line_and_plain_ascii()
    {
        var file = Write("süß.txt", "1\n");
        var (_, text, error) = await Do(["count", file, file, "--json"]);
        Assert.Equal("2 files.\n", error);
        Assert.All(text, c => Assert.True(c < 128));
        foreach (var line in text.TrimEnd().Split('\n'))
        {
            var one = System.Text.Json.JsonDocument.Parse(line).RootElement;
            Assert.Equal((file, 1), (one.GetProperty("file").GetString(), one.GetProperty("lines").GetInt32()));
        }
    }

    [Fact]
    public async Task Pipes_give_files_and_names_and_take_the_result()
    {
        Assert.Equal((0, "       3  \n"), (await Do(["count", "-", "--quiet"], input: "1\n2\n3\n")) is var (code, text, _) ? (code, text) : default);
        var (a, b) = (Write("a.txt", "a"), Write("b.txt", "b"));
        Assert.Equal(2, (await Do(["count", "--files-from", "-"], input: $"{a}\r\n\n{b}\n")).Out.Count(c => c == '\n'));
        using var result = new MemoryStream();
        Assert.Equal((0, "", ""), await Do(["join", a, b, "-o", "-"], result: result));
        Assert.Equal("ab", Encoding.UTF8.GetString(result.ToArray()));
        Assert.Equal(2, (await Do(["join", a, "-o", "-"], answers: "")).Code);
    }

    [Fact]
    public async Task Replacing_asks_in_a_terminal_and_never_in_a_script()
    {
        var (a, all) = (Write("a.txt", "new"), Write("all.txt", "old"));
        string[] typed = ["join", a, "-o", all];

        var (code, _, error) = await Do(typed);
        Assert.Equal((3, $"oddsample: Replace {all}? Add --yes if you want that. Nothing was changed.\n"), (code, error));
        Assert.Equal(3, (await Do(typed, answers: "n\n")).Code);
        Assert.Equal(3, (await Do(typed, answers: "\n")).Code);
        Assert.Equal("old", File.ReadAllText(all));

        (code, _, error) = await Do(typed, answers: "y\n");
        Assert.Equal((0, $"Replace {all}? [y/N] ", "new"), (code, error, File.ReadAllText(all)));
        File.WriteAllText(all, "old");
        Assert.Equal((0, "new"), ((await Do([.. typed, "--yes"])).Code, File.ReadAllText(all)));
        Assert.Equal(2, Directory.GetFiles(_root).Length);
    }

    [Fact]
    public async Task What_fails_leaves_nothing_half_made()
    {
        var a = Write("a.txt", "12345");
        var (code, _, error) = await Do(["join", a, "-o", Path.Combine(_root, "all.txt"), "--limit", "3"]);
        Assert.Equal((1, "oddsample: The result is larger than the limit. Nothing was written.\n"), (code, error));
        Assert.Equal([a], Directory.GetFiles(_root));
    }

    [Fact]
    public async Task Help_is_the_same_everywhere()
    {
        var all = (await Do(["--help"])).Out;
        Assert.Contains("count FILE...", all);
        Assert.Contains("completions SHELL", all);
        Assert.Contains("130 when it was", all.ReplaceLineEndings(" "));
        Assert.All(all.Split('\n'), line => Assert.True(line.TrimEnd().Length <= 80, line));
        Assert.Equal(all, (await Do(["help"])).Out);
        Assert.Equal((2, all), (await Do([])) is var (code, text, _) ? (code, text) : default);
        var one = (await Do(["join", "a", "--help"])).Out;
        Assert.Contains("-o, --output PATH", one);
        Assert.Contains("oddsample join a.txt b.txt -o all.txt", one);
        Assert.Equal(one, (await Do(["help", "join"])).Out);
        Assert.Equal("oddsample ", (await Do(["--version"])).Out[..10]);
    }

    [Fact]
    public void The_page_of_commands_is_up_to_date()
    {
        var file = Path.Combine(AppContext.BaseDirectory[..AppContext.BaseDirectory.LastIndexOf("cli", StringComparison.Ordinal)], "cli", "Example", "COMMANDS.md");
        var page = Help.Markdown(Sample.Program, "The commands of the example");
        if (Environment.GetEnvironmentVariable("UPDATE_COMMANDS") is not null)
            File.WriteAllText(file, page.ReplaceLineEndings("\n"));
        Assert.Equal(page.ReplaceLineEndings("\n"), File.ReadAllText(file).ReplaceLineEndings("\n"));
    }

    [Fact]
    public void A_copied_command_means_the_same_words()
    {
        string[] words = ["pack", "my holiday", "it's", "$HOME `x`", "a.zip", "", "ä\"b", "x;y", "‘q’"];
        Assert.Equal("oddzip pack 'my holiday' 'it''s'", Quoting.Line("oddzip", words[..3], powershell: true));
        Assert.Equal("oddzip pack 'my holiday' 'it'\\''s'", Quoting.Line("oddzip", words[..3], powershell: false));
        if (!OperatingSystem.IsWindows())
            Assert.Equal(string.Join('\n', words) + "\n", Shell("sh", "-c", Quoting.Line("printf '%s\\n'", words, false)));
    }

    [Fact]
    public void The_path_keeps_what_was_there()
    {
        const string before = @"%USERPROFILE%\bin;C:\Tools\;";
        var after = OnPath.With(before, @"C:\Apps\OddZip\cli");
        Assert.Equal(before + @"C:\Apps\OddZip\cli", after);
        Assert.Equal(after, OnPath.With(after, @"c:\apps\oddzip\cli\"));
        Assert.Equal(before.TrimEnd(';'), OnPath.Without(after, @"C:\Apps\OddZip\cli").TrimEnd(';'));
        Assert.Equal(@"C:\a", OnPath.With("", @"C:\a"));
    }

    /// <summary>Only on GitHub's machines: it changes the path of whoever is signed in.</summary>
    [Fact]
    public void A_new_terminal_finds_the_command()
    {
        Assert.SkipUnless(Environment.GetEnvironmentVariable("GITHUB_ACTIONS") == "true", "Only on GitHub's machines.");
        var program = Program();
        OnPath.Add("oddsample", program);
        OnPath.Add("oddsample", program);
        // A new terminal: with the path as the system has it now, not with the one of this test.
        string Version() => OperatingSystem.IsWindows()
            ? Shell("powershell", "-NoProfile", "-Command", "$env:Path = [Environment]::GetEnvironmentVariable('Path', 'User'); oddsample --version")
            : Shell("sh", "-c", "PATH=$HOME/.local/bin:$PATH; oddsample --version");
        Assert.Equal("oddsample 1.2.3", Version().Trim());
        OnPath.Remove("oddsample", program);
        Assert.DoesNotContain("1.2.3", Version());
    }

    [Theory]
    [InlineData("bash", "oddsample c", "count", "completions")]
    [InlineData("bash", "oddsample count --s", "--sort")]
    [InlineData("bash", "oddsample count --sort ", "name", "lines")]
    [InlineData("zsh", "", "")]
    [InlineData("fish", "oddsample c", "count", "completions")]
    [InlineData("fish", "oddsample count --so", "--sort")]
    [InlineData("fish", "oddsample count --sort ", "name", "lines")]
    [InlineData("pwsh", "oddsample c", "count", "completions")]
    [InlineData("pwsh", "oddsample count --s", "--sort")]
    [InlineData("pwsh", "oddsample count --sort ", "name", "lines")]
    public async Task Completions_offer_what_fits(string shell, string typed, params string[] offered)
    {
        Assert.SkipUnless(Has(shell), $"There is no {shell} here.");
        var script = Path.Combine(_root, "completions." + (shell == "pwsh" ? "ps1" : shell));
        await File.WriteAllTextAsync(script, (await Do(["completions", shell])).Out + "\n", Stop);
        var words = typed.Split(' ');
        var given = shell switch
        {
            "bash" => Shell("bash", "-c", $"source '{script.Replace('\\', '/')}'; COMP_WORDS=({string.Join(' ', words.Select(w => $"'{w}'"))}); COMP_CWORD={words.Length - 1}; _oddsample; printf '%s\\n' \"${{COMPREPLY[@]}}\""),
            "fish" => Shell("fish", "--no-config", "-c", $"source '{script}'; complete -C '{typed}' | string replace -r '\\t.*' ''"),
            "zsh" => Shell("zsh", "-f", "-c", $"autoload -U compinit; compinit -D -u; source '{script}'; print $_comps[oddsample]").Replace("_oddsample", ""),
            _ => Shell("pwsh", "-NoProfile", "-Command", $". '{script}'; (TabExpansion2 '{typed}' {typed.Length}).CompletionMatches.CompletionText"),
        };
        Assert.Equal(offered.Order(), given.Split('\n').Select(l => l.Trim()).Where(l => l.Length > 0).DefaultIfEmpty("").Order());
    }

    [Fact]
    public async Task The_real_program_stops_cleanly_and_works_in_pipes()
    {
        var file = Write("süß 🙂.txt", "1\n2\n");
        Assert.Equal($"       2  {file}\n", Shell(Program(), "count", file, "--quiet").ReplaceLineEndings("\n"));
        if (OperatingSystem.IsWindows())
            return; // Ctrl+C can't be sent to a hidden program here. The code behind it is the same.
        using var waiting = Start(Program(), "wait", "30");
        Assert.Equal("Waiting.", await waiting.StandardError.ReadLineAsync(Stop));
        Shell("kill", "-INT", waiting.Id.ToString());
        await waiting.WaitForExitAsync(Stop).WaitAsync(TimeSpan.FromSeconds(5), Stop);
        Assert.Equal((130, "oddsample: Stopped."), (waiting.ExitCode, (await waiting.StandardError.ReadToEndAsync(Stop)).Trim()));
    }

    private static string Program() => Path.Combine(AppContext.BaseDirectory, OperatingSystem.IsWindows() ? "oddsample.exe" : "oddsample");

    private static bool Has(string program) => (Environment.GetEnvironmentVariable("PATH") ?? "").Split(Path.PathSeparator)
        // The bash of Windows itself is Linux in a box, and may not be set up.
        .Where(p => !p.Contains("System32", StringComparison.OrdinalIgnoreCase) && !p.Contains("WindowsApps", StringComparison.OrdinalIgnoreCase))
        .Any(p => File.Exists(Path.Combine(p, program)) || File.Exists(Path.Combine(p, program + ".exe")));

    private static Process Start(string program, params string[] words)
    {
        if (OperatingSystem.IsWindows() && program == "bash")
            program = (Environment.GetEnvironmentVariable("PATH") ?? "").Split(';').Where(p => !p.Contains("System32", StringComparison.OrdinalIgnoreCase)).Select(p => Path.Combine(p, "bash.exe")).First(File.Exists);
        return Process.Start(new ProcessStartInfo(program, words)
        {
            CreateNoWindow = true, RedirectStandardOutput = true, RedirectStandardError = true, RedirectStandardInput = true,
            StandardOutputEncoding = Encoding.UTF8, StandardErrorEncoding = Encoding.UTF8,
        })!;
    }

    private static string Shell(string program, params string[] words)
    {
        using var process = Start(program, words);
        process.StandardInput.Close();
        var error = process.StandardError.ReadToEndAsync(Stop);
        var text = process.StandardOutput.ReadToEnd();
        process.WaitForExit();
        return text.Length > 0 ? text : error.Result.Length > 0 ? "error: " + error.Result : "";
    }
}
