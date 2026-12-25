using System.Diagnostics;
using Example;
using Odd.Core;

namespace Odd.Core.Tests;

/// <summary>The border, seen from C#. Rust has its own tests for the other side.</summary>
public sealed class EngineTests : IDisposable
{
    private readonly string _root = Directory.CreateTempSubdirectory("odd-core-").FullName;
    private static CancellationToken Stop => TestContext.Current.CancellationToken;

    public void Dispose() => Directory.Delete(_root, recursive: true);

    private string Write(string name, string text)
    {
        var path = Path.GetFullPath(name, _root);
        Directory.CreateDirectory(Path.GetDirectoryName(path)!);
        File.WriteAllText(path, text);
        return path;
    }

    private async Task<Dictionary<string, Entry>> Walk()
    {
        var all = new Dictionary<string, Entry>();
        var unread = await Files.WalkAsync([_root], folder =>
        {
            foreach (var entry in folder.Entries)
                all.Add(Path.Combine(folder.Path, entry.Name), entry);
        }, cancel: Stop);
        Assert.Empty(unread);
        return all;
    }

    [Fact]
    public async Task Walk_finds_the_same_as_dotnet()
    {
        for (var i = 0; i < 300; i++)
            File.SetLastWriteTimeUtc(Write($"a{i % 5}/b{i % 11}/{i} süß 🙂.txt", new string('x', i)), Day(i));
        Directory.CreateDirectory(Path.Combine(_root, "empty"));

        var all = await Walk();

        var expected = new DirectoryInfo(_root).EnumerateFileSystemInfos("*", SearchOption.AllDirectories).ToDictionary(i => i.FullName);
        Assert.Equal(expected.Keys.Order(), all.Keys.Order());
        foreach (var (path, info) in expected)
        {
            Assert.Equal(info is DirectoryInfo ? EntryKind.Folder : EntryKind.File, all[path].Kind);
            Assert.Equal((info as FileInfo)?.Length ?? 0, all[path].Size);
            if (info is FileInfo)
                Assert.Equal(Day(int.Parse(info.Name.Split(' ')[0])), all[path].Changed.UtcDateTime);
        }
    }

    /// <summary>Some of them before 1970, where the time turns negative.</summary>
    private static DateTime Day(int i) => DateTime.UnixEpoch.AddDays(i - 100).AddMilliseconds(i);

    [Fact]
    public async Task Walk_does_not_follow_a_link()
    {
        Write("a/file.txt", "");
        if (OperatingSystem.IsWindows())
        {
            // A junction needs no rights, a symbolic link does.
            using var make = Process.Start(new ProcessStartInfo("cmd", ["/c", "mklink", "/J", Path.Combine(_root, "a", "round"), _root])
                { CreateNoWindow = true, RedirectStandardOutput = true })!;
            await make.WaitForExitAsync(Stop);
        }
        else
        {
            Directory.CreateSymbolicLink(Path.Combine(_root, "a", "round"), _root);
        }

        var all = await Walk();

        Assert.Equal(3, all.Count);
        Assert.Equal(EntryKind.Link, all[Path.Combine(_root, "a", "round")].Kind);
        Directory.Delete(Path.Combine(_root, "a", "round"));
    }

    [Fact]
    public async Task Very_long_paths_work()
    {
        var name = string.Join(Path.DirectorySeparatorChar, Enumerable.Repeat(new string('n', 60), 8));
        var path = Write(Path.Combine(name, "file.txt"), "a\nb\n");
        Assert.True(path.Length > 400);
        Assert.Contains(path, await Walk());
        Assert.Equal(2, await Files.CountLinesAsync(path, cancel: Stop));
    }

    [Fact]
    public async Task A_name_that_is_no_text_stays_whole()
    {
        Assert.SkipUnless(OperatingSystem.IsWindows(), "Only Windows has these.");
        var path = Write("a\uD800b.txt", "\n");
        Assert.Contains(path, await Walk());
        Assert.Equal(1, await Files.CountLinesAsync(path, cancel: Stop));
    }

    [Fact]
    public async Task Trouble_says_what_and_where()
    {
        var missing = Path.Combine(_root, "missing.txt");
        var e = await Assert.ThrowsAsync<EngineException>(() => Files.CountLinesAsync(missing, cancel: Stop));
        Assert.Equal((Trouble.NotFound, missing), (e.Trouble, e.Path));

        var unread = await Files.WalkAsync([missing], _ => { }, cancel: Stop);
        Assert.Equal([new Unread(missing, Trouble.NotFound)], unread);

        if (OperatingSystem.IsWindows())
        {
            var open = Write("open.txt", "x");
            using var file = new FileStream(open, FileMode.Open, FileAccess.Read, FileShare.None);
            e = await Assert.ThrowsAsync<EngineException>(() => Files.CountLinesAsync(open, cancel: Stop));
            Assert.Equal(Trouble.InUse, e.Trouble);
        }
    }

    [Fact]
    public void A_panic_is_an_exception_and_the_engine_goes_on()
    {
        for (var i = 0; i < 3; i++)
        {
            var e = Assert.Throws<EngineException>(() => Engine.Run("crash"));
            Assert.Equal(Trouble.Crashed, e.Trouble);
            Assert.Contains("on purpose", e.Message);
        }
        Assert.Equal(Trouble.Damaged, Assert.Throws<EngineException>(() => Engine.Run("nothing_like_this")).Trouble);
        Assert.Equal(Trouble.Damaged, Assert.Throws<EngineException>(() => Engine.Run("count_lines")).Trouble);
        Assert.Throws<InvalidDataException>(() => Engine.Run("count_lines", new Ask().Path(Write("a.txt", ""))));
    }

