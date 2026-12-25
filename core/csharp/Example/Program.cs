using System.Diagnostics;
using System.IO.Enumeration;
using Example;

// dotnet run -c Release --project core/csharp/Example -- <folder>
// Lists the folder with Rust and with .NET, 5 times each in turns, and gives the middle times.
var root = Path.GetFullPath(args.Length > 0 ? args[0] : ".");
long rustCount = 0, netCount = 0;
var rust = new List<double>();
var net = new List<double>();
for (var i = 0; i < 6; i++)
{
    rustCount = netCount = 0;
    var clock = Stopwatch.StartNew();
    await Files.WalkAsync([root], folder => rustCount += folder.Entries.Length);
    var rustTime = clock.Elapsed.TotalMilliseconds;
    clock.Restart();
    var options = new EnumerationOptions { RecurseSubdirectories = true, IgnoreInaccessible = true, AttributesToSkip = 0 };
    var all = new FileSystemEnumerable<Entry>(root,
        (ref FileSystemEntry e) => new Entry(e.FileName.ToString(), e.IsDirectory ? EntryKind.Folder : EntryKind.File, e.Length, e.LastWriteTimeUtc), options)
    {
        ShouldRecursePredicate = (ref FileSystemEntry e) => !e.Attributes.HasFlag(FileAttributes.ReparsePoint),
    };
    foreach (var _ in all)
        netCount++;
    if (i == 0)
        continue; // The first round fills the memory of the system for both.
    rust.Add(rustTime);
    net.Add(clock.Elapsed.TotalMilliseconds);
}
rust.Sort();
net.Sort();
Console.WriteLine($"Rust  {rustCount,9} things  {rust[2],7:0} ms");
Console.WriteLine($".NET  {netCount,9} things  {net[2],7:0} ms");
