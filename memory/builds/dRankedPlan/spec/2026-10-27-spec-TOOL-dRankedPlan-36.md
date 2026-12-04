# TOOL-dRankedPlan-36 — a build's first transition is checked against the scenario it pins, and never meets the no-record exit

**Status:** DEFERRED · rev-3 · 2026-10-27 · node a · Tier-2 · base 0689e7fa · streams tooling · order 8 · advances TOOL-dRankedPlan-17

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dRankedPlan-36-deviation-361.md](../build/2026-10-27-build-TOOL-dRankedPlan-36-deviation-361.md) | deviation | — |
| [2026-10-28-build-TOOL-dRankedPlan-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dRankedPlan-1-agent-ledger.md) | log | TOOL-dRankedPlan-1 TOOL-dRankedPlan-2 TOOL-dRankedPlan-3 TOOL-dRankedPlan-4 TOOL-dRankedPlan-5 TOOL-dRankedPlan-6 TOOL-dRankedPlan-7 TOOL-dRankedPlan-8 TOOL-dRankedPlan-9 TOOL-dRankedPlan-10 TOOL-dRankedPlan-11 TOOL-dRankedPlan-12 TOOL-dRankedPlan-13 TOOL-dRankedPlan-14 TOOL-dRankedPlan-15 TOOL-dRankedPlan-16 TOOL-dRankedPlan-19 TOOL-dRankedPlan-20 TOOL-dRankedPlan-21 TOOL-dRankedPlan-22 TOOL-dRankedPlan-23 TOOL-dRankedPlan-24 TOOL-dRankedPlan-25 TOOL-dRankedPlan-26 TOOL-dRankedPlan-27 TOOL-dRankedPlan-28 TOOL-dRankedPlan-29 TOOL-dRankedPlan-30 TOOL-dRankedPlan-31 TOOL-dRankedPlan-32 TOOL-dRankedPlan-33 TOOL-dRankedPlan-34 TOOL-dRankedPlan-35 TOOL-dRankedPlan-37 TOOL-dRankedPlan-38 TOOL-dRankedPlan-39 TOOL-dRankedPlan-40 TOOL-dRankedPlan-41 TOOL-dRankedPlan-42 TOOL-dRankedPlan-43 TOOL-dRankedPlan-44 TOOL-dRankedPlan-45 TOOL-dRankedPlan-46 TOOL-dRankedPlan-47 TOOL-dRankedPlan-48 TOOL-dRankedPlan-49 TOOL-dRankedPlan-50 TOOL-dRankedPlan-51 TOOL-dRankedPlan-52 TOOL-dRankedPlan-53 TOOL-dRankedPlan-54 TOOL-dRankedPlan-55 TOOL-dRankedPlan-56 TOOL-dRankedPlan-57 TOOL-dRankedPlan-58 TOOL-dRankedPlan-59 TOOL-dRankedPlan-60 TOOL-dRankedPlan-61 TOOL-dRankedPlan-62 TOOL-dRankedPlan-63 TOOL-dRankedPlan-64 TOOL-dRankedPlan-65 TOOL-dRankedPlan-66 TOOL-dRankedPlan-67 TOOL-dRankedPlan-68 TOOL-dRankedPlan-69 TOOL-dRankedPlan-70 TOOL-dRankedPlan-71 TOOL-dRankedPlan-72 TOOL-dRankedPlan-73 TOOL-dRankedPlan-74 TOOL-dRankedPlan-75 TOOL-dRankedPlan-76 TOOL-dRankedPlan-77 TOOL-dRankedPlan-78 TOOL-dRankedPlan-79 TOOL-dRankedPlan-80 TOOL-dRankedPlan-81 TOOL-dRankedPlan-82 TOOL-dRankedPlan-83 |
| [2026-10-27-review-TOOL-dRankedPlan-30-spec-audit.md](../reviews/2026-10-27-review-TOOL-dRankedPlan-30-spec-audit.md) | spec-audit | TOOL-dRankedPlan-34 TOOL-dRankedPlan-35 TOOL-dRankedPlan-30 TOOL-dRankedPlan-31 TOOL-dRankedPlan-32 TOOL-dRankedPlan-33 TOOL-dRankedPlan-37 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 19 to 29
(`memory/builds/dRankedPlan/reviews/2026-10-27-review-TOOL-dRankedPlan-19-spec-audit.md`) confirmed
**finding 29 at HIGH**, item **H6**. Finding 5 is the same defect at MEDIUM, item M5, and
`TOOL-dRankedPlan-37` closes it. `TOOL-dRankedPlan-20` S2 makes `check_plan_scenario` exit 2 for a build
with no transition record. `TOOL-dRankedPlan-14` S3 has `derive_step_scenarios` run that check first at
every transition into a step, where "a refusal stops the move". TOOL-dPlacedRequest-21 S7 writes every
build's first record through `write_transition`. Unit 14 S2 lists exit 2 apart from exit 1, so a
builder can read it either way, and a builder who reads it as a refusal leaves no build able to start.
None of unit 20's three plants starts before a first record. The two faces of the finding fix it two
ways, by skipping the check or by pinning on the move, and the report asks for one spelling. This unit
takes finding 5's: on a build's first record, the pin is the move's own `scenario` field, and the check
runs against it. It repairs `TOOL-dRankedPlan-20`, so it sits one order above it.

