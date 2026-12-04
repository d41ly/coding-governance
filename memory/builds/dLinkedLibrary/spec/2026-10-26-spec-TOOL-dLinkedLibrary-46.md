# TOOL-dLinkedLibrary-46 — the `code record selftest` leg, which runs the code reader's, the enrichment's and the ctags pack's selftests the arm lines claimed

**Status:** DEFERRED · rev-4 · 2026-10-28 · node d · Tier-2 · base 5fede642 · streams tooling · order 19 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-46-deviation-461.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-46-deviation-461.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-46-deviation-462.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-46-deviation-462.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 49 at HIGH**, report item **R10**. No other id shares the item.

The New arm lines of `TOOL-dLinkedLibrary-14`, `-15` and `-21` say `gov_code.py --selftest`,
`code_enrich.py --selftest` and `code_ctags.py`'s plants run under the `code record` leg beside
`code_record.py --selftest`. That leg (TOOL-dTotalRecall-8 S13), a `[[gate_leg]]` of
`tools/playbook/kit.toml`, runs `python3 {prefix}/playbook/code_record.py --check`. The record's own
`--selftest` is on the bar, as the last command of `tools/playbook/adopt-playbook.sh`, which the
`playbook render selftest` leg runs, but it calls none of the three modules, and none of the three
specs touches `code_record.py` or the leg manifest. So their criteria are recorded as re-observed by a
leg that never invokes them, and a regression in any of the three modules passes every bar.

This unit makes one bar-run call reach them: by default the one leg that runs them, through the leg
factory, with its meta rows, and §8 F3 asks whether the landed `playbook render selftest` call carries
them instead. It repairs units
14, 15 and 21, and builds one step after the last of them, `TOOL-dLinkedLibrary-15` (order 19).

## 2. Scope (IN)

- **S1** — The aggregate. `code_record.py --selftest` (`tools/playbook/code_record.py`,
  TOOL-dTotalRecall-8) runs its own plants, then `gov_code.py --selftest`, `code_enrich.py --selftest`
  and `code_ctags.py --selftest` as subprocesses, each from the kit TOOL-dLinkedLibrary-14 §8 F3,
  TOOL-dLinkedLibrary-15 §8 F4 and TOOL-dLinkedLibrary-21 §8 F3 home it in, prints one line per module, `code selftest —
  <module> · exit <n>`, and exits 1 when any module exits non-zero, naming it, or 2 when a module file is
  absent, naming it. Observed by AC1 and AC2.
- **S2** — The leg. `python tools/run-gates/leg_factory.py new` (TOOL-dWitnessedBar-11 S3) appends one
  `[[gate_leg]]` declaration to `tools/playbook/kit.toml`, the descriptor that holds `code_record.py`
  and its `code record` leg: name `code record selftest`, argv `python
  {prefix}/playbook/code_record.py --selftest`, guard `{prefix}/lib/` and `{prefix}/playbook/`, chunk
  `selftests`, subject `kit`, the `ceiling`, `tag` and `purpose` the factory's gate requires, and
  `enforces = ["practice.verify"]`, the tag TOOL-dWitnessedBar-51 S12 gives a self-test leg: this unit
  carries no clause (`**Derived:**`), so step 1 of TOOL-dWitnessedBar-11's enforces rule reaches nothing,
  and PLAY-dOrderedCharter-7 S3's meta-check reds a leg with no `enforces`, its pending list taking no row
  after its pass. The factory renders it into `tools/gate-legs.json`. S2 and S3 stand unless §8 F3
  takes its (a). Observed by AC3.
- **S3** — Its meta rows, the set `memory/gotchas/a-new-leg-trips-a-growing-set-of-meta-gates.md`
  records: a `tools/govkit/subject-pins.tsv` row, a `tools/run-gates/selftest-budgets.txt` row, a
  `tools/run-gates/ceiling-evidence.txt` row measured at the pass, a `WHOLE_RUN` entry in
  `tools/run-gates/foreign-prefix.gov.test.sh` with its reason, the leg's name in the `gate-legs` claim of
  `memory/map/features/memory-tree-hygiene.md`, and the map's generated artifacts re-rendered by
  `gen_map.py`. Observed by AC4.
- **S4** — The arm lines read true. This unit's New arm line covers the three modules' plants under the
  leg; the main loop's close observation of the New arm lines of units 14, 15 and 21 runs this leg, and
  each of those units' acceptance ledgers names it. Observed by AC5.

