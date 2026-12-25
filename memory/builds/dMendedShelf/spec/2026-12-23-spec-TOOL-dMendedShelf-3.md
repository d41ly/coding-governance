# TOOL-dMendedShelf-3 — the check-wiring self-test's red arms re-grounded on the shipped fragments and the receipt resolver

**Status:** CLOSED · rev-3 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-aCarriedStop-5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-3-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-3-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dMendedShelf-3-deviation-12.md](../build/2026-12-23-build-TOOL-dMendedShelf-3-deviation-12.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-3-deviation-13.md](../build/2026-12-23-build-TOOL-dMendedShelf-3-deviation-13.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-3-deviation-14.md](../build/2026-12-23-build-TOOL-dMendedShelf-3-deviation-14.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-3-widen-5.md](../build/2026-12-23-build-TOOL-dMendedShelf-3-widen-5.md) | widen | — |
| [2026-12-23-build-TOOL-dMendedShelf-3-widen-6.md](../build/2026-12-23-build-TOOL-dMendedShelf-3-widen-6.md) | widen | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-3-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-3-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-3-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-3-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-3-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-3-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-3-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-3-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-3-revision.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-3-revision.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The check-wiring self-test reds 24 of its 292 arms on held run 51049694464 at `dcfa9270`, and every
cause read so far is in the suite or the checker, not the runner. This unit makes each own-code arm
pass for the reason its label states, and records each runner-environment arm in its acceptance
ledger, so the suite grades `tools/check-wiring.sh` again.

## 2. Scope (IN)

- **S1** — The AC7 fixture block creates the kit directory before it copies `settings-merge.py` into
  it. Today it runs `cp "$SMERGE" ${KP}settings-merge.py` before `seed_runtime_kit` makes any
  directory (`tools/check-wiring.test.sh@2a29cd79:536`), and the held log prints `cp: cannot create
  regular file 'tools/settings-merge.py'`. Observed by AC1.
- **S2** — The BP12 arm's lifted `matchers_of` runs with the function it now calls.
  `tools/check-wiring.sh#resolve_pack_table` is called from that body since `TOOL-dWellOiledMachine-993`,
  and the arm lifts `matchers_of` alone, so the held log prints `resolve_pack_table: command not found`.
  Observed by AC2.
- **S3** — Each other failing arm is classed own-code or runner-environment by §8 F1's probe, run
  first in the pass, and its class is recorded in the unit's acceptance ledger before any fix. Each
  arm the ledger classes own-code is fixed where F1 finds it: in the suite where the arm's fixture is
  stale, in `tools/check-wiring.sh` where the checker misreads. §4's table names the arms. Observed by
  AC3.
- **S4** — Every arm the ledger classes runner-environment, and every red this unit leaves, carries in
  the ledger the held log line and the local observation. Observed by AC4.

## 3. Non-goals (OUT)

- Rewriting an arm's assertion to agree with a defect. An arm's expectation moves only where a
  recorded unit changed the behaviour it pins on purpose, and the fix names that unit.
- `tools/unattended/`, `tools/runtime/` and the loop kit, which sibling builds own. Where an arm's
  red is a defect there, this unit names it and leaves it.
- The suite's runtime and its budget row in `tools/run-gates/selftest-budgets.txt`.

### Edges

- **hands-off** external — a red F1 classes as a defect in a kit a sibling build owns, filed as an ask
  against that build.

## 4. Design

### The failing arms

Read from `gh run view 51049694464 --log-failed` on 2026-12-23. The families are this spec's reading
of the log; F1's probe confirms or moves each one before any fix, and the unit's acceptance ledger,
not this table, records each arm's class. An UNVERIFIED cause below is a reading, and the design holds
whichever class the probe gives it.

| Family | Arms | Cause read from the log |
|---|---|---|
| A | AC7, AC7b twice, AC7d's flag-removed half | S1's missing directory |
| B | BP12 AC7 twice | S2's lifted body |
| C | AC13d, RQ12 AC3 twice, RQ5 AC8, BP2 AC6 | UNVERIFIED: matcher arms over the fragment table |
| D | AC8 twice, AC14 `{kit}` expansion, AC14 both merged, AC14 writer merged | UNVERIFIED: recall and card fragment resolution |
| E | prefix: the spawn guard's remedy names the install prefix's merger | UNVERIFIED |
| F | U19 S5 three times | UNVERIFIED: `resolve_receipt_path` and `resolve_kit_dir` disagree at three layouts |
| G | BR92 AC17's ok half | UNVERIFIED |
| H | DW69 AC2, AC3, AC4 | UNVERIFIED: worktree-config moves under `--session` |

### The fixes known before the probe

S1 makes the AC7 block's kit directory in its own `mkdir -p` before the copy, as the AC13 block does
on line 631 (`tools/check-wiring.test.sh@2a29cd79:631`), whose line 632 is the copy itself. S2 lifts `resolve_pack_table` beside
`matchers_of` into the same `eval`, the way `tools/settings-merge.py` builds its own lift, which
stubs `resolve_pack_table` before the lifted body (`tools/settings-merge.py#check_render_arms`, at
`tools/settings-merge.py@e16aab2a:1302`).

### Files touched (estimate)

- `tools/check-wiring.test.sh` — S1, S2 and each arm the ledger classes as a stale fixture
- `tools/check-wiring.sh` — an arm the ledger classes as a checker defect, with its kit's version
  constant as the kit epoch leg asks; untouched if the ledger classes none so
