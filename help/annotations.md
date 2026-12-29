# Notes and feature anchors in code comments

**What it is.** A code comment can carry a machine-readable head line, so a tag finds it and a check
can grade it. The memory-tree kit's `tools/memory-tree/annotations.py` holds the one parser and the
checks, and the `annotations` leg runs them. Three head lines exist, each written as the first text of
a comment line, after the comment marker:

```text
gov:note <tag>[,<tag>...] — <definition> → <target> [refs=<ref>[,<ref>...]]
gov:feature feature.<name>
gov:end <tag>
```

- **`gov:note`** opens a note. Its tags fit the tag grammar (lower-case dotted segments, at most 64
  bytes). The definition is at most 80 characters and says what the block is. The target, after
  `→`, is a tag, a repository path or a backticked command. `refs=` lists ids or repository paths,
  comma-joined, each with no space, comma or bracket.
- **`gov:feature`** anchors a feature in code. It carries the full tag `feature.<name>`, never a bare
  segment, and is joined with the reuse entry whose tag is `feature.<name>`.
- **`gov:end`** closes the note of the tag it names, where no definition gives the note its extent;
  see [Spans and `gov:end`](#spans-and-govend).

A head line counts only inside a comment or a Python docstring of a tracked file outside the memory
tree. A file with no extension is read by its shebang (`sh`, `bash`, `python` or `node`). The same
text inside a string literal is not a note.

## Write one

```python
# gov:note practice.land — the lander's retry → tools/push-main.sh refs=memory/DECISIONS.md
# A push that loses the race re-fetches and re-runs the bar once; it never forces.
```

Write the block so it still reads well with its pointer deleted, as
`memory/guides/ANNOTATION-STYLE.md` says. A note whose block holds a `MUST` or `NEVER` line carries
`refs=` to the record that owns the rule, and a note's block holds no calendar date: the date moves
to that record.

## Spans and `gov:end`

A note covers a stretch of code, its span, and most notes need no closing line because a definition
gives the span:

- A note whose next line, past blank lines and decorator lines, is a function or class definition
  spans that definition, its first line to its last. A `gov:feature` anchor spans the definition it
  heads the same way, and nothing else.
- A note with no definition under it runs to the first later `gov:end <its first tag>` line of its
  file that sits inside the definition enclosing the note, where one does.
- Otherwise a note inside a definition spans the rest of that definition.
- A note outside every definition with no `gov:end` has no span, and the `span` check refuses it.

```text
# gov:note feature.roles — the shell glue → tools/roles/README.md
roles_dir="$1"
# gov:end feature.roles
```

Definitions are read from the code record of HEAD, so a note in a file changed since the last commit
spans the committed definitions. `annotations.py spans` prints each note and anchor with its span and
the key of the definition that gives it, one JSON object per line; with no playbook-render kit, or a
degraded code record, it exits 2 with one `refused` line. The span is what the edge check
reads: a note with a span is a `part-of` edge to its tags carrying the span's first and last line, and
an anchor an `implements` edge from the definition it heads (see [tags](tags.md)).

The `span` check pairs, file by file, each note no definition spans with the `gov:end` lines, and
refuses five shapes, each printed `annotations: span: <path> · <verdict> · <the line and why>`:

| Verdict | What it means |
|---|---|
| `unterminated` | a note no definition spans and no later `gov:end` of its first tag closes |
| `orphan` | a `gov:end` with no open note above it, including one naming a note a definition already spans |
| `mismatched` | a `gov:end` naming another tag than the note open above it |
| `crossed` | two pairs closing in the opposite order to their opens |
| `nested` | a note and its `gov:end` inside another open pair |

The check reads a file only up to its first fault, a note's first tag only, and never a span's body.
A line the grammar refuses, such as a `gov:end` with no tag, is the `grammar` check's to report and
never reaches the `span` check.

`annotations.py span-share --feature <name> --pattern <regex>` measures how much of a feature's code
outside its dossier a definition already spans: the runs of lines matching the pattern, two matches at
most three lines apart joining one run, in the tracked files outside the memory tree that a note can be
written in and that the feature's dossier does not claim. It prints the run count, how many a
definition encloses and the share, and `hybrid loses` with exit 1 at 80% or more, when `gov:end` would
be needed almost nowhere.

## The three keys

Set them in `.governance/policy.toml`; `python tools/policy/policy.py get <key>` reads the value in
force; each key's summary and usage are documented in [Policy keys](reference/policy.md).

| Key | Values | Default | What it does |
|---|---|---|---|
| `annotations.grammar` | `voluntary`, `required`, `pushed-at-read` | `voluntary` | Under `voluntary` only a comment block that carries a `gov:note` head line is graded. Under `required` every comment block a change touches since the compare base must open with one. `pushed-at-read` grades as `voluntary`, and also turns on the [read hook](#the-read-hook). |
| `annotations.lookup` | `query-and-map`, `query`, `map-index` | `query-and-map` | Where [a lookup](#look-notes-up) answers from: `query-and-map` the fresh marker query over the working tree and the codebase map's annotation index together, `query` the marker query alone, `map-index` the index alone. With no map installed, every value answers from the marker query. |
| `annotations.resolve-scope` | `every-comment-ref`, `notes` | `every-comment-ref` | Under `notes` every `refs=` id must be defined by a record and every `refs=` path tracked, read in the files carrying a note. Under `every-comment-ref` so must every id any comment line cites whose slug some record anchors, and every memory path such a line cites, read in every comment line of every profiled tracked file outside the memory root, whether or not it carries a note. |

## What the checks refuse

`python tools/memory-tree/annotations.py check [--only <arm>[,<arm>]...] [--base <rev>]` runs every
arm, or the comma-separated set `--only` names, in one process, prints one line per finding,
`annotations: <arm>: <path>:<line> · <rule>`, then a summary per arm, and exits with the highest arm
exit: 1 on any finding, 2 where an arm refuses. A name that is no arm, an empty name or a second
`--only` prints the usage line and exits 2. An arm with nothing to grade prints `unarmed` and exits 0, `markers` excepted. An arm whose
policy key does not read exits 2 naming it; with no policy kit it reads the key's default and says so
on stderr. The `check` verb is documented beside the marker namespace in [tags](tags.md).

The merge bar runs every arm but `budget` as the `annotations` leg, `check --only
markers,grammar,resolve,feature,span`. Run `budget` by hand with `check --only budget`. It stays out
of the leg because the bar grades a landing against its merge-base, so the comment blocks the
dLinkedLibrary build's own commits touched stay touched until that base moves past them. A follow-up
then turns the arm on in the leg. Until it does, the bar grades no touched block's length and no note
head's bytes, and the arm's plants still run red and green under the `annotations selftest` leg.

- **`grammar`** — a head line the parser refuses (a bad tag, no `→`, a definition over 80
  characters, a bare `gov:feature` segment, a malformed `refs=`), a `MUST` or `NEVER` block with no
  `refs=`, a dated note block, and under `required` an unheaded comment block the change touched.
- **`resolve`** — a `refs=` id no record defines or a `refs=` path git does not track; under
  `every-comment-ref` also such ids and memory paths in every comment line of every profiled tracked file outside the memory root,
  its summary `<n> comment line(s) over <f> file(s) · <k> findings`. Under `notes` it prints `unarmed` only where no note exists.
- **`feature`** — an anchor no reuse entry of its tag names, an accepted entry whose anchor no line
  carries, a second anchor for one tag, and an anchor in a file no lexer reads. The entry-to-anchor
  direction binds an accepted entry only: a proposed entry whose anchor no line carries yet is listed,
  `proposed <name> · anchor gov:feature feature.<feature> not yet in the tree`, and counted on the summary
  line as `<p> proposed awaiting an anchor`, never red, so you see it before you accept it.
- **`markers`** — every `gov:<word>` of the tracked text outside the memory tree, one trailing hyphen
  stripped so a stem written as a prefix reads as its stem, graded both ways against the registry
  `tools/memory-tree/marker-words.toml`: a word no row declares is red at its path and line, and so is a
  row whose word no file carries. A row whose `reader` is `none` prints `unread` and is not red. The
  registry refuses a row missing a field, a duplicate word, a word outside the tag grammar's segment, a
  kind outside the five, and a reader that is neither `none` nor a tracked path. A reader under the
  tool root is spelled `{prefix}/<path under the tool root>` and resolved against the kit's own tool
  root; one outside it is spelled as its repository path, and an untracked one is refused. A
  `{prefix}/` reader whose rest is empty, absolute, or holds a backslash or an empty, `.` or `..`
  segment is refused. A row is owned here where its `owner` is an id a tracked spec of this repository
  defines. A well-formed `{prefix}/` reader the tree does not track is refused on an owned row, naming
  its word, reader and owner, and on a row owned outside this repository reads `not installed`,
  announced once and never red. A registered word no file carries is red only on an owned row; the
  rest print one count line of the rows owned outside this repository. No word found, or no row read,
  prints `unarmed` and exits 1, and a playbook-render kit that does not resolve exits 2 with one
  `refused` line. It does not check that a row's `reader` still reads its word or that its `reads` line
  is true; a word quoted under the memory tree, which marks nothing; a file git tracks that the
  checkout lacks; the install-prefix spelling of a reader, which `tools/check-install-prefix.sh` bans;
  that a `not installed` reader was not deleted or renamed, or that it sits in a kit homed under
  another directory; or a mistyped `owner`, which reads as owned outside, so its stale word is counted
  there and its missing reader reads `not installed`.
- **`span`** — a note and its `gov:end` lines that do not pair: `unterminated`, `orphan`,
  `mismatched`, `crossed` and `nested`, as [Spans and `gov:end`](#spans-and-govend) states.
- **`budget`** — a comment block the change touched that is over the line cap, and a note head line
  over the byte cap, as [The comment budget](#the-comment-budget) states.

None of the checks grades a convention entry's anchors, or that a feature node has a dossier. A ref
fitting the tag grammar with no slash is a tag, the edge check's to resolve, so a dangling root-level
path spelled like a tag reads as a tag. A triple-quoted string opening a line after a dict key's colon
reads as a docstring, so a head line inside it is graded as a comment's.

One more verb serves another kit: `index` prints every head line's row as JSON, the bytes the
codebase map keeps as `memory/map/generated/annotations.json`.

## Look notes up

`lookup` finds the notes and anchors that carry a tag, or that sit in a file or under a directory, and
`--tag` and `--path` repeat, a row matching any of them: <!-- usage: script:tools/memory-tree/annotations.py#lookup 4ad97cf7 -->
<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and carries a placeholder the shell reads as a redirect -->

```bash
python tools/memory-tree/annotations.py lookup --tag <tag>
python tools/memory-tree/annotations.py lookup --path <path> --json
```

Each row prints `<path> · line <line> · <tags> · <definition> → <target>[ · refs <refs>] · <source>`,
the source being where it was found: `query`, the marker query run fresh over the working tree;
`map`, the codebase map's index, rendered at the map's last write; or `both`. A row the map marks
`map` alone is gone from the tree since that write, and a row marked `query` alone was added since.
`--json` prints the rows as one JSON list, each object the index row's fields and `source`.
`annotations.lookup` says which sources answer. Where `memory/map/generated/annotations.json` (under
your `MAP_ROOT`) is absent, the map is not installed: the lookup says
`annotations lookup · map: not installed — the marker query answers` on stderr and answers from the
marker query. A policy value it cannot read exits 2 naming the key.

## The read hook

Under `annotations.grammar = "pushed-at-read"` the hooks kit's `annotations-read.js` pushes the notes
of the code an agent reads into its context, so a note reaches the reader without a lookup. It fires
after each Read, Grep, Bash and PowerShell call: <!-- usage: hook:annotations-read 349c4b29 -->

- **What counts as a read.** A Read's file, a Grep's path, and the path arguments of a shell `grep`,
  `rg`, `sed -n`, `cat`, `head`, `tail`, `git grep`, `git show <rev>:<path>`, `Get-Content` or
  `Select-String`, never the command's output. A `cd` before the read, or `git -C <dir>`, is followed.
  Only a path that exists inside the repository counts.
- **What it pushes.** Each read file's rows from `annotations.sh lookup --path <path> --json`, at most
  2,048 bytes, a directory's files nearest first. A path pushed once in a session is not pushed again in
  it; the session's list sits under the git common dir, `annotations/pushed-<session>.txt`.
- **When it says nothing.** Under any other value, where the policy kit or the memory-tree kit is
  absent, where no bash resolves, or where the lookup runs past its 4-second bound. It never blocks the
  call it follows.
- **What it keeps.** The landed value of `annotations.grammar` is kept for each worktree and environment
  under the git common dir, in `gov/annotations-grammar-<id>.json`, so a call under another value ends
  without starting a process. An environment is the set of `GOV_*`, `GIT_*` and home-directory variables a
  call runs with, so two sessions that differ in one of them keep their own answers.
  The hook reads the policy again on the next call after any input of that answer moves: git's config
  files, the worktree's `HEAD`, the refs that can name the landed revision, the `GOV_*` and `GIT_*`
  variables, or a file of the policy kit. Those refs are each remote's `HEAD`, the branch it names, and
  the branch `GOV_DEFAULT_BRANCH` or else `main` names under each remote, or locally in a clone with no
  remote, and the branch a `.governance/landing-branch` declares; the replaced objects under `refs/replace`
  count too. A move of any other branch forces no read.
  Before a read starts, the hook leaves a started item in the same file, so a read that is cut off or
  refused is asked again after five minutes, or sooner where one of those refs moves, the declared branch
  aside, and not on every call. Until then each call of that worktree and environment prints nothing, which under `pushed-at-read`
  leaves out the notes of the files it read; a later read of the same file pushes them. Where no ref can
  name the landed revision, or the landed branch is a symbolic ref, nothing is kept and each call reads
  the policy. An example is a clone whose only branch is `trunk` and whose remote has no `HEAD`: run
  `git remote set-head <remote> -a`, or set `GOV_DEFAULT_BRANCH` to the branch. Deleting the file is safe
  and forces a read.

It is wired by merging its fragment, `tools/hooks/annotations-read.fragment.json`, into
`.claude/settings.json` with `settings-merge.py --fragment`.

## The follow-through test

`follow_through.py` measures whether agents follow a code comment's pointer to the record it names,
the figure that decides whether `annotations.grammar` should move to `pushed-at-read`. It reads this
clone's session transcripts: <!-- usage: script:tools/runlog/follow_through.py 2964b871 -->
<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter, and carries a placeholder the shell reads as a redirect -->

```bash
python tools/runlog/follow_through.py
python tools/runlog/follow_through.py --baseline <since>..<until> --after <since>..<until>
```

Each window prints one line,
`follow-through · <window> · <n> reads · cross-build <k> (<p>%) · control <c>% · same-build <s> · within 3 calls <e>% · <m> sessions`:

- **reads** — reads of a code file whose read lines hold a comment citing an id or a `memory/` path,
  the file as the last commit before the read held it.
- **cross-build** — those followed, within the next 10 tool calls, by a read of the cited path or of a
  `memory/` file whose name holds the cited id, where the cited record's build is none the session had
  already opened. A follow inside a build the session was already working on prints as `same-build`
  and is not counted, since it says nothing about the pointer.
- **control** — the same count for the pointers of the next noted file the session did not read: how
  often a session reaches such a record anyway.

With both windows it prints one verdict. `insufficient` where either window holds under 200 reads or
10 sessions. `keep voluntary` where the after window's cross-build rate is at least the baseline's
plus 2 points and at least its own control's plus 2 points: the pointers are followed without a push.
`choose pushed-at-read` otherwise. The verdict recommends; your policy file sets the value. With no
window the 30 days before now are measured.

## The comment budget

Two caps hold comment load, both constants of `annotations.py`:

- **12 lines** for a comment block, a run of consecutive comment lines, that the change touches since
  the compare base. A longer one is red, naming its first line and its line count. A block no hunk
  touches is never red for its length. A change touches a block where a hunk adds or rewrites one of
  its own comment lines, or deletes lines inside it. A line holding a `gov:kit` marker or a
  `KIT_<NAME>_VERSION` assignment is never counted, so a version mint and a code edit beside a block
  touch nothing.
- **160 bytes** for a `gov:note` head line, counted in UTF-8 after the comment marker. A longer one is
  red, naming its byte count.

`budget` takes its base from `--base <rev>`, else the merge bar's compare base, and with neither it
refuses with exit 2.

What was already there when the checks arrived is held as two ledger populations, each registered by a
`[[ledger]]` table of the memory-tree kit's `kit.toml` and each shrink-only:

| Population | Its home | A row is | Drains by |
|---|---|---|---|
| `annotation-resolve-legacy` | `memory/project/annotation-resolve-legacy.txt` | a path and a ref the `resolve` check finds dangling under `every-comment-ref`, its count the comment lines in that path citing it | key: the ref resolves or is no longer cited, and you delete the row |
| `untouched-long-blocks` | `memory/project/untouched-long-blocks.txt` | a path and a block's anchor, the first eight hex digits of a hash of its first comment line holding text and no kit stamp (its first line where none does) with `#2`, `#3` for a repeat, its count the block's lines | hunk: a change touches the block and brings it to 12 lines or under, and you delete the row |

A finding whose row holds its count prints `legacy` and is not red. Every other difference is red,
`annotations: <check>: <population> · <finding> · <key> · measured <n>, declared <m>`:
`undeclared site` for a new dangling citation or a new long block, `count rose`, `count fell` (lower
the row to the new count), and `unmeasured row` (delete the row). An anchor holds no line number, so a
block that moves keeps its row. A touched block over 12 lines is red even where a row holds it.

Seed both homes once, at the commit that installs the kit: <!-- usage: script:tools/memory-tree/legacy_ledger.py#seed 5953611c -->
<!-- run: no — seeds a ledger from the install commit's own measure, and carries a placeholder the shell reads as a redirect -->

```bash
python <prefix>/memory-tree/legacy_ledger.py seed --population annotation-resolve-legacy
python <prefix>/memory-tree/legacy_ledger.py seed --population untouched-long-blocks
```

Each runs `annotations.py check --only resolve --measure` or `--only budget --measure`, which prints
the population as TAB rows, and writes them stamped with HEAD's sha. Until a home is seeded it declares
no row, so every finding is red and one line names that seed command.

After a rename the rows still name the old path, and `ratchet (rename)` reports each one left
uncarried. In gov, `python tools/lib/legacy_ledger.py carry <population>` re-keys <!-- usage: script:tools/lib/legacy_ledger.py#carry 8b277905 -->
them. In an adopter, run the same verb on the kit's copy, `<prefix>/memory-tree/legacy_ledger.py`.

The drift report does not count a note's `refs=` as evidence that a unit shipped: a file whose only
lines citing an id are `gov:note` heads is dropped from that signal.
