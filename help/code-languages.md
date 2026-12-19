# Code languages and the ctags pack

**What it is.** The code record says what a tree's code defines and calls. Its built-in extractors read
Python, shell and JavaScript; every other language stays at file level unless the repository opts into
the ctags pack, which takes that language's definitions and line ranges from Universal Ctags. The
policy key [`memory.code-languages`](reference/policy.md#memorycode-languages) chooses, from three
values.

## The three values

- `builtin`, the default, reads Python, shell and JavaScript definitions and calls with the built-in
  extractors, and every other file at file level.
- `builtin+ctags` keeps the built-in extractors for those three languages and adds the definitions and
  ranges of every other language from the ctags on `PATH`.
- `ctags` takes every language's definitions and ranges from ctags; the built-in extractors still give
  the calls of Python, shell and JavaScript, each anchored to the ctags definition whose range holds it.

ctags gives definitions only, so a language it reads has no calls, imports or test edges; a reader
falls back to `git grep` for those. Set the value in `.governance/policy.toml`:

```toml
[memory]
code-languages = "builtin+ctags"
```

## What a ctags value needs

Universal Ctags on `PATH` on every node that derives the record. Install it yourself: gov does not
ship, vendor or pin it. Under `builtin+ctags` or `ctags` the record stops, naming the key, when:

- no ctags is on `PATH`, or it does not run;
- its `--version` exits non-zero, or its first line does not start `Universal Ctags`: Exuberant
  Ctags has no JSON output, so it is refused before it reads a file.

A stop never falls back to `builtin`, since a silent fallback would read as a record that covers the
language. The record names the version it read in its `extractors` cell, as
`builtin,ctags Universal Ctags 6.1.0`, and a node answering another version re-derives every file.

ctags runs with `--options=NONE` in a scratch directory, with `CTAGS` and `ETAGS` removed from its
environment, so neither your `.ctags.d` option files nor those variables add a flag or a kind.
A name ctags tags twice in one file, an overload, is a definition of its own: the first keeps its
name and the next read `#2`, `#3`, in line order.

## The `none:<ext>` entry

The record's `languages` cell names each language its extractors read, and adds `none:<ext>` for each
extension in the tree that carries definitions and that no extractor reads. Under `builtin`, a
repository holding Go files reads:

```text
python,shell,javascript,none:go
```

`none:go` means the record holds Go files at file level only: no definitions, ranges or calls, and a
reader looks them up with `git grep`. Under a ctags value the entry is gone, since ctags reads every
such extension.
