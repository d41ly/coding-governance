# TOOL-dSteadyBar-2 — three legs name the feature they test, and the verdict plants' fixture holds the whole policy reader

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 2 · closes TOOL-aLevelledCopy-17

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-build-TOOL-dSteadyBar-2-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-2-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyBar-2-deviation-3.md](../build/2026-12-23-build-TOOL-dSteadyBar-2-deviation-3.md) | deviation | — |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-24-prompt-TOOL-dSteadyBar-2-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-2-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-2-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-2-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-2-fold.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-2-fold.md) | research | — |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

The run-gates gov canary is red on the daily held job for two reasons. Three legs are claimed by a
dossier whose feature they do not name, and two plants of `verdict_backends.py` build a fixture the
policy reader and the lander refuse. This unit declares the three edges and mends the fixture, so the
canary grades the manifest and the verdict backends again.

## 2. Scope (IN)

- **S1** — Three `[[gate_leg]]` rows of `tools/memory-tree/kit.toml` gain
  `tests = ["feature.memory-tree-hygiene"]`: `record origin (stored origin against history)`,
  `record origin selftest` and `adopt program selftest`. `tools/gate-legs.json` is rendered from them by
  `leg_factory.py --write`. Observed by AC1 and AC2.
- **S2** — `write_fixture_tree` in `tools/run-gates/verdict_backends.py` copies every `*.py` module of the
  policy kit, derived from the kit's directory, beside the two data files it names today. Observed by AC3
  and AC5.
- **S3** — `FIX_ENV` in the same file sets `PYTHONDONTWRITEBYTECODE` to `1`, so a fixture process leaves
  the fixture's tree clean for the lander. Observed by AC4.
- **S4** — The suite is green on the daily held job at the default branch's tip, the ask's accept line.
  NOT OBSERVED by this unit: the job runs on the default branch after the owner's landing.

## 3. Non-goals (OUT)

- Any edit to `tools/run-gates/run-gates.gov.test.sh`. Its arms are right; what they grade is not.
- The dossier `memory/map/features/memory-tree-hygiene.md`. Its three claims are true.
- A gate that compares `tests` with the claims at the bar. The gov canary is that gate, and it is held.
- The policy kit's descriptor in the fixture. Its generated-output rows make the fixture lander regenerate
  files the fixture does not hold.
- The bytecode `policy.py` writes in a project that does not ignore `__pycache__/`. A lander there refuses
  the tree as holding untracked files. That is the policy kit's own defect, outside this build's goal.
- The copy lists of other suites, which TOOL-dSteadyBar-5, TOOL-dSteadyBar-7 and TOOL-dSteadyBar-9 own.
- Any whole-suite run without the owner's typed opt-in.

### Edges

- **hands-off** `TOOL-dSteadyBar-6` — the mended fixture of `verdict_backends.py`, which arms 43 and 44 of
  the push-main self-test run through its two lander plants

## 4. Design

### What is red, and why

The held job's log of run 51049694464 at `dcfa9270` names three claims and two plants. Each was reproduced
on node d on 2026-12-23. Every one is OWN CODE; the runner's one trait is that it does not export
`PYTHONDONTWRITEBYTECODE`, which hid the third cause below from the probing session.

| Red | Cause |
|---|---|
| the three dossier claims | the leg rows were added with a dossier claim and no `tests` key |
| `undeclared`, `read` and the lander | the fixture's `policy.py` cannot import `presets` |
| `unregistered` and `undeclared`, the lander | the `read` before it wrote `tools/policy/__pycache__/` |

**The claims.** Arm G11 compares each leg's `tests` with the dossiers' `gate-legs`, both ways
(`tools/run-gates/run-gates.gov.test.sh@04ddbe86:670`). TOOL-dLinkedLibrary-9 and TOOL-dLinkedLibrary-47
added the rows. A probe ran the arm's own compare over the manifest: it found those three and nothing
else, and with the three `tests` values added in memory it found none.

**The module.** `write_fixture_tree` copies four files of the policy kit by name: `policy.py`,
`budgets.py`, `caps.toml` and `catalogue.toml` (`tools/run-gates/verdict_backends.py@beb5bb24:824`).
`policy.py` imports `presets` for every policy file since TOOL-dWellOiledMachine-54, and reports a failed
import as a problem of the file (`tools/policy/policy.py@983fd2d8:677`). The copy therefore refuses before
it reads the key the plant is about.

**The bytecode.** `policy.py` imports `budgets`, so the plant's `read` writes bytecode into the fixture's
work tree, which holds no ignore file. The lander refuses a tree with untracked files, exit 2, before it
reads the verdict (`tools/push-main.sh@fab863cb:2175`). The plant owes exit 1 with the refusal's names.

Probed over the module's source with each edit applied in memory (PINNED 2026-12-23, scenarios held):

| Plant | As it stands | `presets.py` alone | `FIX_ENV` alone | Both |
|---|---|---|---|---|
| `undeclared` | 1 of 3 | 2 of 3 | 1 of 3 | 3 of 3 |
| `unregistered` | 2 of 3 | not run | 3 of 3 | 3 of 3 |
| `lander-peer` | 0 of 2 | 2 of 2 | not run | 2 of 2 |
| `lander-refused` | 2 of 3 | 3 of 3 | not run | 3 of 3 |

The Both column was read twice: with `presets.py` named, and with the derived list below.

### The change

```python
for name in (*sorted(p.name for p in policy.glob("*.py")), "caps.toml", "catalogue.toml"):
```

