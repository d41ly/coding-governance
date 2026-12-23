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

## The fix of the closing review's item H1, 2026-12-23

The tree of a merge must now be git's own merge of its two parents (deviation 9), and two arms change with it
(deviation 10). The lander before the fix is the one at 33fcb16d1e. No suite and no bar ran. The observations are the
builder's, on node a: a scratch script cut the fixture and the arms F7h to F7r out of `tools/push-main.test.sh` and ran
each arm on its staged break and then on the fixed lander, over one prepared branch.
The run stalled once in `--prepare`, which does not call the changed function, with an idle shell and no child. F7q and
F7r then ran in a second run over the same fixture.

**The three new arms, on the lander before the fix, on the fixed one with the tree check removed, and on the fixed one.**

- F7p, another build's folder put back to the first parent's copy: both red, `tFix · a merge naming nothing` and exit 0.
  Then `unknown · a merge naming nothing  FOREIGN` and exit 1.
- F7q, a merge made with `-s ours`: both red, `tFix · a merge naming nothing` and exit 0. Then `unknown` and `FOREIGN`,
  exit 1.
- F7r, a clean merge amended to put back a file outside every build folder: both red, `tFix · a merge naming nothing` and
  exit 0. Then `unknown` and `FOREIGN`, exit 1.

**The arms F7h to F7o again, since the rule's code changed.** Each passed on the fixed lander, F7h with its landing, and
each was red on its break:

- F7h: `check_carry_set` not passing the tip.
- F7i: the first parent asked without the tip.
- F7j: the ancestor test of the second parent removed.
- F7k: the rule taking two parents or more.
- F7l: the folder read removed. It stayed green with the rule placed before the folder read.
- F7m: an unknown first parent read as the `--slug` build.
- F7n: the `--slug` build printed for any first parent.
- F7o: condition 2 removed, on the plain merge that deviation 10 records.

**Probes of the function itself.**

- AC2's command, unchanged, printed `aCountedHours` for 0ca044ccbe.
- `git merge-tree` over the parents of 0ca044ccbe and of ff3f7cd7: each merge holds the tree it printed, with exit 0.
- In a scratch repository a conflict resolved by hand, an octopus with every other parent in the tip, and a clean merge
  under a git without `merge-tree` each printed `unknown`, and the clean merge printed `tFix`. The function before the fix
  printed `tFix` for all four.

Owed to the main loop: `push-main self-test` on the owner's typed opt-in, with its floor of 143 observed there, and the
pass legs `record door fixtures`, `docs`, `help page commands`, `portability (shell lines only shrink)`, the memory
hygiene leg and the gotchas legs.

What this does not check: a merge that a folder or a subject claim answers for. A merge whose subject claims this build,
or whose combined diff shows this build's folder alone, still reads as this build's when it reverts another build's
landed file. The spec keeps folders and claims first, so this fix leaves that as it was.
