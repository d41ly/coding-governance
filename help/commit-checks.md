# The commit checks

**What it is.** A few cheap checks that once ran only at the push boundary now run in the pre-commit
hook, at the commit that would break them. Each runs only when the staged set selects it, reads only
what the commit stages, and refuses the commit with a line naming what to fix. A fix made there is
one edit; the same fix found at the push can need a history rewrite or an owner grant.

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

**How to answer it.** Set the row's value to the cutoff's date in its conf, as eight digits, stage
the file and commit again. The seed `ratchet.py measure-cutoffs` prints the measured row for every
cutoff key.

**What it does not check.**

- That the date is the conf's date. `ratchet (both ways)` grades that at the bar.
- A conf's own `*_CUTOFF` value.
- A cutoff ledger stored under another file name. The hook does not select it, though the check
  grades it when run, and the bar still grades it.
- A path staged only in a temporary index, under `git commit -a` or `git commit <path>`: the hook
  selects from the real index.
