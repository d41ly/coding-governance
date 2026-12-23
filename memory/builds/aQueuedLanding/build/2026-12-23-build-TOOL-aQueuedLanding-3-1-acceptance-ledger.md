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