`policy` is the directory `resolve_kit_dir` answers, as today. The next module `policy.py` imports then
travels with it. `FIX_ENV` gains the key `"PYTHONDONTWRITEBYTECODE": "1"`; `run_fixture_command` lays
`FIX_ENV` over the caller's environment, so the lander's own children inherit it.

In the descriptor, `tests` sits after `tag`, where the kit's other rows put it. The rendered key order is
the factory's.

### Inventory

This unit mints no identifier. `feature.memory-tree-hygiene` is a tag other rows already name.

### Files touched (estimate)

- `tools/memory-tree/kit.toml`
- `tools/gate-legs.json`, rendered
- `tools/run-gates/verdict_backends.py`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp: the manifest watches the leg manifest
- `memory/builds/dSteadyBar/build/2026-12-23-build-TOOL-dSteadyBar-2-acceptance-ledger.md`, the unit's
  acceptance ledger: hygiene check 23 refuses the closing commit without it
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dSteadyBar/README.md`, as the index
  generator renders them on the status flip

### Rollout

One commit, before TOOL-dSteadyBar-6 is built.

### Alternatives rejected

- **Dropping the three claims from the dossier.** The arm would pass, and the map would stop saying which
  legs grade the feature.
- **Adding `presets.py` to the list by name.** It greens the plants today and breaks them at the next
  import, as this one did.
- **Copying every `.toml` file too.** Probed: with `kit.toml` present the fixture lander ran the kit's
  generated-output rows and failed there, or outlived a 60 s bound (PINNED 2026-12-23).
- **An ignore file in the fixture tree.** Not probed. It commits one more file into the fixture to say what
  one environment key says for every process the fixture starts.

## 5. Production-readiness checklist

- security — N/A: no product write path changes. `verdict_backends.py` moves only in its `--fixture` half.
- perf / scale — each mended plant now runs the lander to its verdict read.
  The four took 8 to 17 s each (PINNED 2026-12-23).
  The logged suite step took 95 s of its 180 s bound (PINNED 2026-12-22).
- error / empty / loading states — a policy kit that does not resolve still raises before any plant runs.
- observability — a missed scenario still prints its exit, the exit owed and the names it lacked.
- risks — the held bound: the two plants add a few seconds to a step
  with 85 s to spare (DERIVED: the step's bound less its logged time, both under perf / scale).
- testing — §6 by direct runs of the module and the compare; the suite's own run is owed on the opt-in.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour changes.

## 6. Acceptance criteria

Each plant runs with `env -u PYTHONDONTWRITEBYTECODE`, so S3 is what keeps the fixture clean.

- **AC1** — When arm G11's inline program, cut from the gov canary, runs over
  `tools/gate-legs.json` and the dossiers, it exits 0 and prints nothing.
  Red when: one of the three rows loses its `tests` key; the program names the leg and exits 1.
- **AC2** — When `python tools/run-gates/leg_factory.py --check` runs, it prints `fresh` and exits 0.
  Red when: the descriptor is edited and the manifest is not rendered.
- **AC3** — When `python tools/run-gates/verdict_backends.py --fixture --plant undeclared` runs, it exits 0
  and its last line reads `3 of 3 scenario(s) held · all held`.
  Red when: the fixture's policy kit lacks `presets.py`; `read` names the failed import and misses.
- **AC4** — When `python tools/run-gates/verdict_backends.py --fixture --plant unregistered` runs, it exits
  0 with `3 of 3 scenario(s) held · all held`, and its output names no `__pycache__`.
  Red when: `FIX_ENV` loses the key; the lander exits 2 naming `tools/policy/__pycache__/`.
- **AC5** — When the same command runs with `--plant lander-peer` and with `--plant lander-refused`, each
  exits 0 and prints `all held`.
  Red when: the copied reader cannot import a module; the lander says the verdict does not read.

## 7. Gates

`run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `govkit selftest` · `policy fixtures` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

No arm is added or moved. G11 and the plant loop are the arms, and each is red today, so the main loop's
red observation is the run at the base and its green one the run at the tip.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, grounded at `e0f261ed`, each red reproduced by probe.
- rev-2 · 2026-12-24 · §4 · §5 · under the fold record `2026-12-24-prompt-TOOL-dSteadyBar-2-fold`, folds
  `2026-12-23-build-TOOL-dSteadyBar-2-deviation-3` (additive): Files touched gains the acceptance ledger and
  the three index renders. Three figures of §4 and §5 gain a pin on their own line, none changed. No scope
  item or criterion moves.

## 10. Reuse audit

The seams extended are `write_fixture_tree` and `FIX_ENV` in `tools/run-gates/verdict_backends.py`, and the
`[[gate_leg]]` rows `leg_factory.py` renders. No existing seam fits the copy list itself: a grep of `tools/`
for `budgets.py` finds the same hand-written copy list in three unattended suites and no helper that owns
it, and TOOL-dSteadyBar-5 derives its own in shell. This build holds no scout record at this revision.

`gotchas.py --for-paths` over the files touched selects `fixture-passes-by-finding-nothing`, answered by the
scenario counts AC3 to AC5 read, and `two-answers-to-one-question`, answered by the derived list.

Recall terms used: "verdict backends fixture plants and dossier leg claims against tests" --terms
"verdict_backends plant undeclared unregistered lander presets policy fixture dossier
claims gate-legs tests feature canary held"

That query did not answer: it was ended at its 550 s bound on node d (PINNED 2026-12-23), so no recall hit
informed this spec. The regrounding step runs it again.
