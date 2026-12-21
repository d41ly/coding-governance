# TOOL-dWellOiledMachine-1006 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1006

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-19 over base `59319a51e` with this pass's change applied. The criteria that run the door ran in
a scratch clone under `%TEMP%` holding this pass's files, and each staged break was made in a scratch copy.

**Evidences:** TOOL-dWellOiledMachine-1006
**Caused-by:** TOOL-dWellOiledMachine-1006
- AC1 — the command printed `[] [] ['breaker'] ['count'] ['other']`. Before the edit its first list read
  `['breaker', 'count']`.
- AC2 — the roles adopter's `--scaffold` in the clone rendered 12 agent files (PINNED 2026-12-19), byte-equal to the
  render of the kit at `ce47cf6a0`, and the `git diff --stat` listed none. The second command printed `False`.
- AC3 — `route-refusal` exited 0 in 2.4 s (PINNED 2026-12-19) and printed one line opening
  `refusal — self · route retry` and ending `draw none · budget drawn`. The run-state file's diff was one added line,
  `draw · re-dispatch · item.build.unit-pass · 55/122` (PINNED 2026-12-19) and its draw id.
- AC4 — the line ended `draw re-dispatch`, and the file gained no line.
- AC5 — with no `answers` the command exited 2, its line saying the return names no work order it answers, with
  nothing on standard output. With `budget.py` moved aside it exited 2 naming the loop kit and the places it looked.
  Neither run changed the run-state file.
- AC6 — in the clone whose budget `state` read `spent`, the owner's return exited 0 with `answer choose-ending`, its
  line ending `draw none · budget exhausted`, and no row was added.
- AC7 — the `grep -c` printed 0 and the `grep -lE` printed all four paths.

S3's other refusals ran in the clone too: a marker whose item is `-`, a build `budget.py` refuses, and a draw cut at
a bound lowered in process each raised the refusal with no route, the last naming `budget.py state --build`. Four
malformed `optional` values in the schema (PINNED 2026-12-19) each exited 2 with an R2 line.

The naming lexicon exited 0.

**Owed to the close (M6):** the legs of the spec's section 7, and the RED and GREEN of arm 43's new cases in
`tools/roles/adopt-roles.test.sh` through the suite itself. The arm's Python body was run here, less its render and
catalogue checks, over a hand-built fixture, and every new case read 1. With the draw taken out of
`print_refusal_route`, `drawn`, `nokit` and `exhausted` read 0; with the door drawing for every refusal, `undrawn`
read 0.

## Deviation — the arm's fixture takes two whole kits

Section 7 says the fixture is given the loop kit's `budget.py`. That file imports other modules of its own kit and
reads the memory-tree kit through them, so it cannot run alone. The arm copies both kits whole into its fixture,
after arm 43's own plants have run, and leaves the fixture every other arm builds as it was.
