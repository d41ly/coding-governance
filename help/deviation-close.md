# Deviation records at the close, and the spec fold

**What it is.** Under the policy key `build.divergence: proceed-recorded`, a builder that finds the
spec and the code disagreeing keeps building and commits a deviation record for each mismatch, at
`<build>/build/<date>-build-<unit>-deviation-<n>.md` (see [Role agents and `/build`](roles.md) and
[the policy file](policy.md)). Two things close the loop on those records without stopping a
builder:

- the unattended `--close` files one ask per loosening or breaking record, for the owner to review
  after the landing;
- after each pass, the unit harness orders the main loop to fold that pass's records into the unit's
  spec, beside the next dispatch, or before the build's close where no dispatch follows. The fold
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

A second close finds the OPEN ask and reuses it, so it files no duplicate. The close never refuses
for a deviation: a record in no commit, a `Risk` outside the set, a memory-tree kit that does not
resolve and a blank `ASKS_CMD` each print one `deviations:` line and file nothing. A refused close,
and a node that hands the landing off, file no asks.

**Answering an ask.** Approve the record with a decision row naming its unit, then close the ask. Or
run the revert the ask names, then revert the fold commit that cites the record in its spec's
section 9.

## The fold order after a pass

A committed unit-harness return whose spec lies under `builds/<slug>/` carries `fold`, a sentence
the main loop acts on. It lists the deviation records the pass added from the pass's own commits:

```text
git diff --name-only --diff-filter=A <from> <sha> -- ':(glob)<build>/build/*-build-<unit>-deviation-*.md'
```

When that lists none, there is nothing to fold. Otherwise the fold runs beside the next dispatch,
never before it. The build's last unit has no next dispatch, so its fold runs before the build's
close, and there the fold commit lands before `--close` runs.

The main loop first runs the fold verb (below) over every listed record, at the repository root,
with no agent:

```text
build_records.py fold <each listed record>
```

Where it exits 0, the main loop renders the build index with `gen_build_index.py --write`, because
the fold moved the spec header's rev and date, which the build README's units table shows. It then
runs `git add` on the spec and the build README and commits those two alone,
`git commit -- <spec> <build>README.md`, under the subject
`records(<unit>): fold <n> deviation record(s)` and `Pass: none`. That fold costs one command, one
render and one commit, with no fold record. A spec committed without its README is refused by the
pre-commit hook, which does not render into a partial commit.

Where it exits 3, every listed record is already folded, so nothing is owed and no agent is spawned.

Where it exits 1, its `the spec writer folds it` lines, or exits 2, its `refused` line naming what it
could not fold, or the kit has no `fold` verb, the main loop writes a fold record under the build's
`prompts/`, its Goal opening `FOLD:`, and spawns the spec writer on it in the background. When the
spec writer returns, the main loop renders the build index again and commits the spec, the fold
record and the build README alone, under the same subject and `Pass: none`. So every listed record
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
it. The leg is no pass leg, so a fold that runs beside the next dispatch never waits on it.

## What it does not check

Whether a record's `Risk` is honest, whether the owner approved it, and, beyond the spec's revision
moving past the record's, whether the fold rewrote the sections the record names. A record of a
build opened before the cutoff is not read. The `asks-at-landing` freeze is read before the close
writes, so the deviation asks are not in it.