## 3. Non-goals (OUT)

- The `code record` leg and its `--check`: TOOL-dTotalRecall-8's, unchanged.
- The modules' plants: each unit's own; this unit runs them.
- A leg per module: §4 "Alternatives rejected".

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-14` — `gov_code.py --selftest`, the plants S1 runs (id 49)
- **consumes-from** `TOOL-dLinkedLibrary-15` — `code_enrich.py --selftest`, the plants S1 runs (id 49)
- **consumes-from** `TOOL-dLinkedLibrary-21` — `code_ctags.py --selftest`, the plants S1 runs (id 49)
- **consumes-from** external — TOOL-dTotalRecall-8's `code_record.py`, landed as `tools/playbook/code_record.py` with its `--selftest` run by `tools/playbook/adopt-playbook.sh`, and TOOL-dWitnessedBar-11's `leg_factory.py new`, built before this build run
- **hands-off** `TOOL-dLinkedLibrary-64` — the `code record selftest` declaration and the re-rendered map, which unit 64 re-guards, re-spells and completes with `CARDS.md` (ids 31, 15, 22 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- TOOL-dTotalRecall-8 S13 landed the leg `code record` on `tools/playbook/kit.toml` with argv
  `python3 {prefix}/playbook/code_record.py --check`; no dTotalRecall unit adds a leg named `code record
  selftest` (`git grep -l "code record selftest" -- memory/builds/dTotalRecall/spec` finds none), and
  the record's `--selftest` runs as `tools/playbook/adopt-playbook.sh`'s last command under the
  `playbook render selftest` leg (record `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`,
  row 31).
- The three arm lines: `TOOL-dLinkedLibrary-14` §7 at its rev-2 (its rev-3 names this unit's leg),
  `-15` §7 and `-21` §7.
- The precedent leg `gotchas selftest` carries rows in `tools/gate-legs.json:518`,
  `tools/govkit/subject-pins.tsv:44`, `tools/run-gates/selftest-budgets.txt:65`,
  `tools/run-gates/ceiling-evidence.txt:56` and `tools/run-gates/foreign-prefix.gov.test.sh:130`.

### Files touched (estimate)

- `tools/playbook/code_record.py`: S1
- `tools/playbook/kit.toml`: S2's declaration
- `tools/gate-legs.json`: rendered by the factory
- `tools/govkit/subject-pins.tsv`, `tools/run-gates/selftest-budgets.txt`, `tools/run-gates/ceiling-evidence.txt`, `tools/run-gates/foreign-prefix.gov.test.sh`: S3
- `memory/map/features/memory-tree-hygiene.md`: S3's claim
- `memory/map/generated/MAP.md`, `memory/map/generated/inventories.json`: re-rendered

### Alternatives rejected

- **One leg per module.** Three legs cost three sets of meta rows for one population of plants that
  share a kit and a ceiling; the aggregate names the failing module, which is what a per-module leg
  would add.
- **Folding the selftests into `code_record.py --check`.** The check grades the tree; mixing plants into
  it makes a fixture failure read as a stale record.

## 5. Production-readiness checklist

- security — a leg runs the kit's own selftests in scratch trees; no new write path into the repo.
- perf / scale — the sum of four selftests; the ceiling is measured at the pass and recorded.
- error / empty / loading states — an absent module exits 2 naming it, never a green aggregate.
- observability — one line per module and its exit.
- risks — a slow ctags plant raises the leg's time; the budget row names the measurement.
- testing — AC1 to AC5.
- migration — none.
- user docs — none under `help/`.

## 6. Acceptance criteria

- **AC1** — When `python code_record.py --selftest` runs at this pass's tip, it prints one `code selftest`
  line for each of its own plants, `gov_code.py`, `code_enrich.py` and `code_ctags.py`, each `exit 0`, and
  exits 0.
  Red when: a module's selftest is not run.
- **AC2** — When `gov_code.py`'s `callers` is staged to read `mention` edges as `calls` in a scratch copy,
  `python code_record.py --selftest` exits 1 naming `gov_code.py`; with `code_enrich.py` absent from the
  copy it exits 2 naming it.
  Red when: a broken module passes the aggregate, or a missing one reads green.
- **AC3** — When `python leg_factory.py --list` runs in `tools/run-gates`, it lists `code record selftest`
  declared in `tools/playbook/kit.toml`, `grep -n "code record selftest" tools/gate-legs.json`
  prints the rendered row, and a probe reading `tools/gate-legs.json` finds that row's `enforces`
  holding `practice.verify`.
  Red when: the leg is hand-written into the manifest, absent, or carries no `enforces`.
- **AC4** — When `grep -c "code record selftest" tools/govkit/subject-pins.tsv tools/run-gates/selftest-budgets.txt tools/run-gates/ceiling-evidence.txt tools/run-gates/foreign-prefix.gov.test.sh memory/map/features/memory-tree-hygiene.md`
  runs, each file prints 1 or more.
  Red when: a meta row the leg owes is missing.
- **AC5** — When `grep -n "code record selftest"` runs over the acceptance ledgers of units 14, 15 and 21,
  each names it as the leg its arm runs under.
  Red when: a ledger names the `code record` leg as running a selftest.
  fixture: those ledgers under `memory/builds/dLinkedLibrary/build/`, written at their passes.

## 7. Gates

`policy fixtures` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `recall floor` · `recall floor arms` · `govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `foreign-prefix parity (every self-test at three prefixes)` · `every held leg is budgeted, every budget row resolves` · `codebase-map coverage + freshness` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

