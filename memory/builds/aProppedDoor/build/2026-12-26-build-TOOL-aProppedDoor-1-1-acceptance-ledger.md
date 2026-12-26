**Serves:** log TOOL-aProppedDoor-1
**Caused-by:** TOOL-aProppedDoor-1

# Acceptance ledger — TOOL-aProppedDoor-1, what opening a build may write

Node `a`, 2026-12-26, on a machine that many sessions shared. The unit's builder made each observation by a direct run in a scratch
repository under `%TEMP%`. No suite, gate or bar ran. "Before" is the driver at `bafb40d4`, whose `tools/` the pass started from.
AC1, AC2, AC3 and the refs half of AC8 ran over this repository's own history, with its objects borrowed. The others ran in a small
fixture repository with a bare remote, the driver, the run-gates kit and one kit whose row renders `memory/LIVE.md` and a parent's README.

**Evidences:** TOOL-aProppedDoor-1

- AC1 — `regen.py --expected 81f4a60f45^ 81f4a60f45 memory/builds/aNarrowedTick` — five `expected` lines and exit 0, with
  `memory/builds/aCountedHours/README.md` among them. `check_opening_writes` over the same three arguments returned 0. In the fixture
  the parent's README asked alone read `differs` with the clause that selects its item cut, and `expected` with it back.
- AC2 — `check_opening_writes aNarrowedTick 81f4a60f45^ <tree>` — over a tree whose `memory/LIVE.md` differs by one
  character it returned 1 with `OW_PATH` reading `memory/LIVE.md` and both blobs in the reason. In the fixture a first `--preflight` over a hand edit of the
  index printed `preflight OK` before, and check 114 naming the commit, the path and both blobs after.
- AC3 — `regen.py --expected af9541cbab^ af9541cbab memory/builds/dWitnessedBar` — both hook files read `expected`. Over a tree
  with two commands of `.claude/hook-packs.json` altered that file read `differs`. In the fixture, with the programs and the
  fragments taken from the tree, the altered command read `expected`.
- AC4 — `memory/project/readme-contract.txt` — asked of `check_opening_writes`, this build's row is admitted, in another place too. A row that names another build, a second line
  changed, the base's last row gone and a row whose sha is no commit each returned 1 with the path. Before, a first `--preflight` over
  the honest row printed check 114.
- AC5 — `--preflight tNew` — with another build's commit on local `main` alone, before printed `preflight OK` and wrote `RUN.md`. After,
  check 114 named that commit and `foreign.txt`, and no `RUN.md` was written.
- AC6 — `git worktree add` — the recipe ends with the sha of the advertised tip, and the line before the refusal names that tip. With
  the remote's URL broken the line reads `the local main, 04444b71: the remote gave no tip`.
- AC7 — `LANDER_MODE="primary"` — the branch of AC5 passed, and one like it under a blank mode, which reads both tips. Under `in-place` with the run-gates kit removed, a changed
  `memory/LIVE.md` was admitted with one `NOTE` that names it.
- AC8 — `regen.py --expected nope HEAD memory/builds/tFoo` — exit 2 with a `REFUSED` line, and the same for a folder with `..`, an absolute
  one, an absent one, `memory` and `memory/builds`. After AC1's run `git for-each-ref` and `git status --porcelain` printed what they did before.
- AC9 — `grep -c 'regen.py --expected' tools/run-gates/README.md` — 3 (DERIVED), and 0 before. The guide equals its template, and both name
  the registry row and the advertised tip.

Owed to the close, because only a suite observes them: the arms 1t-m to 1t-p of `tools/run-gates/run-gates.test.sh`, and the in-place
arms beside those of check 114 in `tools/unattended/unattended.test.sh`, each red first.

The main loop asked AC4's five cases again after `4d3fd9bdda`, which trims the row's newlines in bash: the row at the end and in the middle
are admitted, and another build's row, a second changed line and a missing last row are refused.
