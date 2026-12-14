# Deviation records at the close, and the spec fold

**What it is.** Under the policy key `build.divergence: proceed-recorded`, a builder that finds the
spec and the code disagreeing keeps building and commits a deviation record for each mismatch, at
`<build>/build/<date>-build-<unit>-deviation-<n>.md` (see [Role agents and `/build`](roles.md) and
[the policy file](policy.md)). Two things close the loop on those records without stopping a
builder:

- the unattended `--close` files one ask per loosening or breaking record, for the owner to review
  after the landing;
- after each pass, the unit harness orders the main loop to have the spec writer fold that pass's
  records into the unit's spec, beside the next dispatch.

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

When that lists none, there is nothing to fold. Otherwise the main loop writes a fold record under
the build's `prompts/`, its Goal opening `FOLD:`. It spawns the spec writer on it in the background
beside the next dispatch, never before it. When the spec writer returns, the main loop commits the
spec and the fold record alone under `Pass: none`. The spec writer bumps the rev once, writes one
section 9 line naming each record, and rewrites each section a record departs from to the record's
`After`. It may edit a CLOSED spec for a fold and for nothing else, and it changes no status and no
criterion.

The harness logs `fold: ordered`, or `fold: none —` with the reason: nothing committed, a returned
sha that names no commit, or a spec outside the build folder.

## What it does not check

Whether a record's `Risk` is honest, whether the owner approved it, and whether the main loop
acted on `fold`. The `asks-at-landing` freeze is read before the close writes, so the deviation asks
are not in it.
