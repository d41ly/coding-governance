# TOOL-dSteadyBar-11 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-11
**Caused-by:** TOOL-dSteadyBar-11

This pass ran no merge bar, no suite and no gate: it mints no function, so the naming lexicon had nothing to grade.
It started from base `e63c995990`. The first three criteria were read with the spec's driver on node d, which cuts the
merge-loss block out of `tools/lexicon/selftest.py` and runs nothing else of it. A staged break is a scratch copy of
the lexicon kit, never an edit of the tree. The base's text of the block printed no `FAIL` over any of the three breaks.

**Evidences:** TOOL-dSteadyBar-11
- AC1 — `LOSS <hash> parent 2: a.sh: fb` — the `lose` check printed `ok` over the tree's check. With the hash taken
  out of the loss line it printed `FAIL`, and no other check did.
- AC2 — `graded=1` — the `later` check printed `ok`. With a definition also required in the range tip it printed
  `FAIL` with exit 1, and so did the `again` check.
- AC3 — `graded=2` — the `again` check printed `ok`. With the merge-base clause applied to the first parent only it
  printed `FAIL` with exit 1, and no other check did.
- AC4 — `.git/pre-push-refusal` — through a copy of this tree's hooks, the losing merge read `merge-loss`, its output
  held `LOSS 4a00b813 parent 2: a.sh: fb`, and the remote did not move. The merge keeping both, and that merge with
  `fb` taken out by a later commit, each read `raw-push` with `losses=0`.
- seen-red — `lexicon selftest` — red `facf0c1c33` — green `facf0c1c33` — the loss printed without the merge's hash; the merge-loss block run alone
- seen-red — `lexicon selftest` — red `facf0c1c33` — green `facf0c1c33` — the definition also required in the range tip; the merge-loss block run alone
- seen-red — `lexicon selftest` — red `facf0c1c33` — green `facf0c1c33` — the merge-base clause applied to parent 1 only; the merge-loss block run alone

The `later` check also asserts that the removing commit exists, because a commit that failed would leave the range
ending at the merge and pass the check for nothing.

Owed to the close: the RED check of the three `New arm:` lines, whose staged breaks are the three above, and the run
of the `lexicon selftest` leg.
