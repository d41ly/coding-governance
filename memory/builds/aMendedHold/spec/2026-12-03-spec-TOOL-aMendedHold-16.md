# TOOL-aMendedHold-16 — the dead-scanner arm's stub interpreter answers the resolver's probe as the resolver asks it today

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 15

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `line-length gate selftest` fails one arm of twenty: a scanner that dies mid-run reads `OK`
at exit 0. The arm's stub interpreter no longer passes the launcher resolver's probe, so the gate
never runs the stub and scans with a real interpreter. The stub answers the probe again, the gate
picks it, and the arm observes the dead scan it was written for.

## 2. Scope (IN)

- **S1** — `tools/check-line-length.test.sh#build_repo` writes the `deadpy` stub so that a call
  carrying a `-c` argument is handed to the launcher the suite resolved for itself, and every other
  call exits 4. Observed by AC1.
- **S2** — The stub still dies at the scan: called with a script path, it exits 4 and prints
  nothing. Observed by AC2.
- **S3** — The arm `a scanner that dies mid-run is a named failure, not a certified zero` keeps its
  label, its expected exit 1, its expected sentence and its subject command. Observed by AC3.

## 3. Non-goals (OUT)

- No edit to `tools/check-line-length.sh`. Its dead-scan branch is right, and section 4 shows it was
  never reached.
- No edit to `resolve_python`, canonical or inline. Passing over a candidate that does not run is
  its stated behaviour.
- No change to another arm, to `SELFTEST_FLOOR`, or to the arm count of 20.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The base record holds the leg's failing line: the arm expected exit 1 naming `the offender scan did
not run for this subject`, and got exit 0 with `line-length OK — subject.md: 0 over 450 characters`.

The arm runs the gate with `LINELEN_PY=$PWD/deadpy`
(`tools/check-line-length.test.sh@169c1ab4ca34:475`). The gate hands that override to its inline
resolver (`tools/check-line-length.sh@a9d37eb4d10f:247`) and runs the scan with whatever the
resolver prints (`tools/check-line-length.sh@a9d37eb4d10f:355`).

The stub is three lines: it exits 0 when its first argument is `-c`, and exits 4 otherwise
(`tools/check-line-length.test.sh@169c1ab4ca34:380`). Its comment states the intent: an interpreter
that dies after the resolver's probe accepted it.

The resolver's probe is `"$_rp_c" -I -c '<print the version and the executable>'`, and a candidate
is accepted only when its output opens with a `major.minor` at or above the floor
(`tools/check-line-length.sh@a9d37eb4d10f:96`). The stub sees `-I` as its first argument, exits 4
and prints nothing. The resolver records it as `did not run`, moves to the next candidate and prints
a real launcher. The gate then scans a clean subject with a working interpreter and prints `OK`.

The probe took this shape in commit ed135af16, TOOL-dSafePassage-11, on 2026-10-26. Its parent's
probe was `"$_rp_c" -c "import sys"`, judged on exit status alone, which the stub was written to
pass in commit d09e63724.

A probe on 2026-12-03 sourced `tools/lib/resolve-python.sh` and called `resolve_python` with a copy
of the stub as its override. It printed the node's real `python3.exe` at exit 0. PINNED, measured
2026-12-03 on node `a`.

### Product or suite

The defect is in the suite. The gate's branch for a scanner that exits non-zero is in place
(`tools/check-line-length.sh@a9d37eb4d10f:412`) and the arm never reached it. The resolver changed
its probe through a landed unit, on purpose, and the fixture's stand-in for an accepted interpreter
went stale against it.

### The fix

`build_repo` writes the stub from the launcher the suite already resolved, `_rkd_py`
(`tools/check-line-length.test.sh@169c1ab4ca34:339`):

```bash
printf '#!/usr/bin/env bash\nfor a in "$@"; do [ "$a" = "-c" ] && exec %q "$@"; done\nexit 4\n' "$_rkd_py" > deadpy
```

A probe call carries `-c`, so the real launcher answers it with a real version and the resolver
accepts the stub. An override is echoed as given
(`tools/check-line-length.sh@a9d37eb4d10f:108`), so the gate's `PY_BIN` is the stub. The scan call
carries a script path and no `-c`, so the stub exits 4 and the gate takes its dead-scan branch.

The stub delegates the probe and does not print a version of its own. A literal version would go
stale at the next floor raise, and a literal probe shape at the next probe change.

The same 2026-12-03 probe wrote this stub and called `resolve_python` with it: the resolver printed
the stub's own path at exit 0, and the stub called with a script path and two arguments exited 4.
PINNED, measured 2026-12-03 on node `a`.

The arm checks as much as before. Its expected exit and sentence are unchanged, and it now reaches
the branch it names. No help page moves: `help/size-caps.md` names no arm of this suite.

### Alternatives rejected

- A stub that prints a literal version at the floor. It restates `python-floor.txt` in a fixture.
- Unsetting the fall-through candidates so the resolver refuses. The arm would then observe the
  resolver's refusal at exit 2, a different branch from the one it names.
- Changing the gate to refuse an override the resolver passed over. The resolver owns that rule, and
  the gate's own branch is not at fault.

### Files touched (estimate)

- `tools/check-line-length.test.sh`

## 5. Acceptance criteria

- **AC1** — When a scratch script sources `tools/lib/resolve-python.sh` and runs `resolve_python
  <stub>` over a stub written by the suite's new `printf` line, it prints the stub's own path and
  exits 0.
  Red when: the stub answers the probe with no version, where the resolver prints another launcher,
  the base reading.
  - `fixture:` the stub is written under the run's scratch directory from the line in
    `build_repo`, with the launcher `resolve_python` prints with no argument.
- **AC2** — When that stub runs as `<stub> scan.py subject.md 450`, it exits 4 and prints nothing.
  Red when: the stub hands a scan call to the real launcher.
- **AC3** — When `git diff 41554698f -- tools/check-line-length.test.sh` runs, every changed line
  sits inside `build_repo`, and the four lines of the arm at
  `tools/check-line-length.test.sh@169c1ab4ca34:473` are unchanged.
  Red when: the diff touches the arm's expected exit, its sentence, or `SELFTEST_FLOOR`.
- **AC4** — When the leg `line-length gate selftest` runs alone at the fix commit, it exits 0 and
  its arm count reads 20, where the base run read `FAIL (1 of 20 arms, width 1)`.
  Red when: any arm line reads `FAIL`.
  - `permission:` the main loop runs the leg under the owner's typed opt-in; a role agent runs no
    suite.
  - `figure:` DERIVED. 20 is `SELFTEST_FLOOR`, and both readings are read from the two runs' logs.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`: exit 1 at the base, exit 0 at the fix commit, twenty arms at both. Both
readings land under `build/`. The suite carries the slow-suite block, so the run needs the owner's
typed opt-in. The unit adds and moves no arm: the dead-scanner arm is red at the base and is the
regression arm.

`line-length gate selftest`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is `tools/check-line-length.test.sh#build_repo`, which already writes the stub, and the
suite's own `_rkd_py`, which already holds a resolved launcher; the unit changes one fixture line
and builds nothing. `tools/codebase-map/reuse_lookup.py "a self-test fixture stub interpreter the
launcher resolver accepts and that dies at the scan"` ranked `resolve_kit_dir` and `resolve_bash`,
neither of which stages a dying interpreter. Recall returned TOOL-dSafePassage-11 for the floor and
its probe.

Recall terms used: resolve_python floor probe deadpy coverage_join requires memory-tree
extract_runner_function run_bash no-govkit leg_factory intake apply