## 2. Scope (IN)

- **S1** — The pin given. `check_plan_scenario(repo, slug, pin=None)` (`tools/loop/scenario.py`,
  `TOOL-dRankedPlan-14` S2, pinned by `TOOL-dRankedPlan-20` S2) takes an optional pin. When the build
  has no transition record and `pin` is given, the pin is `pin`, and every check of unit 14 S2 runs
  against it as against a recorded pin. Exit 2, `no transition record pins a scenario for <slug>`,
  stays only for a build with no transition record and no pin given. That is `scenario.py plan --build
  <slug> --check` asked of a build that has not moved. Observed by AC2 and AC3.
- **S2** — The first move. As built the seam is `tools/loop/scenario.py#derive_move_scenarios`
  (TOOL-dDeclaredLoop-27), which `tools/loop/loop_transition.py#write_transition` calls for every
  move; `derive_step_scenarios(placed, step, rows)` is a pure reduction that reads no build. A first
  move carries no `scenario` field of its own: where no earlier move holds one, the seam computes
  it by admission over the move's `--fact` values, and the writer refuses `--field scenario=…`,
  exit 2, as a derived field. So when the seam answers a move with no earlier record for the
  build, the admitted scenario it computed is passed as `pin=` to unit 14 S3's check, which runs
  after that admission and before the record is written. That value is the one the claim's first
  record carries (TOOL-dPlacedRequest-21 S7). So the first move is checked against the
  scenario it pins and never meets exit 2. This supersedes row 3 of unit 20 §4 "The reading after this
  unit" for a move being written: the row reads "any · none · the move's own `scenario` · checked
  against it". Observed by AC1 and AC2.
- **S3** — The plants. Two plants join `scenario.py --fixture` (`TOOL-dRankedPlan-14` S4).
  `plan-patch-first` carries `TOOL-dRankedPlan-20`'s `plan-patch` record with no transition record and
  writes the claim's first move into `designing` through `loop_transition.py record`, its `--fact`
  values the ones the admission answers `scenario.patch` for, so the trailer carries
  `scenario=scenario.patch` with no `--field` naming it. `plan-first-mismatch` writes the same move over a plan record whose
  `Scenario` is `scenario.feature` and whose `Scenario reason` is `none`. Observed by AC1, AC2 and AC3.

## 3. Non-goals (OUT)

- A `new` build's first move into `planning` and its own plant (finding 5): `TOOL-dRankedPlan-37`'s
  item, over S2.
- The reading of `none` and the pin for a build that never enters `planning`: `TOOL-dRankedPlan-20` S1
  and S2, unchanged for every recorded build.
- The claim's writing of the first record and its `scenario=` field: dPlacedRequest's, read here.

### Edges

- **consumes-from** `TOOL-dRankedPlan-20` — S2's exit 2 and the `plan-patch` plant's record, the rule S1 narrows and the record S3 reuses; without them there is no exit to bound
- **consumes-from** `TOOL-dRankedPlan-14` — `check_plan_scenario` and S3's call of it inside `derive_step_scenarios`, which S1 widens by a pin and S2 feeds; without them no check runs at a transition
- **consumes-from** external — dDeclaredLoop's `derive_move_scenarios` and `read_transitions` (TOOL-dDeclaredLoop-27 S8, -3 S7); dPlacedRequest's first transition record and its `scenario=` field (TOOL-dPlacedRequest-21 S7)
- **hands-off** `TOOL-dRankedPlan-37` — S2's pin on the first move, over which that unit's item for finding 5 plants a `new` build's first move into `planning`
- **hands-off** `TOOL-dRankedPlan-45` — S2's pin on the first move, whose signature and call site that unit's item for finding 30 spells and whose absent `scenario` field its item for finding 39 refuses; carry S19 of that unit into this unit's pass (spec audit of units 30 to 37)

## 4. Design

### Evidence

