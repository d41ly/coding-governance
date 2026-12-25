# TOOL-dPlumbTally-2 — acceptance ledger

**Serves:** journal TOOL-dPlumbTally-2
**Caused-by:** TOOL-dPlumbTally-2

This pass ran no merge bar, no gate leg and no self-test suite. `F` is the fixture repository section 6 describes,
built at a short path under `%TEMP%` with `diff.renames` on. Its one-leg bar is the unit's own code over a scratch
fixture, run with the runner at `1142b3cb` and with this unit's.

**Evidences:** TOOL-dPlumbTally-2
- AC1 — `F`'s bar, its helper moved out — with the runner at `1142b3cb`, `git diff --name-only HEAD --` listed
  `other/moved.txt` alone and the leg read `INHERITED · offenders 1`. With this unit's it read
  `OWN · the diff against R touches its comparator: fx17/helper.txt`.
- AC2 — `git grep -n -e "--name-only" -- tools/run-gates/run-gates.sh` — four lines: one is a comment, and the three
  that run a diff each hold `--no-renames`.
- AC3 — `F`'s bar, the helper in place and `other/a.txt` moved to `other/b.txt` — the leg read
  `INHERITED · offenders 1` with this unit's runner.
- AC4 — `git grep -n -i "moved out"` over the kit's README and `help/bar-attribution.md` — one line in each, in the
  passages S3 names. `git grep -n "run_attribution" -- memory/gotchas/` lists the rename note, which names
  `tools/run-gates/run-gates.test.sh` as the arm's suite.
- AC5 — `git diff` over the canary suite before the commit — one `check_attr_line` call on `cmpmoved` and one
  `n=$((n+1))` line on the fixture's own diff added, and `FLOOR_ASSERTIONS` from 635 to 637 under a comment line naming
  this unit, PINNED 2026-12-24.
- AC6 — `python tools/run-gates/pass_shell.py --base HEAD~1` — over the unit's commit `0777e8d7` it printed no finding of
  the shell-role row. It printed one of the spawn-idiom row, two `var-pipe` sites in the new fixture assertion, which the
  commit after it rewrites with no pipe. The `shell-role` row is 3844, the count of the suite's lines that are neither
  blank nor a comment, PINNED 2026-12-24; the runner stays at its row of 4084.

`build_attr_fixture` was also run alone from the edited suite: it built, its manifest held the `cmpmoved` row, git listed
the moved file under its new path alone, and `--no-renames` added `fx17/helper.txt` and nothing else.

OWED to the main loop at the close: the `cmpmoved` arm of section 7, observed red with the runner at `1142b3cb` in the
fixture kit, and its fixture assertion red with the move left out, then both green; every leg section 7 of the spec
names; and the `run-gates canary` suite, which is held and runs only on the owner's typed `slow suites:` line.
