# The commit checks

**What it is.** A few cheap checks that once ran only at the push boundary now run in the pre-commit
hook, at the commit that would break them. Each runs only when the staged set selects it, reads only
what the commit stages, and refuses the commit with a line naming what to fix. A fix made there is
one edit; the same fix found at the push can need a history rewrite or an owner grant.

## How a refusal reads

Every check runs before the hook refuses, and the last thing it prints is one numbered list of every
fault found, so the end of the output is enough to fix them all and commit once:

```text
pre-commit: REFUSED — 2 fault(s). Every check ran, so this is the whole list; fix them all, then commit once:
  1. FAIL test_dossier_holds_no_prose · memory/map/features/x.md:12 holds prose
  2. ratchet refused; its own lines are above
```

An entry is a check's own refusal line with up to three lines after it, cut at 300 characters. A check
that prints no such line is listed by its name. Under a stale map or index stands the reason it
was not rendered into the commit ([the commit render](commit-render.md)). The `commit-msg` hook runs only
after this one passes, so its refusals are not in the list.

Every check reads what the commit holds, under `git commit -a` and `git commit -- <path>` too.

## A date-cutoffs row's value

`memory/project/date-cutoffs.txt` holds one row per `*_CUTOFF` key of a root conf. Its value column
is the cutoff date as eight digits, `YYYYMMDD`, and `99991231` for a blank cutoff.

**When it runs.** On a commit that stages a path whose last segment is `date-cutoffs.txt`, the hook
runs the memory-tree kit's `ratchet.py cutoff-dates --staged`. A commit staging no such path starts
no python.

**What it refuses.** The check reads the cutoff home from the index, not the working tree, and
prints one line per bad row, its conf and key joined by a TAB, then the commit is refused:

```text
cutoff-dates · memory/project/date-cutoffs.txt · .memory-tree.conf DEVIATION_BUILDS_CUTOFF · 1 is not a YYYYMMDD calendar day
cutoff-dates · memory/project/date-cutoffs.txt · 41 rows
```

A value is refused when it is not exactly eight digits or does not name a real calendar day: `1`,
`2026121`, `020261214` and `20260230` are refused, `20260102` and `99991231` pass. The value is
graded as the row spells it, so `020261214` is refused even though its number reads as a day. A row
the ledger parser cannot read is refused too, with its line number.

**When it cannot run.** Exit 2 is nothing measured: a git read that failed, a registration the
ledger refuses, or a usage refusal. The hook lets the commit through and prints one line, and the bar
still grades the rows:

```text
pre-commit: cutoff-dates leg could not run (exit 2); the bar still grades it
```

**How to answer it.** Set the row's value to the cutoff's date in its conf, as eight digits, stage
the file and commit again. The seed `ratchet.py measure-cutoffs` prints the measured row for every
cutoff key, whether its conf line is indented, carries an `export ` prefix or spells its key in any
case, as bash reads it.

**What it does not check.**

- That the date is the conf's date. `ratchet (both ways)` grades that at the bar.
- A conf's own `*_CUTOFF` value.
- A cutoff ledger stored under another file name. The hook does not select it, though the check
  grades it when run, and the bar still grades it.

## The names a build instrument adds

A program saved under a build's `build/` folder, a replay or a probe kept at the bytes that ran, is
graded by the lexicon like product code. The bar's `lexicon naming predicates` leg counts its
offenders; this check refuses a new one at the commit that adds it.

**When it runs.** On a commit that stages an added or modified `.py` or `.sh` file under
`memory/builds/*/build/`, the hook runs the lexicon kit's `lexicon.py --staged -- <path>...` over
exactly those paths. A commit staging no such path starts no python.

**What it refuses.** For each path, the check reads the functions and types the staged copy holds
that the committed copy does not, and grades each by the bar's two predicates: a function whose
leading word is not in the declared verb table, and a type whose name ends with a banned suffix such
as `Manager`. Each offender prints one line naming the path, line, name and, where the canon knows
it, the rename it owes, then the commit is refused:

```text
lexicon: staged · memory/builds/dX/build/replay.py:<line> · commits · leading token 'commits' is not in the declared VERBS table — UNRULED: no canon cluster holds 'commits', so this is a scoping question and not a rename
lexicon: staged · 1 path(s) · 6 definition(s) added · 5 offender(s)
```

A name already in the committed copy is not graded again, so an edit to an instrument that holds
old offenders passes. A file moved with `git mv` is compared with its source, so a move adds nothing.
The kit's verb and suffix waiver files waive here as they do at the bar.

**When it cannot run.** Exit 2 is a git read that failed or a usage refusal, so nothing was measured.
The hook lets the commit through and prints one line, and the bar's `lexicon naming predicates` leg
still grades the names:

```text
pre-commit: lexicon staged leg could not run (exit 2); the bar still grades it
```

**How to answer it.** Rename the function so it leads with a verb the table declares (the line names
the rename when the canon holds one), or the type so it ends with no banned suffix, stage it and
commit again. Where the instrument must stay at the bytes
that ran, `git commit --no-verify` keeps it, and the bar's pin still counts its offenders.

**What it does not check.**

- A `.js` instrument, or any file outside `memory/builds/*/build/`.
- The naming-convention and vocabulary cells, the pin's count, and a name the commit removes.
- A file whose staged copy does not parse: it reads as holding no definition, and the bar grades it.
- A name git quotes because it holds non-ASCII characters: the hook selects by the unquoted spelling.