- `TOOL-dRankedPlan-20` S2 and its §4 table row 3: "any · none · none · exit 2, `no transition record
  pins a scenario`".
- `TOOL-dRankedPlan-14` S3 and its pseudo-code: `check_plan_scenario(repo, build)  # S2; a refusal stops
  the move`, run first in `derive_step_scenarios`. Its S2 lists "Exit 0 admitted, 1 refused, 2 on an
  unknown build".
- TOOL-dPlacedRequest-21 S7 writes the build's first record, `new` into `planning` and `patch` and
  `repeat` into `designing`, each carrying ` · scenario=<tags>`. TOOL-dDeclaredLoop-27 S8 counts it as a
  transition into a step.

### The two spellings

| Spelling | First move | The plan record checked on the first move |
|---|---|---|
| finding 29's: skip the check, pin the claim's field | admitted | no |
| finding 5's, taken: the move's field is the pin, the check runs | admitted when the record agrees | yes |

Finding 5's spelling satisfies every criterion the skip satisfies, and also refuses a first move whose
plan record re-picks without a reason, which `plan-first-mismatch` observes. So it is the more
feature-rich option by BUILD-METHOD M3's rule, and it leaves no fork open.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `pin` | keyword parameter of `check_plan_scenario` | none |
| `plan-patch-first`, `plan-first-mismatch` | `scenario.py` fixture plants | none |

### Rollout

Live at landing. Every build placed after it moves its first record through the check.

### Files touched (estimate)

- `tools/loop/scenario.py`: S1 to S3

### Alternatives rejected

- **Skip the check on a build's first record.** It admits a first move whose plan record already
  disagrees with the pin, and the disagreement surfaces only at the next boundary.
- **Treat exit 2 as an admission everywhere.** An unknown build would then pass every step boundary,
  which unit 14 S2 lists exit 2 to stop.

## 5. Production-readiness checklist

- security — N/A — a read path; the move's own field is checked, never trusted as a pass.
- perf / scale — one `read_transitions` call, which S2 already makes.
- error / empty / loading states — a build with no record and no pin still exits 2 naming it.
- observability — the `scenario —` line names the source `placement` for the move's own pin.
- risks — a placement whose plan record was hand-edited before the claim is refused at the first move,
  which is the check working on the earliest boundary.
- testing — the two plants and the CLI's no-record answer.
- migration — none.
- user docs — N/A — `help/loop.md`'s sentence from `TOOL-dRankedPlan-20` S4 already says a patch pins on
  its first transition.

## 6. Acceptance criteria

- **AC1** — When `python scenario.py --fixture --plant plan-patch-first` runs, the claim's first move
  through `python loop_transition.py record` exits 0 and its trailer carries `scenario=scenario.patch`.
  Red when: a build's first move is refused or stopped by the no-record exit.
- **AC2** — When the plant `plan-first-mismatch` runs the same first move, it exits 1 printing
  `scenario re-picked without a reason`.
  Red when: the first move skips the scenario check.
- **AC3** — When `scenario.py plan --build tPatch --check` runs in `plan-patch-first` before the
  first move, it exits 2 naming `no transition record`.
  Red when: a build with no record and no pin answers a pin.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

New arm: tools/loop/scenario.py · covers AC1 AC2 AC3 · the `plan-patch-first` and `plan-first-mismatch` plants under `--fixture`, staged by a `derive_step_scenarios` that calls the check with no pin on a first record · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 19 to 29, finding 29 (HIGH,
  item H6; finding 5 is its medium face), repairing `TOOL-dRankedPlan-20`.
- rev-2 · 2026-10-27 · §3 · gains the hands-off edge to `TOOL-dRankedPlan-45`, each the reciprocal of that promoted unit's own edge (spec audit of units 30 to 37, `reviews/2026-10-27-review-TOOL-dRankedPlan-30-spec-audit.md`); no other section moves.
- rev-3 · 2026-12-03 · S2 · S3 · §3 · S2 pins from the admission `derive_move_scenarios` computes for a first move, the landed seam, a first move carrying no `scenario` field of its own; S3's plants set the scenario through `--fact`, the writer refusing `--field scenario=`, by the brief 2026-12-03-prompt-TOOL-dRankedPlan-15-reground-brief and the record 2026-12-03-build-TOOL-dRankedPlan-1-asbuilt-crosscheck, row 54.

## 10. Reuse audit

The seam extended is `TOOL-dRankedPlan-14` S2's `check_plan_scenario`, which gains one optional
parameter, fed by the call unit 14 S3 already makes inside `derive_step_scenarios`. No code exists at
base 0689e7fa, where the loop kit is unbuilt. `python tools/codebase-map/reuse_lookup.py "check a
pending transition against the scenario it pins"` ranked name stems only, so no existing seam fits
beyond the check this unit widens. The recall query returned scout B's row for TOOL-dPlacedRequest-10,
this audit's H6 item and `TOOL-dRankedPlan-20`, and they agree.

Recall terms used: `python tools/memory-recall/query.py "how is the scenario pin checked on a build's first transition record" --terms "check_plan_scenario derive_step_scenarios first transition pin scenario field claim patch designing exit 2"`