    [Fact]
    public async Task Cancel_ends_it_soon()
    {
        for (var i = 0; i < 400; i++)
            Write($"{i}/{i}.txt", "");
        using var cancel = CancellationTokenSource.CreateLinkedTokenSource(Stop);
        var parts = 0;
        var walk = Files.WalkAsync([_root], _ =>
        {
            parts++;
            cancel.Cancel();
            Thread.Sleep(20);
        }, cancel: cancel.Token);
        await Assert.ThrowsAnyAsync<OperationCanceledException>(() => walk);
        Assert.InRange(parts, 1, 399);
        await Assert.ThrowsAnyAsync<OperationCanceledException>(() => Files.CountLinesAsync("x", cancel: cancel.Token));
    }

    [Fact]
    public async Task An_exception_while_taking_a_part_comes_out()
    {
        Write("a/b.txt", "");
        var e = await Assert.ThrowsAsync<FormatException>(() =>
            Files.WalkAsync([_root], _ => throw new FormatException("mine"), cancel: Stop));
        Assert.Equal("mine", e.Message);
    }

    [Fact]
    public async Task An_exception_in_the_progress_comes_out()
    {
        var big = Path.Combine(_root, "big");
        using (var file = File.Create(big))
            file.SetLength(3_000_000_000);
        var progress = new Waits(() => throw new FormatException("mine"));
        await Assert.ThrowsAsync<FormatException>(() => Files.CountLinesAsync(big, progress, Stop));
    }

    [Fact]
    public async Task What_a_call_uses_closes_after_it()
    {
        Write("a.txt", "");
        for (var i = 0; i < 200; i++)
        {
            var names = await Names.OpenAsync(_root, Stop);
            var find = Task.Run(() => names.Find("a"), Stop);
            names.Dispose();
            try
            {
                Assert.Single(await find);
            }
            catch (ObjectDisposedException)
            {
                // It was closed before the call began. That is fine too, a trouble with a file is not.
            }
        }
    }

    [Fact]
    public async Task Progress_ends_at_the_total()
    {
        var file = Write("lines.txt", string.Concat(Enumerable.Repeat("line\n", 200_000)));
        var progress = new Steps();
        Assert.Equal(200_000, await Files.CountLinesAsync(file, progress, Stop));
        Assert.Equal(new Progress(1_000_000, 1_000_000), progress.All[^1]);
        Assert.Equal(progress.All.OrderBy(p => p.Done), progress.All);
    }

    [Fact]
    public async Task Canceling_does_not_wait_for_the_progress()
    {
        using var file = new FileStream(Path.Combine(_root, "big"), FileMode.Create);
        file.SetLength(3_000_000_000); // Long enough to read. Its room is set aside, but nothing is written.
        file.Dispose();
        using var cancel = CancellationTokenSource.CreateLinkedTokenSource(Stop);
        // Waits inside of the progress until another thread has canceled, like a window would.
        var progress = new Waits(() => Assert.True(Task.Run(cancel.Cancel).Wait(5_000)));
        await Assert.ThrowsAnyAsync<OperationCanceledException>(() =>
            Files.CountLinesAsync(Path.Combine(_root, "big"), progress, cancel.Token));
    }

    private sealed class Waits(Action wait) : IProgress<Progress>
    {
        public void Report(Progress value) => wait();
    }

    private sealed class Steps : IProgress<Progress>
    {
        public readonly List<Progress> All = [];
        public void Report(Progress value) => All.Add(value);
    }

    [Fact]
    public async Task What_stays_in_Rust_can_be_searched_and_given_back()
    {
        var wanted = Write("Holiday/Beach.JPG", "");
        Write("Holiday/notes.txt", "");
        var names = await Names.OpenAsync(_root, Stop);
        Assert.Equal([wanted], names.Find("beach"));
        Assert.Empty(names.Find("mountain"));
        names.Dispose();
        names.Dispose();
        Assert.Throws<ObjectDisposedException>(() => names.Find("beach"));
    }

    [Fact]
    public async Task Many_calls_at_once_keep_no_memory()
    {
        var file = Write(new string('n', 100) + ".txt", "\n");
        using var names = await Names.OpenAsync(_root, Stop);
        void Round() => Parallel.For(0, 20_000, i =>
        {
            Assert.Equal(file, Assert.Single(names.Find("n")));
            if (i % 10 == 0)
                Assert.Throws<EngineException>(() => Engine.Run("crash"));
        });
        Round();
        var before = Memory();
        for (var i = 0; i < 4; i++)
            Round();
        // 80,000 answers of 230 bytes would be 18 MB.
        Assert.InRange(Memory() - before, long.MinValue, 12_000_000);
    }

    private static long Memory()
    {
        GC.Collect();
        GC.WaitForPendingFinalizers();
        using var me = Process.GetCurrentProcess();
        return me.PrivateMemorySize64 - GC.GetGCMemoryInfo().TotalCommittedBytes;
    }

    /// <summary>So that it can't get slow unnoticed. The limit leaves room for slow machines.</summary>
    [Fact]
    public async Task Walking_10000_files_stays_quick()
    {
        for (var i = 0; i < 100; i++)
        {
            var folder = Directory.CreateDirectory(Path.Combine(_root, $"{i % 10}", $"{i}")).FullName;
            for (var j = 0; j < 100; j++)
                File.Create(Path.Combine(folder, $"{j}.txt")).Dispose();
        }
        var clock = Stopwatch.StartNew();
        var all = await Walk();
        Assert.Equal(10_110, all.Count);
        Assert.InRange(clock.ElapsedMilliseconds, 0, 3_000);
    }
}
