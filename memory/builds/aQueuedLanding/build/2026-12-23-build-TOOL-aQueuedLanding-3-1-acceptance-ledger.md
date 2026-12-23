# TOOL-aQueuedLanding-3 — acceptance ledger

**Serves:** log TOOL-aQueuedLanding-3
**Made-by:** owner
**Caused-by:** TOOL-aQueuedLanding-3

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is the
builder's pass-time run on 2026-12-23, node a, against scratch repositories and scratch bare remotes outside this tree.
AC1 and AC3 to AC9 ran on the fixture of the spec's section 5, once with this worktree's lander and once with the
lander at the unit's base. One deviation is recorded beside this file.

**Evidences:** TOOL-aQueuedLanding-3
- AC1 — `push-main.sh --carry --slug tFix` — the merge's line read `tFix · bring main in` with no `FOREIGN`, and the exit
  was 0. The base lander printed `unknown · bring main in  FOREIGN` and exited 1.
- AC2 — `resolve_commit_build 0ca044ccbe memory dcfa9270` — it printed `aCountedHours`. The base function printed `unknown`.
- AC3 — `push-main.sh --carry --slug tFix` — both merges' lines, `one` and `two`, read `tFix`, and the exit was 0. The base
  lander called both `unknown` and `FOREIGN`.
- AC4 — `push-main.sh --carry --slug tFix` — P1: `unknown · bring it in  FOREIGN`, exit 1.
- AC5 — `push-main.sh --carry --slug tFix` — P2: `unknown · octopus  FOREIGN`, exit 1.
- AC6 — `push-main.sh --carry --slug tFix` — P3: `zOther · res  FOREIGN`, exit 1.
- AC7 — `push-main.sh --carry --slug tFix` — P4: `unknown · bring main in  FOREIGN`, exit 1.
- AC8 — `push-main.sh --carry --slug tFix` — P5: `zOther · bring main in  FOREIGN`, exit 1. The base lander said `unknown`.
- AC9 — `push-main.sh --carry --slug tFix` — P6: `unknown · bring main in  FOREIGN`, exit 1.
- AC10 — `grep -n -e '--carry' help/landing.md` — it found the section `Whose commit a merge is`, which states the three
  conditions and that any other commit naming no build stays `FOREIGN`.

**The new arms, each red on its staged break and then passing on the built lander.** A scratch script cut the fixture
functions, case 14 and the arms out of `tools/push-main.test.sh` and ran them in place of the suite.

- F7h: the base lander, then `check_carry_set` not passing the tip. On the built lander `--land` published the merge.
- F7i: the first parent asked without the tip, so the rule reads one parent deep.
- F7j: the loop over the other parents removed.
- F7k: the loop reading the second parent alone, on which F7j stayed green.
- F7l: the rule placed before the folder read.
- F7m: an unknown first parent read as the `--slug` build, on which F7n stayed green.
- F7n: the `--slug` build printed for any first parent.
- F7o: condition 2 removed.

A tip git cannot read, an empty tip and a commit that does not exist each answered `unknown`.

Owed to the main loop: `push-main self-test` on the owner's typed opt-in, with its floor of 140 observed there, and the
pass legs `record door fixtures`, `docs`, `help page commands` and `portability (shell lines only shrink)`.

What this does not check: the suite's own run of the arms after its earlier cases, and its time. The arms add one
landing and eight prepared merges to a suite whose leg ceiling is unchanged.
