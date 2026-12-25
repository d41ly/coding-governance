# TOOL-dSteadyBar-9 — the line-length suite copies the whole policy reader into its fixture

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 9 · closes TOOL-dCalibratedLens-49

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-build-TOOL-dSteadyBar-9-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-9-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

One arm of `tools/check-line-length.test.sh` is red on the daily held job. Its fixture copies four
named files of the policy kit, and the reader has since come to need a fifth. This unit makes the
fixture copy every module and data file of the kit, so the arm grades the warn switch again and the
next module the reader imports cannot red it.

## 2. Scope (IN)

- **S1** — `build_repo` in `tools/check-line-length.test.sh` copies each `.py` and each `.toml` file at
  the top of the policy kit into `P/kit/`, in place of the four names it lists. Observed by AC1, AC2
  and AC3.
- **S2** — The comment above that line says why the copy names no file: the reader refuses when a module
  it imports is absent, and a refusal reads as `refuse`. Observed by AC4.
- **S3** — The suite is green on the daily held job at the default branch's tip, the accept line of
  TOOL-dCalibratedLens-49. NOT OBSERVED by this unit: that job runs on the default branch, after the
  owner's landing.

## 3. Non-goals (OUT)

- `tools/check-line-length.sh`. Its answer to a refused reader is the declared one. It does not print
  the refusal's own text, and that is no part of this red.
- `tools/policy/`. The refusal is right: a reader with a module missing cannot validate the file.
- The same short copy list in other suites. `.githooks/pre-push.test.sh`,
  `.githooks/pre-push.runlog.test.sh` and `tools/run-gates/verdict_backends.py` belong to
  TOOL-dSteadyBar-5, TOOL-dSteadyBar-7 and TOOL-dSteadyBar-2. The roles and unattended suites that
  carry it are outside this build.
- A copy helper shared across suites.
- A run of the whole suite without the owner's typed opt-in.

### Edges

none

## 4. Design

### What is red, and why

The held job's log of run 51049694464 at `dcfa9270` holds one failing arm of the suite's 20: "under
budgets.enforce warn an over-length line prints BUDGET WARN and passes". It wanted exit 0 and got 1,
with the text `the policy reader refused, so a breach refuses as before`.

| Fact | Where |
|---|---|
| The fixture copies `budgets.py`, `policy.py`, `caps.toml` and `catalogue.toml` alone | `tools/check-line-length.test.sh@274cfe7f:386` |
| `validate` imports `presets` for every policy file, and a failed import is a problem of the file | `tools/policy/policy.py@983fd2d8:677` |
| That import became unconditional in `d301867817`, on 2026-12-15 | TOOL-dWellOiledMachine-54 |
| A reader that refuses gives the cap the mode `refuse` | `tools/policy/budgets.py#READER_REFUSED` |

The fixture was rebuilt on node d on 2026-12-23, and its copied `budgets.py resolve --explain
line-length` printed the refusal the gate swallows: `presets.py … does not import … No module named
'presets'`. The class is own code. No trait of the runner host is involved, because node d reads the
same red. The ask is older than that import, so an earlier red of this suite had another cause. Only
the arm above is red at `dcfa9270`.

### The change

```bash
cp "$ROOT/$POLICY_DIR"/*.py "$ROOT/$POLICY_DIR"/*.toml P/kit/ || return 2
```

The arm itself does not change: it moves `P/kit/*` in beside the gate's copy as it does today.

### The one-arm probe

It sources the suite's own fixture and arms with a stub harness that runs only the arm whose label
matches, so no whole suite runs. `SUITE` is the file under test and `KITS` the directory holding the
`policy` kit to copy. Run it from the repository root in Git Bash:

```bash
R=$PWD; W=$(cygpath -u "$TEMP")/sb9; rm -rf "$W"; mkdir -p "$W"
GATE=$R/tools/check-line-length.sh PFX=tools/ POLICY=policy ROOT=$KITS POLICY_DIR=policy _rkd_py=python
arm() { case $1 in *"$WANT"*) ;; *) return 0 ;; esac
  ( unset GIT_DIR GIT_WORK_TREE; cd "$W" && eval "$4" && eval "$5" ) > "$W.out" 2>&1; rc=$?
  [ "$rc" = "$2" ] && grep -qF -- "$3" "$W.out" && echo "ok $1" || echo "FAIL $1 rc=$rc"; }
build_fixture() { ( cd "$W" && "$1" ); }
run_arms() { :; }
. <(sed -n '/^build_line()/,$p' "$SUITE"); rm -rf "$W" "$W.out"
```

