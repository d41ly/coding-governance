# TOOL-dSteadyBar-1 — the bar runner writes no bytecode into the tree it grades

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-aLevelledCopy-18

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-build-TOOL-dSteadyBar-1-deviation-1.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-1-deviation-2.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-deviation-2.md) | deviation | — |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-fold.md) | research | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-1-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-1-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-1-2-reuse-scout.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-1-2-reuse-scout.md) | log | — |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

The run-gates canary is red on the daily held job because the bar runner imports modules of its own
kit after it fingerprints the tree, and Python writes their bytecode beside them. In a repository
that does not ignore `__pycache__/`, the runner so moves the tree itself and exits 3, TREE MOVED. This
unit starts the four interpreters of S1 and S2 with `-B`, so none of them moves the tree the runner
grades. One mode still does: under `GATE_SELFTESTS=changed` the runner starts `govkit.py` as a child with
no `-B`, which section 3 leaves out.

## 2. Scope (IN)

- **S1** — The manifest program in `tools/run-gates/run-gates.sh`, the one assigned to `legs`, starts
  with `-B`. It is the program that imports `held_halves` and `pass_legs`. Observed by AC1 and AC2.
- **S2** — The runner's three process-monitor spawns, one of `$PROCMON_SCOPE` and two of `$PROCMON_REAP`,
  start with `-B`. Those programs import `census` and its siblings. Observed by AC3 and AC4.
- **S3** — `run_pl_legs` in `tools/run-gates/run-gates.test.sh` starts the adapter with
  `PYTHONDONTWRITEBYTECODE` unset, on the `env` line it already has. The pass-leg arms then red on any
  host, one that exports the variable included. Observed by AC5.
- **S4** — Three texts state the rule. A comment above the manifest program says why it takes `-B`. The
  comments over the fixtures' `__pycache__/` ignore lines, arm 15 of `run-gates.test.sh` and the
  `ga`/`gb` fixture of `run-gates.evidence.test.sh`, stop naming the runner as the writer. The exit 3
  paragraph of `tools/run-gates/README.md` says the runner writes no bytecode into the tree, and that a
  leg which does still moves it. Observed by AC6.
- **S5** — The suite is green on the daily held job at the default branch's tip, the ask's accept line.
  NOT OBSERVED by this unit: the job runs on the default branch after the owner's landing.

## 3. Non-goals (OUT)

- An ignore line in the pass-leg fixture. It would green the suite and leave the runner's defect.
- The bytecode a LEG writes. A leg that changes the tree is what TREE MOVED reports.
- The freshness preflight, `regen.py --check`. It ends before the start fingerprint is taken, so what its
  children write cannot move the tree during the bar.
- The runner's other inline programs. They import the standard library alone, and one of them starts a
  child that does not: the selection program of `GATE_SELFTESTS=changed` runs `govkit.py shipped` with no
  `-B` (`tools/run-gates/run-gates.sh@ceb769591f:3519`). In a tree that holds govkit and does not ignore
  `__pycache__/`, that mode still exits 3, and the sentence S4 puts in the kit README is too wide for it.
  The fix is a `-B` in that child's argv. It was found after this unit closed, so this unit does not make it.
- Removing the ignore lines other fixtures carry. The proof verbs those arms run write bytecode too.
- `tools/run-gates/gate-fingerprint.sh`, whose over-sensitivity is its design.
- `measure_foreign`, which is TOOL-dSteadyBar-10's.
- Any whole-suite run without the owner's typed opt-in.

### Edges

none

## 4. Design

### What is red, and why

The held job's log of run 51049694464 at `dcfa9270` names three arms, all of the suite's section 14:
AC1, AC6 and S10. Each wanted exit 0 from the pass-leg adapter and got 3. The class is OWN CODE.

| Fact | Where |
|---|---|
| The runner takes the start fingerprint | `tools/run-gates/run-gates.sh@f41a8522:2933` |
| It then starts the manifest program with no `-B` | `tools/run-gates/run-gates.sh@f41a8522:3011` |
| That program imports `held_halves`, which imports `profile_bar` | `tools/run-gates/run-gates.sh@f41a8522:3019` |
| It imports `pass_legs`, since TOOL-aLoweredFloor-12 | `tools/run-gates/run-gates.sh@f41a8522:3125` |
| The fingerprint reads untracked files and their content | `tools/run-gates/gate-fingerprint.sh` |
| Two unequal fingerprints read `tree_moved=yes`, and a green bar then exits 3 | `tools/run-gates/run-gates.sh@f41a8522:6313` |
| The section 14 fixture commits no ignore file | `tools/run-gates/run-gates.test.sh@5dc1b988:5126` |
| One inline program of the runner already takes `-B` | `tools/run-gates/run-gates.sh@f41a8522:6199` |

