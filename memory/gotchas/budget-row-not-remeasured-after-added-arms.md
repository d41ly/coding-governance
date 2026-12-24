---
name: budget-row-not-remeasured-after-added-arms
description: a suite gains arms and its assertion floor is raised, while its row in the budgets file keeps the reading taken before them, so the margin shrinks unseen until a loaded node cuts the suite as a timeout
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-11-12-review-TOOL-aNimbleMend-1-closing-diff-review-round1#L3, 2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1#L1
---

# A budget row not re-measured after arms were added

## Symptom

A held suite's wall-clock budget is a row of a tracked file, written from one measurement at a
stated margin. A unit adds arms to the suite and raises its assertion floor in the same commit. The
budgets file is not in that unit's write set, so the row still names the earlier reading. Each such
unit spends some of the margin. The first sign is a timeout on a loaded node, reported as the
suite's red, at a commit that changed nothing in the suite.

## Where it bit

aNimbleMend added two end-to-end cases to the `policy fixtures` suite, four fixture repositories
to the commit grader's self-test and nineteen rows to the scratch-guard suite, and left
`tools/run-gates/selftest-budgets.txt` untouched. The `policy fixtures` row was written from a
reading taken before the two cases, which the builders measured at a large part of its margin
(PINNED, 2026-11-12). The closing review's round 1 found it as L3
(`memory/builds/aNimbleMend/reviews/2026-11-12-review-TOOL-aNimbleMend-1-closing-diff-review-round1.md`).

dLinkedLibrary bit it again without adding a plant: its units grew the cases inside the
`ci-census` plant of `tools/memory-tree/adopt_program.py#check_ci_census_plant`, each case a scratch
adopter of its own and one `adopt census` through the record door, while the `adopt program selftest`
row kept the TOOL-dLinkedLibrary-47 reading and the proxies of TOOL-dLinkedLibrary-71 and
TOOL-dLinkedLibrary-72. The leg projected above its ceiling in `tools/gate-legs.json`, and
TOOL-dLinkedLibrary-117 cut the plant and re-read the row.

dFurnishedOrders bit it across many suites at once
(`memory/builds/dFurnishedOrders/reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md`, L1): its units raised floors and left the rows, and the
leg `roles adopter self-test` kept a `ceiling` in `tools/gate-legs.json` below its own budget row, so the runner
would have cut the suite before the price it had been given. A row that moves past its leg's ceiling moves the
ceiling in the same commit.

## The fix

A commit that raises a suite's `FLOOR_ASSERTIONS` re-measures that suite's budget row, or says why
not. The reading is the tool's: time the leg alone by its own argv, rewrite the row from that
reading at the file's stated margin. No hand types a reading. Where the row cannot hold, the added
cases move behind a leg of their own.

Where a case pays a fixed cost that the thing it asserts does not need, cut that cost before moving
the case. TOOL-dLinkedLibrary-117 read each `ci-census` case as a commit over one seed-only adopter,
read by `tools/memory-tree/adopt_program.py#scan_practices` in process and reset to the seed, so a new
case costs about a second rather than a fresh adopter and a door run per record (PINNED, that unit's
spec, "The projection"); the plant's first census still runs the door.

The ceiling is a second figure, kept apart from the budget by design, and `derive-ceilings.py
--write` alone moves none: it distils run records into `tools/run-gates/ceiling-evidence.txt`, and
`--check` compares that file with `tools/gate-legs.json`. Where the leg's reading, never its budget,
leaves the leg's `ceiling` too little headroom under `ceiling-margin.txt`, edit that `ceiling` in
`tools/gate-legs.json` and record the reading with `GOV_NODE=<tag> derive-ceilings.py --write
--observed '<leg>=<seconds>' --how '<direct CLI, base, node>'`, so `--check` holds it; then run
`pass_legs.py --apply` and re-stamp the `last-audit` line of `memory/guides/SESSION-KICKOFF.md`,
which watches the leg manifest (TOOL-dPlacedRequest-99 S5).

## The check, for loop-kit rows

One shape of the class is gated: `run-selftests.sh --check` runs `check_plant_tokens`
(TOOL-dPlacedRequest-99 S5), so every budget row whose leg runs a loop-kit module defining `PLANTS`
carries a `plants=<n>` token equal to that collection's size once the module is imported, the plants
its self-test iterates. A plant added without re-reading the row reds there. The placement row it was
written for had priced about half the plants its leg ran. The `plants=` token counts plants, not the
cases inside one, so a plant whose cases grow is outside it, as the TOOL-dLinkedLibrary-117 instance was.

Elsewhere no machine gate: nothing compares a floor's history with a row's date. This record is the
checklist entry, selected by `gotchas.py --for-paths` for a diff touching the budgets file, and a
reviewer of any diff that raises a floor asks whether the row moved with it.