Its readings on node d (PINNED 2026-12-23), with `WANT="budgets.enforce warn"`:

| Copy line | The kit as it stands | A kit whose `policy.py` imports a planted new module |
|---|---|---|
| the four names, as at BASE | FAIL, exit 1 | not run |
| the four names and `presets.py` | ok | FAIL, exit 1 |
| the two globs | ok | ok |

### Inventory

This unit mints no identifier.

### What it does not check

The arm reads one policy file, holding `budgets.enforce` alone. A module the reader needed from outside
its own directory would still be absent from the fixture, and the arm would red as it does now.

### Files touched (estimate)

- `tools/check-line-length.test.sh`

### Alternatives rejected

- **Adding `presets.py` to the list.** It greens the arm today. The table above shows it red at the next
  import, which is how this red arose.
- **Deriving the list from `policy.py`'s import lines, as TOOL-dSteadyBar-5 does.** That suite keys a
  shared template cache on the list, so it wants a short one. This fixture is built once per run and
  keys nothing, so the globs are shorter and cannot miss an import's shape.

## 5. Production-readiness checklist

- security — N/A — a test fixture changes, and no write path or input does.
- perf / scale — one `cp` in place of four, over a few more files, once per suite run.
- error / empty / loading states — a glob that matches nothing makes `cp` fail, and `build_repo` returns 2.
- observability — N/A — the arm's label and message are unchanged.
- risks — a fixture that passes by finding nothing. The arm wants the literal `BUDGET WARN` row, which
  only an answering reader produces, and AC1's red half is the BASE file.
- testing — the arm itself, probed alone by the unit pass.
- migration — N/A — no stored shape changes.
- user docs — N/A — no page under `help/` describes a suite's fixture.

## 6. Acceptance criteria

- **AC1** — When the §4 probe runs with `WANT="budgets.enforce warn"`, `KITS` the worktree's `tools`
  directory and `SUITE` the changed file, it prints `ok under budgets.enforce warn an over-length line`.
  Red when: `SUITE` is the BASE file, whose copy holds no `presets.py`; the probe prints `FAIL` and `rc=1`.
- **AC2** — When the same probe runs with `KITS` a scratch copy whose `policy.py` also imports a new
  module planted beside it, it prints `ok` for that arm again.
  Red when: the copy names its files, so the planted module stays behind and the arm reads `rc=1`.
- **AC3** — When the probe runs with `WANT="no policy kit beside"`, it prints `ok` for that arm.
  Red when: `build_repo` puts the kit beside the gate for every arm, and the breach warns.
- **AC4** — When `grep -n -B4 'POLICY_DIR"/\*.py' tools/check-line-length.test.sh` runs, the comment it
  prints names the missing module as the reason the copy lists no file.
  Red when: the comment is left as BASE has it, naming the policy file alone.

## 7. Gates

`line-length gate selftest` · `lexicon naming predicates` · `memory hygiene`

New arm: tools/check-line-length.test.sh · covers AC1 AC2 · the existing `budgets.enforce warn` arm, whose fixture changes; the BASE copy line stages its failing case · none

The suite is held, so its whole run is owed until the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, the red reproduced and the fix probed on node d.

## 10. Reuse audit

The seam is the suite's own `build_repo` fixture and its `P/kit` staging directory; nothing is added
beside it. No existing seam fits a shared copy: a search of `tools/` and `.githooks/` for
`budgets.py` found each suite carrying its own copy line, and `tools/policy/check_policy.py` naming its
files for its own fixtures. No reuse scout record exists for this build at the time of writing.
The recall query answered with 40 hits, and none of them names this fixture's missing module.

`gotchas.py --for-paths` over the file touched selects `fixture-passes-by-finding-nothing`, answered by
AC1's red half, and `two-answers-to-one-question`, answered by copying the kit and not a list of it.

Recall terms used: measure_foreign CEILINGS_LIVE census ps wedged timeout unknown policy presets budgets fixture kit-copy reader-refused
