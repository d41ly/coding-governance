# Deviation records at the close, and the spec fold

**What it is.** Under the policy key `build.divergence: proceed-recorded`, a builder that finds the
spec and the code disagreeing keeps building and commits a deviation record for each mismatch, at
`<build>/build/<date>-build-<unit>-deviation-<n>.md` (see [Role agents and `/build`](roles.md) and
[the policy file](policy.md)). Two things close the loop on those records without stopping a
builder:

- the unattended `--close` files one ask per loosening or breaking record, for the owner to review
  after the landing;
- after each pass, the unit harness orders the main loop to fold that pass's records into the unit's
  spec, in the next records commit, or before the build's close where no dispatch follows. The fold
  verb runs first, and the spec writer is spawned only when the verb routes a record to it or
  refuses the call.

## The asks the close files

On a landing node, once every Definition-of-Done item is met, the close runs `write_deviation_asks`.
It reads every tracked deviation record of the build. For each record whose `Risk` reads `loosening`
or `breaking`, it files one HIGH ask in the build's `BACKLOG.md`, staged with the close's records:

```text
- <id> · filed <date> · loosening deviation: record <stem> of unit <unit>; revert with `git revert --no-edit <sha>`, then the fold commit whose section 9 line names this record · accept the owner approves the record by a decision row naming <unit>, or the pass is reverted
```

`<sha>` is the commit that added the record, which is the pass commit. Its lines open `deviations:`,
one per record it reads, then a count line:

```text
deviations: filed ask TOOL-dX-7 for record 2026-12-14-build-TOOL-dX-3-deviation-1, HIGH, staged in memory/builds/dX/BACKLOG.md
deviations: 12 record(s) of dX, 1 loosening or breaking, 1 filed or reused
```

A second close finds the OPEN ask and reuses it, so it files no duplicate. The lookup reads the ask
generator's live listing once for the whole close, beside the held suites' and the inherited legs'
lookups, and reads it again only after the close writes a `BACKLOG.md`. A listing that does not read
prints one line, and each candidate is then read back alone, as before, so nothing is filed twice:

```text
deviations: the declared ask generator's listing did not read, so each candidate is read back alone, as before: <why>
```

The close never refuses
for a deviation: a record in no commit, a `Risk` outside the set, a memory-tree kit that does not
resolve and a blank `ASKS_CMD` each print one `deviations:` line and file nothing. A refused close,
and a node that hands the landing off, file no asks.

**Answering an ask.** Approve the record with a decision row naming its unit, then close the ask. Or
run the revert the ask names, then undo the fold in the unit's spec by hand: raise the header's rev and
add a section 9 line that says the record was reverted. Do not revert the whole commit that carries the
fold, though the ask's text still names one: it is a records commit, and it also holds the next unit's
dispatch.

## The fold order after a pass

A committed unit-harness return whose spec lies under `builds/<slug>/` carries `fold`, a sentence
the main loop acts on. It lists the deviation records the pass added from the pass's own commits:

```text
git diff --name-only --diff-filter=A <from> <sha> -- ':(glob)<build>/build/*-build-<unit>-deviation-*.md'
```

When that lists none, there is nothing to fold. Otherwise the fold is made just before the next records
commit and rides it. A unit takes two commits, apart from its fix passes:

| Commit | What it holds |
|---|---|
| the pass, `Pass: <unit-id>` | the code, the docs, the unit's own deviation, widen and acceptance records, and the kickoff stamp |
| records, `Pass: none`, between two passes | the last unit's fold and CLOSED status, its late records and agent ledger lines; the next unit's spec, INPROGRESS status, dispatch row, brief row and prompt files; the rendered indexes |

The subject of the second is `records(<unit>): folded and closed; <next unit> dispatched`. Stage its changes
before the next `--plan` and `--dispatch`, which read tracked files, and commit it before the next pass starts.

Five cases stand beside the two commits:

- A pass in a worktree of its own also gets the merge commit `pass-tree.sh --merge` makes.
- Where a spec audit is declared, the build harness commits the specs itself, because the audit reads them
  at `HEAD`.
- Two units started together share one records commit. Each is folded and closed in the next one.
- The build's last unit has no next dispatch. Its fold and status ride the build's closing records commit,
  which lands before `--close` runs.
