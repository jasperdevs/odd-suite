using System.Text.Json.Serialization;
using Example;
using Odd.Commands;

return await Sample.Program.RunAsync(args);

namespace Example
{
    /// <summary>A program with one command of each kind. An app has its own list like this one, beside its engine.</summary>
    public static class Sample
    {
        public static readonly CommandLine Program = new("oddsample", "counts lines and joins files.",
            new Command("count FILE...", "Counts the lines of files.", CountAsync)
            {
                Options = [new("--sort name|lines", "in which order"), Option.FilesFrom, Option.Json, Option.Quiet],
                Examples = ["count notes.txt", "count *.txt --sort lines", "count *.txt --json", "cat notes.txt | oddsample count -"],
            },
            new Command("join FILE...", "Writes files one after the other into a new one.", JoinAsync)
            {
                Options = [Option.Output, new("--limit SIZE", "stop when the result is larger, such as 10MB"), new("--skip WORD...", "leave out files with this in their name"), Option.Yes, Option.DryRun, Option.Quiet],
                Examples = ["join a.txt b.txt -o all.txt", "join *.txt -o - > all.txt"],
            },
            new Command("wait [SECONDS]", "Waits, to try out Ctrl+C.", WaitAsync) { Examples = ["wait 5"] });

        private static async Task CountAsync(Run run)
        {
            var all = new List<Counted>();
            var files = run.Files();
            foreach (var file in files)
            {
                run.Progress(all.Count, files.Count, file);
                try
                {
                    using var reader = new StreamReader(run.OpenRead(file));
                    long lines = 0;
                    while (await reader.ReadLineAsync(run.Stop) is not null)
                        lines++;
                    all.Add(new Counted(file == "-" ? null : Path.GetFullPath(file), lines));
                }
                catch (FileNotFoundException)
                {
                    run.Fail(file, "There is no such file.");
                }
            }
            if (run.Value("--sort") == "lines")
                all.Sort((a, b) => b.Lines.CompareTo(a.Lines));
            foreach (var one in all)
                run.Result(one, Json.Default.Counted, c => $"{c.Lines,8}  {c.File}");
            run.Note($"{all.Count} files.");
        }

        private static async Task JoinAsync(Run run)
        {
            var output = run.Value("--output") ?? throw new Mistake("Where to? Add -o and a name.");
            var files = run.Files().Where(f => !run.Values("--skip").Any(f.Contains)).ToList();
            if (run.Has("--dry-run"))
            {
                run.Out.WriteLine($"Would write {files.Count} files into {output}.");
                return;
            }
            await run.SaveAsync(output, async to =>
            {
                foreach (var file in files)
                {
                    await using var from = run.OpenRead(file);
                    await from.CopyToAsync(to, run.Stop);
                    if (run.Size("--limit") is { } limit && to.CanSeek && to.Length > limit)
                        throw new IOException("The result is larger than the limit. Nothing was written.");
                }
            });
            if (output != "-")
                run.Out.WriteLine(Path.GetFullPath(output));
        }

        private static Task WaitAsync(Run run)
        {
            run.Note("Waiting.");
            return Task.Delay(TimeSpan.FromSeconds(run.Words.Count > 0 ? int.Parse(run.Words[0]) : 60), run.Stop);
        }
    }

    public sealed record Counted(string? File, long Lines);

    [JsonSourceGenerationOptions(PropertyNamingPolicy = JsonKnownNamingPolicy.CamelCase)]
    [JsonSerializable(typeof(Counted))]
    public partial class Json : JsonSerializerContext;
}
