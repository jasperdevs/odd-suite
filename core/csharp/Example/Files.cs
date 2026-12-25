using Odd.Core;

namespace Example;

public enum EntryKind { File, Folder, Link, Other }

public readonly record struct Entry(string Name, EntryKind Kind, long Size, DateTimeOffset Changed);

public sealed record Folder(string Path, Entry[] Entries);

public readonly record struct Unread(string Path, Trouble Trouble);

/// <summary>What an app writes: one small method for each function of the engine, and nothing unsafe.</summary>
public static class Files
{
    /// <summary>Lists everything in these folders. The folders come as they are found, on a thread of the engine.</summary>
    /// <returns>The folders that could not be read.</returns>
    public static Task<Unread[]> WalkAsync(IReadOnlyCollection<string> roots, Action<Folder> found, bool details = true,
        IProgress<Progress>? progress = null, CancellationToken cancel = default) =>
        Engine.RunAsync("walk", new Ask().List(roots, (ask, root) => ask.Path(root)).Yes(details),
            (ref Answer answer) => answer.List((ref Answer a) => new Unread(a.Path(), (Trouble)a.Number())),
            (ref Answer part) =>
            {
                while (part.More)
                    found(new Folder(part.Path(), part.List(ReadEntry)));
            },
            progress, cancel);

    private static Entry ReadEntry(ref Answer a) =>
        new(a.Path(), (EntryKind)a.Number(), a.Number(), DateTimeOffset.FromUnixTimeMilliseconds(a.Number()));

    /// <summary>A long piece of work with progress in bytes.</summary>
    public static Task<long> CountLinesAsync(string file, IProgress<Progress>? progress = null, CancellationToken cancel = default) =>
        Engine.RunAsync("count_lines", new Ask().Path(file), (ref Answer answer) => answer.Number(), null, progress, cancel);
}

/// <summary>Something that stays in Rust between calls.</summary>
public sealed class Names : IDisposable
{
    private readonly Kept _kept;

    private Names(long number) => _kept = new Kept(number, "names_close");

    public static Task<Names> OpenAsync(string folder, CancellationToken cancel = default) =>
        Engine.RunAsync("names_open", new Ask().Path(folder), (ref Answer answer) => new Names(answer.Number()), cancel: cancel);

    /// <summary>Quick enough to be called while somebody types.</summary>
    public string[] Find(string text) =>
        Engine.Run("names_find", new Ask().Kept(_kept).Text(text), (ref Answer answer) => answer.List((ref Answer a) => a.Path()));

    public void Dispose() => _kept.Dispose();
}
