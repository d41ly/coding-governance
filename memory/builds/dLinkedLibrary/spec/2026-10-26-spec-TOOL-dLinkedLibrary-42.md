# TOOL-dLinkedLibrary-42 — `MAP_CLI` pointed at the house index, a CLI that exists whichever way the map replay goes

**Status:** CLOSED · rev-4 · 2026-12-13 · node d · Tier-2 · base 5fede642 · streams tooling · order 25 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-42-deviation-421.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-42-deviation-421.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-42-deviation-422.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-42-deviation-422.md) | deviation | — |
| [2026-12-13-build-TOOL-dLinkedLibrary-42-acceptance-ledger.md](../build/2026-12-13-build-TOOL-dLinkedLibrary-42-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-42-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-42-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-42-build-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-build-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 8 at HIGH**, report item **R6**: `TOOL-dLinkedLibrary-3` pointed `MAP_CLI` and its upgrade
step at `tools/memory-tree/gov_map.py`, a file TOOL-dTotalRecall-14 builds only on a `win` verdict, so on
`lose` `reuse-probed` takes its announced skip for ever and the step's witness passes while `MAP_CLI`
names nothing.

Unit 3's pass (`b4199ec1c`) wrote `tools/codebase-map/house_index.py` as the value instead, so rev-3's
S1, S3 and S4 hold (section 4, Evidence). One half stays open: the step's witness still never checks
that `house_index.py` exists where `MAP_CLI` names it, which its own docstring hands to this unit
(`tools/govkit/steps/retire_reuse_lookup.py`, its `WHAT IT DOES NOT CHECK` line). This unit builds that
check, so the unit is narrowed rather than closed (F3).

## 2. Scope (IN)

- **S2** — The witness. `tools/govkit/steps/retire_reuse_lookup.py#cmd_witness` keeps its two
  conditions, read through `tools/govkit/steps/retire_reuse_lookup.py#derive_paths`, and adds a third:
  each `MAP_CLI` value in the target's `.unattended.conf` whose last path segment is `house_index.py`
  names a file under the target, resolved through `tools/govkit/upgrade_steps.py#check_contained`.
  Where one does not, `witness` prints that value and exits 1. A blank `MAP_CLI`, a value naming any
  other file, and a target with no `.unattended.conf` add no condition (F3). The line match reuses
  `tools/govkit/steps/retire_reuse_lookup.py#MAP_CLI_LINE`; `up` and `down` are unchanged. Observed by AC2.
- **S5** — The docstring. The module docstring's WITNESS sentence states the third condition, and its
  `WHAT IT DOES NOT CHECK` line no longer names this unit. Observed by AC5.

## 3. Non-goals (OUT)

- `up`'s re-point, the conf, the example conf, the README and unit 3's ledger: held at `b4199ec1c`.
- `reuse-probed` and the stale-dossier reader in `tools/unattended/unattended.sh`: each already tests
  `-f` on `MAP_CLI` and announces its skip.
- Keying the witness on the before-image's `MAP_CLI`: `TOOL-dLinkedLibrary-57`'s.
- A target whose `.unattended.conf` the before-image recorded absent: `TOOL-dLinkedLibrary-58`'s.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-3` — `MAP_CLI` and `retire_reuse_lookup.py`, whose value and `up` step S1 and S2 re-point (id 8)
- **consumes-from** `TOOL-dLinkedLibrary-2` — `house_index.py`, the codebase-map CLI built at order 23 under either replay verdict, which `MAP_CLI` names from this unit on (id 8)
- **hands-off** `TOOL-dLinkedLibrary-57` — S2's `witness`, which unit 57 keys on the before-image's `MAP_CLI` (id 4 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-58` — S2's `witness`, whose absent-file case unit 58 states for a target with no `.unattended.conf` (id 29 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

What unit 3's pass already built, each DERIVED at `1795274d6` by the command named:

| Rev-3 item | Holds | Made by | Observed by |
|---|---|---|---|
| S1, AC1 — the conf | `.unattended.conf`'s `MAP_CLI` names `tools/codebase-map/house_index.py`, which `git ls-files` lists | `b4199ec1c` | `git grep -n MAP_CLI -- .unattended.conf` |
| S1 — example conf, README | `tools/unattended/.unattended.conf.example` declares `MAP_CLI=""` under a comment naming `<prefix>/codebase-map/house_index.py`; `tools/unattended/README.md` "Why `RECALL_CLI` and `MAP_CLI` are declarations" names the house index. Blank stays the default (map not adopted), so the example half owes nothing | `b4199ec1c` | `git grep -n "MAP_CLI\|house_index" -- tools/unattended/.unattended.conf.example tools/unattended/README.md` |
| S3, AC3 — no `gov_map` spelling | no hit | `b4199ec1c` | `git grep -n gov_map -- .unattended.conf tools/unattended/.unattended.conf.example tools/unattended/README.md tools/govkit/steps` |
| S2 `up` half | `tools/govkit/steps/retire_reuse_lookup.py#render_conf` re-points a lookup `MAP_CLI` at `house_index.py` | `b4199ec1c` | reading `tools/govkit/steps/retire_reuse_lookup.py#HOUSE_INDEX` |
| S4, AC4 — unit 3's ledger | `memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-3-acceptance-ledger.md` answers AC4 with the `house_index.py` value and AC7 with the re-point at `house_index.py`; with no `gov_map.py` certified, no AMENDED answer is owed | `b4199ec1c` | `grep -n "AC4\|AC7"` over that ledger |

The open half:

- `tools/govkit/steps/retire_reuse_lookup.py#cmd_witness` exits 0 when
  `tools/govkit/steps/retire_reuse_lookup.py#derive_paths` returns nothing: no lookup file held and no
  `MAP_CLI` naming the lookup. It never reads a `house_index.py` value.
- `tools/govkit/upgrade_steps.py#run_step_walk` runs a step's witness before its `up` (exit 0 skips
  it) and again after. `tools/govkit/govkit.py#cmd_update` walks the steps after its write loop
  (`tools/govkit/govkit.py@ad5cb225:12451`), so a kit's new `house_index.py` lands before the witness
  reads it.

### Files touched (estimate)

- `tools/govkit/steps/retire_reuse_lookup.py`: S2, S5

### Alternatives rejected

- **`gov_code.py`.** It exists under both verdicts but sits in the memory-tree kit, every adopter's core,
  so `MAP_CLI` would declare the map adopted where the map is not installed.
- **S3 and S6 gated on the verdict record, with a deviation on `lose`.** It keeps `MAP_CLI` pointing at
  nothing on `lose` and leaves the skip the finding names.
- **Rev-3's witness, 0 only when `house_index.py` exists and `MAP_CLI` names it.** It reds every target
  with a blank `MAP_CLI` or no conf (F3).

## 5. Production-readiness checklist

- security — a read-only check; the value resolves through `check_contained`, which refuses a path
  leaving the target.
- perf / scale — one conf read, one stat per value.
- error / empty / loading states — a blank `MAP_CLI` or a missing conf adds no condition; an
  unreadable conf refuses with exit 1, as every phase does today.
- observability — the witness prints the value that names no file.
- risks — an adopter whose `MAP_CLI` names `house_index.py` with the codebase-map kit absent gets a
  walk stopped at this step on each update, naming the value; blanking `MAP_CLI` clears it, and the
  driver would have skipped `reuse-probed` for that adopter anyway.
- testing — AC2 by the step's scratch target, AC5 by grep.
- migration — none: the step's `up` is unchanged.
- user docs — none under `help/`: `help/reuse.md` (`TOOL-dLinkedLibrary-3` S9) names the scout, not the
  step's witness.

## 6. Acceptance criteria

- **AC2** — When `python tools/govkit/steps/retire_reuse_lookup.py witness <target>` runs over scratch
  targets under `%TEMP%/rl` holding no lookup file: with `.unattended.conf`'s `MAP_CLI` naming
  `tools/codebase-map/house_index.py` and no file there, it exits 1 naming that value; with
  the file added, it exits 0; with `MAP_CLI=""`, and with no `.unattended.conf`, it exits 0. After `up`
  over a target holding both lookup files, `house_index.py` beside them and `MAP_CLI` naming the lookup,
  it exits 0.
  Red when: the witness passes over a `MAP_CLI` that names nothing.
- **AC5** — When `grep -n "WHAT IT DOES NOT CHECK" tools/govkit/steps/retire_reuse_lookup.py` runs, its
  line does not name `TOOL-dLinkedLibrary-42`.
  Red when: the docstring still hands the check to this unit.

## 7. Gates

`govkit acceptance matrix` · `govkit selftest` · `govkit refusal join` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 3 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Which file does `MAP_CLI` name?** Options: (a) `house_index.py`; (b) `gov_code.py`; (c) keep
  `gov_map.py` and gate on the verdict. (c) leaves the skip on `lose` (veto 1 against unit 3's S4); (b)
  declares the map adopted wherever the core is (veto 1 against S3's "the declaration that the map is
  adopted"). RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the one survivor. widens: none · relaxes: none
- **F3 — Does the witness gap still owe a pass, and which targets does its check read?** Options:
  (a) narrow to the witness, checking only a `MAP_CLI` naming `house_index.py`; (b) rev-3's witness,
  demanding that `MAP_CLI` names an existing `house_index.py` on every target; (c) close the unit,
  leaving the docstring's gap. (c) keeps the finding's "witness passes while `MAP_CLI` names nothing";
  (b) reds a blank-`MAP_CLI` or confless target on every update, the faults units 57 and 58 name.
  RESOLVED (agent, 2026-12-13, delegated): options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 8
  (HIGH, item R6).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-57, TOOL-dLinkedLibrary-58, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, whose guard `tools/unattended/.unattended.conf.example` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-13 · section 1 · section 2 · section 3 · section 4 · section 5 · section 6 · section 7 ·
  section 8 F3 · section 10 · by the brief 2026-12-13-prompt-TOOL-dLinkedLibrary-42-rev4-brief, B1:
  S1, S3, S4 and AC1, AC3, AC4 DERIVED held at `b4199ec1c` and moved to section 4; B2: S2 and AC2
  restated against `tools/govkit/steps/retire_reuse_lookup.py#cmd_witness`, S5 and AC5 added; the leg
  line drops `driver populations`, the example conf no longer touched; not closed (F3); Edges
  unmoved, no mirror.

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-3`'s step: its witness, its `MAP_CLI_LINE` match and
`tools/govkit/upgrade_steps.py#check_contained`, so nothing new is minted.
`python tools/codebase-map/reuse_lookup.py "find which kit directory an installed file lives in"` ranked
`resolve_kit_dir`, `kit_rel` and `kit_dir`; `MAP_CLI` is a repo-relative declaration the driver tests
with `-f`, so none of them is the seam here, and no existing seam fits beyond the step's own reader.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
