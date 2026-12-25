//! An example of an engine, and the place for your own. A function reads its question in the order in which C# wrote
//! it, and gives an answer. Add its name to `engine!`, and C# can call it.
#![forbid(unsafe_code)]

use odd_border::{Answer, Ask, At, Call, Kind, Parts, Result, Shelf, Trouble, engine};
use odd_walk::{Folder, Options};
use std::path::PathBuf;
use std::sync::Mutex;

engine! { walk, names_open, names_find, names_close, count_lines, crash }

/// Every file and folder in these folders. Gives them as parts, and the folders it could not read as its answer.
fn walk(ask: &mut Ask, call: &Call) -> Result<Answer> {
    let roots = ask.list(|ask| ask.path())?;
    let options = Options { details: ask.yes()?, ..Options::default() };
    let parts = Parts::new(call);
    let unread = Mutex::new(Vec::new());
    odd_walk::walk(roots, &options, |folder| {
        call.done(folder.entries.len() as u64);
        if let Some(error) = &folder.trouble {
            unread.lock().expect("no panic inside").push((folder.path.clone(), Kind::from(error)));
        }
        parts.add(|to| {
            to.path(&folder.path).list(folder.entries.iter(), |to, entry| {
                to.path(&entry.name).number(entry.kind as i64).number(entry.size as i64).number(entry.changed)
            })
        })
    })?;
    parts.end()?;
    let unread = unread.into_inner().expect("no panic inside");
    Ok(Answer::new().list(unread.iter(), |to, (path, kind)| to.path(path).number(*kind as i64)))
}

/// Something that stays in Rust: the names of all files in a folder, ready to be searched.
struct Names(Vec<(String, PathBuf)>);
static NAMES: Shelf<Names> = Shelf::new();

fn names_open(ask: &mut Ask, call: &Call) -> Result<Answer> {
    let names = Mutex::new(Vec::new());
    odd_walk::walk(vec![ask.path()?], &Options { details: false, ..Options::default() }, |folder: Folder| {
        call.check()?;
        let inside =
            folder.entries.iter().map(|e| (e.name.to_string_lossy().to_lowercase(), folder.path.join(&e.name)));
        names.lock().expect("no panic inside").extend(inside);
        Ok::<_, Trouble>(())
    })?;
    Ok(Answer::new().number(NAMES.put(Names(names.into_inner().expect("no panic inside")))))
}

fn names_find(ask: &mut Ask, call: &Call) -> Result<Answer> {
    let names = NAMES.get(ask.number()?)?;
    let wanted = ask.text()?.to_lowercase();
    call.check()?;
    let found: Vec<_> = names.0.iter().filter(|(name, _)| name.contains(&wanted)).collect();
    Ok(Answer::new().list(found.iter(), |to, (_, path)| to.path(path)))
}

fn names_close(ask: &mut Ask, _: &Call) -> Result<Answer> {
    NAMES.remove(ask.number()?);
    Ok(Answer::new())
}

/// A long piece of work with progress in bytes.
fn count_lines(ask: &mut Ask, call: &Call) -> Result<Answer> {
    use std::io::Read;
    let path = ask.path()?;
    let mut file = std::fs::File::open(&path).at(&path)?;
    call.total(file.metadata().at(&path)?.len());
    let (mut lines, mut piece) = (0, vec![0; 256 * 1024]);
    loop {
        call.check()?;
        let length = file.read(&mut piece).at(&path)?;
        if length == 0 {
            return Ok(Answer::new().number(lines));
        }
        lines += piece[..length].iter().filter(|&&byte| byte == b'\n').count() as i64;
        call.done(length as u64);
    }
}

/// Shows that a bug here doesn't end the app. In your engine you don't need it.
fn crash(_: &mut Ask, _: &Call) -> Result<Answer> {
    panic!("on purpose")
}

#[cfg(test)]
mod tests {
    use super::*;
    use odd_border::Signal;

    /// Functions can be tested without C#: ask, call, read the answer.
    #[test]
    fn counts_lines_and_says_how_far_it_is() {
        let file = std::env::temp_dir().join(format!("odd-lines-{}", std::process::id()));
        std::fs::write(&file, "a\nb\n").unwrap();
        let signal = Signal::default();
        let question = Answer::new().path(&file).into_bytes();
        let answer = count_lines(&mut Ask::new(&question), &Call::new(&signal, |_| true)).unwrap();
        std::fs::remove_file(&file).unwrap();
        assert_eq!(Ask::new(&answer.into_bytes()).number().unwrap(), 2);
        let trouble = count_lines(&mut Ask::new(&question), &Call::new(&signal, |_| true)).err().unwrap();
        assert_eq!((trouble.kind, trouble.path), (Kind::NotFound, Some(file)));
    }
}