- `help/runtime.md` — one paragraph naming the two lines `tools/check-wiring.sh#check_fragments`
  prints for a fragment its keys could not be read from, since the checker fix behind BP2 AC6 and
  the prefix remedy arm prints a new `was not read` line where no merger runs
- `memory/map/generated/symbols.json` — re-rendered by `gen_map.py --write` for the
  `tools/check-wiring.test.sh#check_unarmed_only` function the suite gains, which the map freshness
  leg reds STALE without
- `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-3-1-acceptance-ledger.md` —
  the unit's acceptance ledger: each arm of families C to H with its class, and each
  runner-environment arm with its held log line and local observation, the record S3, S4, AC3 and
  AC4 read

## 5. Production-readiness checklist

- security — N/A: no write path or surface moves; the suite's fixtures stay under its scratch.
- perf / scale — N/A: no arm is added that runs a new process per call.
- error / empty / loading states — a fixture block that cannot build its tree reds naming the block,
  as today.
- observability — each arm's label is unchanged, so the held log names the same arms.
- risks — a checker fix moves `--check` output an adopter's SessionStart reads; any such fix names
  its arm and the recorded unit whose behaviour it restores.
- testing — AC1 to AC3 run each family's block alone against BASE and the tip.
- migration — N/A: no stored shape moves.
- user docs — N/A unless a checker fix changes a printed line; then `tools/check-wiring.sh`'s header
  and the page it names move with it.

## 6. Acceptance criteria

- **AC1** — When the AC7 block of the check-wiring suite runs alone under a probe that sources
  its helpers, it prints `ok` for AC7, both AC7b arms and AC7d's flag-removed arm, and prints no
  `cp: cannot create` line. At BASE it prints `FAIL` for each.
  Red when: the copy still runs before any directory exists.
  fixture: the suite's own `newrepo` helper, run from the probe.
- **AC2** — When the BP12 block runs alone under the same probe, both BP12 AC7 arms print `ok` and no
  `resolve_pack_table: command not found` line prints. At BASE both print `FAIL`.
  Red when: the lift still carries `matchers_of` without the function it calls.
- **AC3** — When the unit's acceptance ledger is read, it names every arm of families C to H with one
  class; and when each family C to H block runs alone, every arm the ledger classes own-code prints
  `ok`, and printed `FAIL` at BASE first. The criterion holds whether the ledger classes all, some
  or none of the arms own-code.
  Red when: an arm of C to H has no class in the ledger, or an own-code arm passes only because its
  assertion was loosened to the defect.
- **AC4** — When `grep -n "runner-environment"
  memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-3-1-acceptance-ledger.md` runs
  after the unit, each arm the ledger classes runner-environment, and each arm still red, has one line
  naming its held log line and its local observation. An empty match holds only when the ledger
  classes no arm runner-environment and no arm is left red.
  Red when: a red arm is left with no class, or is classed environment with no local observation.

## 7. Gates

`check-wiring self-test` · `straggler-guard arms` · `transition-audit arms` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)` · `recall floor` · `recall floor arms`

New arm: tools/check-wiring.test.sh · covers AC1 AC2 AC3 · the BASE suite and checker, under which each listed arm prints FAIL · none

## 8. Open questions

- **FACT-QUESTION · F1** — For each arm of families C to H, is its red own-code in the suite, own-code
  in `tools/check-wiring.sh`, or runner-environment?
  - Probe: run the arm's block alone at BASE on this node, under the probe AC1 uses, and read its
    `FAIL` line and the evidence lines it prints beside the held log's.
  - Decides: a block red here for the held log's reason is own-code, located at the first line whose
    output differs from the arm's expectation; a block green here and red on the runner is
    runner-environment, its differing input named.
  - Liveness: the probe can print `ok` for an arm the held log reds, and does for families A and B once
    S1 and S2 land, so it can return a negative.
  - Recommendation: run it first in the pass and record each arm's class in the unit's acceptance
    ledger before any fix.
  - RESOLVED (agent, 2026-12-23, delegated): (a), as recommended. The builder runs the probe first
    in the pass, at BASE, and records each arm's class in the unit's acceptance ledger before any
    fix; the probe is the only source of the class, so the pass yields the answer and the spec holds
    for either class.
    options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §1 §2 S3 S4 · §4 the failing arms, Files touched · §6 AC3 AC4 · §7 · §8 F1 · F1
  resolved by `2026-12-23-prompt-TOOL-dMendedShelf-3-revision`: the probe runs first in the pass and
  each arm's class goes to the unit's acceptance ledger, which S3, S4, AC3 and AC4 now read and Files
  touched now names, so §7 carries the two recall floor legs that path's guard trips. No status and no criterion's label or number changes.
- rev-3 · 2026-12-23 · §4 The fixes known before the probe · §4 Files touched · folds
  `2026-12-23-build-TOOL-dMendedShelf-3-deviation-12`, `2026-12-23-build-TOOL-dMendedShelf-3-deviation-13`
  and `2026-12-23-build-TOOL-dMendedShelf-3-deviation-14`; S1's fix cites the AC13 block's `mkdir -p`
  on line 631, and Files touched gains `help/runtime.md` and `memory/map/generated/symbols.json`. No
  status and no criterion's label or number changes.

## 10. Reuse audit

No existing seam fits beyond the suite's own helpers: `newrepo`, `seed_runtime_kit` and the lift
shape `tools/settings-merge.py` already uses for `resolve_pack_table`. No reuse scout record exists
for this build, and the recall probe returned only the held-red ask filings, which is the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