The leg S2 adds is not on the line above: the leg join resolves names against the manifest at base,
where it does not exist yet.

New arm: tools/playbook/code_record.py --selftest (the `code record selftest` leg) · covers AC1 AC2 · the aggregate over the four modules, the failing case staged by a broken `gov_code.py` plant and an absent `code_enrich.py` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits a clause
  each repaired unit carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung
  3, the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Where does a promotion that repairs three units sit?** Options: (a) one step after the last of
  them in order, `TOOL-dLinkedLibrary-15` at 18; (b) one step after `TOOL-dLinkedLibrary-14`, the report's
  reference, at 18, tied with unit 15. (b) runs before `code_enrich.py` exists, so S1 cannot pass (veto
  1). RESOLVED (agent, 2026-10-26, delegated): (a), order 19. widens: none · relaxes: none
- **F3 — A new leg, or the landed `playbook render selftest` call?** The goal's premise was that no
  leg runs `code_record.py --selftest`. One does: `tools/playbook/adopt-playbook.sh` ends with it, and
  the `playbook render selftest` leg runs that script (record
  `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 31). The three modules still run
  under no leg. Options: (a) no new leg: S1's aggregate rides the landed call, S2 and S3 are not built,
  the New arm line names `playbook render selftest`, AC3 reads that leg's argv in `tools/gate-legs.json`
  and AC4 its existing meta rows; (b) the new `code record selftest` leg as S2 and S3 spell it, on
  `tools/playbook/kit.toml`, the record's own plants then running twice per bar run, once in each leg;
  (c) a new leg running the three modules' selftests alone, the record's plants left to
  `playbook render selftest`. Recommendation: (a): one bar run per plant, no meta rows, and the arm
  lines of units 14, 15 and 21 name a leg that exists today; the aggregate's time then counts against
  `playbook render selftest`'s ceiling, re-measured at the pass. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 49
  (HIGH, item R10).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-10-28 · §2 S2 · §4 Evidence · §6 AC3 · re-grounded by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 76: the leg's `enforces` is named,
  `["practice.verify"]`, and AC3 reads it from `tools/gate-legs.json`.
- rev-4 · 2026-12-03 · §1 · §2 S1, S2 · §3 Edges · §4 Evidence, Files touched · §6 AC3 · §7 New arm · §8 F3 added, open · the goal's premise is restated: the `code record` leg is the playbook-render kit's, and `code_record.py --selftest` already runs under `playbook render selftest` through `adopt-playbook.sh`; S1's and S2's paths are re-pointed at `tools/playbook/`, and whether the aggregate hangs on that landed call or on a new leg is the open fork F3, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 31.

## 10. Reuse audit

The seams extended are TOOL-dWitnessedBar-11's leg factory, through which the leg is declared rather
than hand-written, and the precedent leg `gotchas selftest`'s meta rows, which S3 follows row for row.
`python tools/codebase-map/reuse_lookup.py "classify a child process exit as failure versus error with a
timeout"` ranked `MapError`, `classify` and two error classes, none a selftest aggregate, so no existing
seam fits the aggregate and S1 adds it to `code_record.py`.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