A probe on node d built that fixture and ran the adapter over it (PINNED 2026-12-23, Python 3.15.2):

| Step | Runner as it stands | `-B` on the manifest program |
|---|---|---|
| first run (AC1) | exit 3, three `.pyc` files untracked | exit 0, tree clean |
| the same run again | exit 0, the cache is warm | exit 0 |
| `pass_legs.py` rewritten and committed (AC6) | exit 3, `pass_legs` bytecode modified | exit 0 |
| `pass_legs.py` replaced, `regen.py` and `kit.toml` added (S10) | exit 3 | exit 0 |

That pattern is the log's own: only a run that follows a new or changed `pass_legs.py` reds. The other
arms of the section do not assert the exit of such a run.

**Why no node saw it.** The probing session's environment held `PYTHONDONTWRITEBYTECODE=1`, and with it
the unchanged runner reads green at every step. The hosted runner sets no such variable. S3 takes the
variable out of the arm: with it exported, `run_pl_legs` cut from the suite read 0 over the unchanged runner
as it stands, and 3 with the `env -u` (PINNED 2026-12-23).

**The process monitor.** With `-B` on the manifest program alone, the fixture plus the process-monitor kit
and its conf still read exit 3: `scope.py --explain` had written the `census` bytecode. With `-B` on
all four spawns it read exit 0 and a clean tree (PINNED 2026-12-23).

### The change

Each of the four lines gains one flag. No line is added to the runner's code:

```bash
legs=$("$PYBIN" -B -c "$RKD_PROGRAM"'
... PROCMON_ROOT="$ROOT" timeout -k 5s 60 "$PYBIN" -B "$PROCMON_REAP" \
... PROCMON_ROOT="$ROOT" "$PYBIN" -B "$PROCMON_REAP" --kill-msys "$_rlt_pid" 2>&1
... PROCMON_ROOT="$ROOT" "$PYBIN" -B "$PROCMON_SCOPE" --explain "$_pm_win" 2>/dev/null \
```

`-B` stops the write and not the read, so a tree that holds a warm cache still uses it. In the suite,
`run_pl_legs` changes `env GATE_LEGS=` to `env -u PYTHONDONTWRITEBYTECODE GATE_LEGS=`.

### Inventory

This unit mints no identifier.

### Files touched (estimate)

- `tools/run-gates/run-gates.sh`
- `tools/run-gates/run-gates.test.sh`
- `tools/run-gates/run-gates.evidence.test.sh`, one trailing comment
- `tools/run-gates/README.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp: the manifest watches the runner
- `memory/builds/dSteadyBar/build/2026-12-23-build-TOOL-dSteadyBar-1-1-acceptance-ledger.md`, the unit's
  acceptance ledger: hygiene check 23 refuses the closing commit without it
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dSteadyBar/README.md`, as the index
  generator renders them on the status flip

### Rollout

One commit. No knob: the flag changes no verdict of a repository that ignores `__pycache__/`.

### Alternatives rejected

- **An ignore line in the fixture.** Probed, and it greens the arms. An adopter with no such line still
  gets a bar that voids its own verdict.
- **Exporting `PYTHONDONTWRITEBYTECODE` from the runner.** Every leg would inherit it and compile its
  imports on each run, and it would hide a leg that writes into the tree.
- **Leaving bytecode out of the fingerprint.** It would teach the digest an exception, and a committed
  `.pyc` could then change unseen.
- **Setting `sys.dont_write_bytecode` inside the program.** The same effect in one more line, and the two
  process-monitor programs would each need the same edit in another kit.

## 5. Production-readiness checklist

- security — N/A: no write path, input or permission changes; the runner writes less than before.
- perf / scale — a bar with no warm cache compiles three modules once. The two imports took 99 to 124 ms
  without a cache and 69 to 99 ms with one (PINNED 2026-12-23).
- error / empty / loading states — a sibling that is absent or raises takes the same fallback as today.
- observability — a tree some leg moves still prints the TREE MOVED line and its record.
- risks — an edit to `run-gates.sh` reads every red OWN at the bar, so the landing is the owner's.
- testing — §6 by probe; the suite's own run is owed on the owner's typed opt-in.
- migration — N/A: no stored shape moves. Bytecode an earlier bar left stays until its owner removes it.
- user docs — `tools/run-gates/README.md`, by S4. No page under `help/` names the runner's bytecode.

## 6. Acceptance criteria