- A unit with nothing left to build takes one records commit with no `Pass:` trailer, and no pass commit. That
  commit also folds each deviation record it holds. See
  [A unit with nothing left to build](parallel-passes.md#a-unit-with-nothing-left-to-build).

The main loop first runs the fold verb (below) over every listed record, at the repository root,
with no agent:

```text
build_records.py fold <each listed record>
```

Where it exits 0, the spec it changed rides the records commit, with no fold record. The records commit
renders the build index with `gen_build_index.py --write` and stages the build README with the rest,
because the fold moved the spec header's rev and date, which the README's units table shows. A spec
committed without its README is refused by the pre-commit hook wherever [its render](commit-render.md)
is off or declines.

Where it exits 3, every listed record is already folded, so nothing is owed and no agent is spawned.

Where it exits 1, its `the spec writer folds it` lines, or exits 2, its `refused` line naming what it
could not fold, or the kit has no `fold` verb, the main loop writes a fold record under the build's
`prompts/` and spawns the spec writer on it in the background, beside the next dispatch. The fold record
holds two sections. `## The prompt` quotes the lines the fold command printed. `## The brief` has a
`### Goal` that opens `FOLD:` and names each listed record by its path, and every other sub-head of the
build's brief, copied from that brief. The render refuses a record that lacks one the spec writer requires.
Every later render of the build passes `--input prompt=<the build's own brief>`, never that record, since
a render without the option refuses once two records hold both headings, and only a later fold's or
revision's own render passes the record it names.
When the spec writer returns, the spec and the fold record ride the next records commit.
So every listed record
is folded by the verb or by the spec writer, and none is dropped. The spec writer bumps the rev
once, writes one section 9 line naming each record, and rewrites each section a record departs from
to the record's `After`. It may edit a CLOSED spec for a fold and for nothing else, and it changes no
status and no criterion.

The harness logs `fold: ordered`, or `fold: none —` with the reason: nothing committed, a returned
sha that names no commit, or a spec outside the build folder. The build folder is read once from the
spec path, `<prefix>builds/<slug>/`, so a spec path that opens at `builds/` is inside it too.

## The fold verb

A fold that changes only the spec's header and its revision log needs no agent. The memory-tree
kit's record factory makes it as one command:

```text
python <prefix>/memory-tree/build_records.py fold <record> [<record> ...] [--says <text>] [--root <dir>]
```

It reads each deviation record and acts on the unit its record's file name names,
`<date>-build-<unit>-deviation-<n>`, never on the unit its `Departs from` address names. It finds the
one spec under the records' build's `spec/` whose H1 defines that unit. It bumps the status header's
rev and date and appends one entry after the last line of the Revision log:

```text
- rev-<N+1> · <date> · <scope> · fold: <clause>, per <stem>[, <stem>]; no design change.
```

The date is the newest record's file-name date, never the clock, so a fold run on a later day
writes the same bytes. The scope is the `§`, `AC` and `S` tokens of the records' `Departs from`
tails, or the Revision log's own section number where no tail holds one. The clause is `--says`, one
line, or `the spec already carries each record's After`. The entry wraps at 98 characters with a
two-space indent. The verb writes no other byte and keeps each line's own ending: the rewritten
header keeps its ending, and each entry line takes the ending of the line it follows, so a spec with
mixed endings is not rewritten whole. It commits nothing and renders no index: you commit the spec,
and `gen_build_index.py --write` renders its records region and the build README.

It folds only its own unit's revision: a record whose `Departs from` is `<unit>@rev-<N>` for the unit
its file name names. A record departing from another unit, another build's unit, a build slug or a
clause is routed to the spec writer with exit 1. It takes only a record reading
`Hand-off: spec-revised` with `Risk` editorial or additive. That hand-off says the spec's text
already moved, so the fold rewrites no section. The already-folded check runs before routing, so a
routed record whose stem the log already names exits 3. Every line it prints opens
`build-records: fold · `, and it exits:

| Exit | Line | Meaning |
|---|---|---|
| 0 | `<spec> · rev-<N> -> rev-<N+1> · per <stem>` | folded |
| 1 | `<record> · the spec writer folds it · Hand-off <h>, Risk <r>: the fold rewrites a section`, or `... · Departs from <address>, not <unit>@rev-<N>: the verb folds only its own unit's revision` | any other record: the spec writer folds it |
| 2 | `<record or spec> · refused · <why>` | a malformed or unreadable record, records of two units, builds or departed revisions, no spec or two, no status header or Revision log, a header rev other than the departed one, a log naming only some of the stems, or a `--says` that is blank or spans lines; each reason is one row of `FOLD_REFUSALS` |
| 3 | `<record> · already folded · <spec> section <n> names <stem>` | a retry: every stem is already in the log |

Every exit but 0 writes nothing. The verb does not check that the spec already carries each
record's `After`, nor the record's approval.

## A record the fold never reached

The `routed commits name a specced unit` leg hosts the deviation join, and at the close's bar and the
push it names each builder's `spec-to-code` record of a build opened on or after
`DEVIATION_BUILDS_CUTOFF` whose unit's spec has not moved past the revision the record departs from:

```text
deviation:   FAILED — a cutoff build's deviation record is not folded into its spec, <stem> departs from <unit>@rev-<N> and <spec path> reads rev-<M>: fold it, as the unit harness's fold order says
```

Each such line reds the leg. Fold the record as the order says, and the spec's next revision clears
it. The leg is no pass leg, so a fold that waits for the next records commit never waits on it.

## A frozen spec's edit, at the commit

The push refuses a spec of such a build that moved after its unit's first pass with no deviation
record. The same question is asked earlier: the `pre-commit` hook runs `deviation_join.py --staged`
whenever a commit stages a path under a build's `spec/` folder, or HEAD's own commit changed one. It
refuses the commit when a spec that is CLOSED or WONTDO at its base is changed materially, its header
revision unmoved, in a build opened on or after `DEVIATION_BUILDS_CUTOFF` that is no chain build, and
no tracked deviation record departs from the spec's revision:

```text
deviation: REFUSED — <path> is CLOSED at HEAD, rev-<N>, and this commit changes it materially with its header revision unmoved and no tracked deviation record departing from <unit>@rev-<N>: move the header to rev-<N+1> with its revision-log line, or add the record
```

Either remedy goes in the same commit. A status-line edit, a generated region's render and a
change of citation form alone are not material. The records read are the push's own: every tracked
`builds/*/build/*-deviation-*.md`, whichever build or unit its name carries, so a record filed under
another build's `build/` folder counts, and a copy outside any `build/` folder does not.

### An amend is graded too

Git does not tell the hook that a commit is a `git commit --amend`, so the check grades two bases
every time: each spec the index changes, against HEAD, and each spec HEAD's own commit changed,
against HEAD's first parent. A message-only `git commit --amend -m <text>` over an unrecorded frozen
edit is refused, its line naming the base:

```text
deviation: REFUSED — <path> is CLOSED at HEAD's first parent <sha8>, rev-<N>, and this commit changes it materially with its header revision unmoved and no tracked deviation record departing from <unit>@rev-<N>: move the header to rev-<N+1> with its revision-log line, or add the record
```

Amend again with the record or the rev bump staged. A fresh commit over a HEAD that made such an edit
is refused the same way, as the push refuses HEAD.

### A re-pinned citation is no revision

The commit check and the push read a spec's edit through one test, `check_material`. Past the status
line and the generated regions, it compares the two texts in their citation form, `derive_cited_form`,
which drops:

- a `(PINNED …)` or `(DERIVED …)` parenthesis, with no other parenthesis or blank line inside it;
- a parenthesis holding one backticked `path:n`, `path@oid:n` or `path#symbol` and nothing else;
- the `@oid` and `:n` of a backticked `path:n` or `path@oid:n` anywhere, keeping its path, so a
  changed host or path before the colon stays material;
- a sha of 7 to 40 lowercase hex digits holding a letter and a digit, bare or backticked, unless it
  reads as a figure of digits, one `e` and digits, such as `1e10000`;
- the words `PINNED` and `DERIVED` alone;

each with the whitespace before it, and then treats every whitespace run as one space. So a figure
re-pinned to a new citation, its value unchanged, needs no rev bump and no record. In the citation form
a changed figure stays material, and so does every other changed word, the revision log's included.

It does not see a word changed inside a dropped parenthesis, `(PINNED, node a)` against
`(PINNED, node d)`; a sha written as a design value; a change of whitespace alone; a port alone
changed in a backticked `host:port`, which reads as a re-pin; or a `host:port` alone in a parenthesis,
which is dropped whole. A sha of digits only, a sha whose one letter is a lone `e` between digits, a
citation whose path has no extension, a `path#symbol` outside a parenthesis, and the path of a
backticked citation stay material, so a re-pin to or from one of them is still a revision. When the check cannot measure,
the hook prints `could not run (exit 2)` and lets the commit through, and the push still grades it.
A commit that stages no spec starts no python for it.

## What it does not check

Whether a record's `Risk` is honest, whether the owner approved it, and, beyond the spec's revision
moving past the record's, whether the fold rewrote the sections the record names. A record of a
build opened before the cutoff is not read. The commit-time check does not refuse a chain build's
spec, a spec of a build opened before the cutoff, or a moved header with no record, which the push
grades. It reads the tracked record list from the default index and each record's working copy, so
under `git commit <path>` a record staged but not named counts, and a record whose staged copy
differs from its working copy is read as the working copy. It reads the frozen status in place of the unit's first pass, so it refuses a frozen spec
with no pass commit, where the push would not. The `asks-at-landing` freeze is read before the close
writes, so the deviation asks are not in it.
