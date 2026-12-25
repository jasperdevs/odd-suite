# The shared Rust start

The base of every Odd app is Rust: the engine does the heavy work, and C# keeps the windows, the settings, and the tray. This folder is the start for it. The border between the two is done, so your engine is ordinary safe Rust.

| | |
|---|---|
| `border/` | The Rust side of the border. The same in every app |
| `csharp/Odd.Core/` | The C# side. The same in every app |
| `csharp/Native.targets` | Builds the library with your app and puts it beside it. The same in every app |
| `engine/` | **Yours.** Here is an example with every kind of function |
| `walk/` | Lists folders with several threads. Take it if you need it |
| `csharp/Example`, `csharp/Odd.Core.Tests` | How an app calls the example, and the tests of the border. They stay here |

## Take it over

1. Copy `core/` without the last row into your repository, and `.github/workflows/core.yml`.
2. Empty `engine/src/lib.rs` down to `engine! { }` and write your first function. Delete `walk/` if you don't use it, also in the two `Cargo.toml`.
3. Reference `core/csharp/Odd.Core/Odd.Core.csproj` where you call the engine. In every project that starts, the Windows app, the desktop app, and the tests, add `<Import Project="..\..\core\csharp\Native.targets" />`.
4. In `core.yml` point `CSHARP_TESTS` to your tests of the engine, and take out the step with the example and the job `cross`.
5. In the release build for Windows add `rustup target add aarch64-pc-windows-msvc i686-pc-windows-msvc`. Mac and Linux are built on a machine of their own and need nothing.

`dotnet build` and `dotnet publish -r win-arm64` now build the engine too, always as a release. Something wrong or missing in the border? Change it here, not in your copy. When this folder changes, copy `border/`, `walk/`, and the two in `csharp/` again. `engine/`, `Cargo.toml`, and `Cargo.lock` stay yours.

After you add a library to `engine/Cargo.toml`, run `cargo build` once and commit `Cargo.lock` with it.

## A function

```rust
engine! { count_lines }

fn count_lines(ask: &mut Ask, call: &Call) -> Result<Answer> {
    let path = ask.path()?;                      // read the question, in the order C# wrote it
    let file = File::open(&path).at(&path)?;     // an error says what kind it is, and which file
    for piece in pieces(file) {
        call.check()?;                           // stop when it was canceled
        call.done(piece.len() as u64);           // how far it is
    }
    Ok(Answer::new().number(lines))
}
```

```csharp
public static Task<long> CountLinesAsync(string file, IProgress<Progress>? progress, CancellationToken cancel) =>
    Engine.RunAsync("count_lines", new Ask().Path(file), (ref Answer answer) => answer.Number(), null, progress, cancel);
```

| You need | Rust | C# |
|---|---|---|
| Text, a file name, numbers | `text` `path` `number` `decimal` `yes` `bytes` | the same names |
| A list | `Answer::list`, `ask.list` | `ask.List`, `answer.List` |
| Results while it still works | `Parts::new(call)`, `add`, `end` | the `take` of `RunAsync` |
| Progress | `call.total`, `call.done` | an `IProgress<Progress>` |
| Cancel | `call.check()?` in every loop, or `parts.check()?` when you have `Parts` | a `CancellationToken` |
| Something that stays, like an index | `Shelf` | `Kept` |
| An error | `Trouble`, with a `Kind` | `EngineException`. Say it in your own words, by `Trouble` |

A file name is always `path`, never `text`: Windows allows names that are no proper text, and only `path` keeps them whole. A folder there can also end in a dot or a space. `walk` lists it rightly, but `File.Open` in C# drops the dot and opens something else. Put `\\?\` in front of such a path before you open or delete it.

## Rules

- **No `unsafe` in the engine.** `#![forbid(unsafe_code)]` stays at its top. All of it is in `border/src/lib.rs` and `Engine.cs`.
- **A panic is caught**, becomes an `EngineException`, and the app goes on. Two things can't be caught: endless recursion, and running out of memory. Work on files from strangers that could do this, or that calls a C library, belongs in a small program of its own.
- **`Engine.Run` waits.** Use it only for what is done in a few milliseconds. Everything else is `RunAsync`.
- **Few trips.** One call with a list of 10,000 is fast, 10,000 calls are not. `Parts` collects for you.
- **Pictures and other big things** stay in Rust or go by file. A block is copied, and can hold 2 GB at most.
- **Same result as before.** When you move something out of C#, test the old and the new code on the same files, and measure both. If Rust is not faster or smaller there, keep the C# and write that down.
- **Shared pieces** come in here when two apps need them. Hashing is not here: each app hashes something else, and `SHA256` in .NET already uses the processor's own instructions.

## Check it

```
cargo test && cargo clippy --all-targets -- -D warnings && cargo fmt --check
dotnet test csharp/Odd.Core.Tests
dotnet run -c Release --project csharp/Example -- "C:\Program Files"
```

GitHub does it for Windows, Mac, and Linux, each on x64 and Arm64, with `cargo audit`, the licenses, and Miri, which finds wrong use of memory. The finished libraries are in the run as `engine-<system>`.

## What it brings

Measured with the example above on December 24, 2026: 245,908 files and folders in `C:\Program Files`, with sizes and times, already read once before. The middle of 5 runs in turns. Intel Core Ultra 7 265K, SSD, Windows 11, .NET 9.0, Rust 1.95.

| | |
|---|---|
| `walk`, 8 threads, everything handed to C# | 0.5 s |
| `FileSystemEnumerable` of .NET, 1 thread | 3.9 s |

The library with the whole example is 344 KB.