The fixture is section 14's own: a scratch repository under `%TEMP%/<short-name>` holding the kit files
that section copies, `alpha`, `beta` and `gamma` in its manifest, no ignore file, and two commits. Each
probe sets `GIT_CONFIG_GLOBAL=/dev/null` and unsets `PYTHONDONTWRITEBYTECODE`; with that variable set, or a
global ignore of `*.pyc`, the probe cannot red.

- **AC1** — When `pass-legs.sh --base HEAD~1` runs for the first time in the fixture, it exits 0, and
  `git status --porcelain --untracked-files=all` prints nothing.
  Red when: the manifest program loses `-B`; the run exits 3 and three `.pyc` files are untracked.
- **AC2** — When `PASS_LIMIT_SECONDS` is rewritten in the fixture's `pass_legs.py`, the edit is committed
  and `pass-legs.sh --base HEAD~1` runs again, it exits 0. It exits 0 too after `regen.py`, `kit.toml` and
  the two evidence files of arm 14i are added and committed.
  Red when: the manifest program loses `-B`; each run exits 3.
- **AC3** — When the fixture also holds the `tools/process-monitor` kit and `.process-monitor.conf`, and
  `pass-legs.sh --base HEAD~1` runs, it prints `delegating tree kills to process-monitor`, exits 0 and
  leaves the tree clean.
  Red when: the `$PROCMON_SCOPE` spawn loses `-B`; the run exits 3 with `census` bytecode untracked.
  - fixture: a Windows host, because the runner reads its own winpid from `ps -W` first.
- **AC4** — When `grep -cF '"$PYBIN" "$PROCMON_' tools/run-gates/run-gates.sh` runs, it prints 0, and
  `grep -cF '"$PYBIN" -B "$PROCMON_' tools/run-gates/run-gates.sh` prints 3.
  Red when: either reap spawn is left without the flag, which AC3 cannot see.
  - figure: 3 is PINNED at base `e0f261ed`: one scope spawn and two reap spawns.
- **AC5** — When the text of `run_pl_legs` is cut from the suite, sourced in a shell that exports
  `PYTHONDONTWRITEBYTECODE=1`, and called over the fixture holding the runner of base `e0f261ed`, `PL_RC` is
  3. Over the fixture holding this unit's runner it is 0.
  Red when: the `env -u` is dropped; the base runner reads 0 there and the arm proves nothing.
- **AC6** — When `grep -n 'bytecode' tools/run-gates/README.md` runs, it prints the exit 3 paragraph's new
  sentence. The same grep over the two suites S4 names prints no comment naming the runner or the bar as
  the writer.
  Red when: a comment still explains an ignore line by an import that no longer writes.

## 7. Gates

`run-gates canary` · `run-gates evidence` · `govkit selftest` · `memory hygiene` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.test.sh · covers AC1 AC2 AC5 · section 14's three exit arms, now run with `PYTHONDONTWRITEBYTECODE` unset; removing `-B` from the manifest program stages the failing case · none

The suite is slow, so its whole run waits for the owner's typed `slow suites:` line and is named owed
until then. The main loop sees the arm red and then green through AC5's direct check.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, grounded at `e0f261ed`, the red reproduced by probe.
- rev-2 · 2026-12-23 · §1 · §3 · §4 · under the fold record `2026-12-23-prompt-TOOL-dSteadyBar-1-fold`, folds
  `2026-12-23-build-TOOL-dSteadyBar-1-deviation-1` (additive): Files touched gains the acceptance ledger and
  the three index renders; and `2026-12-23-build-TOOL-dSteadyBar-1-deviation-2` (loosening): the Goal and the
  Non-goals name the `govkit.py` child of the changed selection, which still writes bytecode. No criterion moves.

## 10. Reuse audit

The seam extended is the runner's own `-B` spelling, which its inline subject program already uses
(`tools/run-gates/run-gates.sh@f41a8522:6199`), and `run_pl_legs` in the canary. No existing seam fits a
wider switch: a grep of `tools/run-gates/` for `PYTHONDONTWRITEBYTECODE` and `dont_write_bytecode` finds
per-program settings and per-suite exports, and nothing the runner sets for its own spawns. This build
holds no scout record at this revision.

`gotchas.py --for-paths` over the files touched selects `fixture-passes-by-finding-nothing`, answered by S3
and by AC5's run over the base runner. The class `inherited-env-retargets-a-check` is the same trait: an
exported variable hid the red.

Recall terms used: "why does a bar over a fixture repository read TREE MOVED after the runner imports a
sibling module" --terms "TREE MOVED fingerprint bytecode __pycache__ dont_write_bytecode pass-legs canary fixture
porcelain untracked derive_key_fields"

That query did not answer: it was ended at its 550 s bound on node d (PINNED 2026-12-23), so no recall hit
informed this spec. The regrounding step runs it again.
