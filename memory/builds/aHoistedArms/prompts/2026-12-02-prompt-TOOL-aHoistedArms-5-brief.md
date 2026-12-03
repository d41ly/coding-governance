# Brief — aHoistedArms: close the driver-population gaps main grew since 2026-11-17

**Serves:** research TOOL-aHoistedArms-5
**Caused-by:** TOOL-aHoistedArms-5

## The prompt

> Fix the gaps first

## The brief

### Goal
TOOL-aHoistedArms-1's static leg, `tools/unattended/check-driver-populations.sh`, exits 0 against main's driver as
merged at b87a784d3, so aHoistedArms can land without putting a red leg on main's declarations bar.

### Items
1. A row in `PARITY_ROWS` of `tools/unattended/unattended.test.sh` for each of the 12 verbs the checker names:
   `--trigger --recommend --fix-pass --exhausted --register --mail --card-ref --request --request-draw --entry-claim
   --request-consent --feed`, each row in the table's existing grammar and true to the driver's usage line.
2. Each of the 10 free-text verbs the checker names added to `_rf_matrix` with its `run_hostile_verb` case and its
   post-run assertion, or, where no hostile form can reach a written byte, an `_rf_exempt` row naming the check that
   refuses it first: `--card-ref --entry-claim --feed --fix-pass --mail --recommend --register --request
   --request-draw --trigger`.
3. The suite's floors (`FLOOR_ASSERTIONS`, the `FLOOR_SHARD_<n>` it touches) raised by the assertions added, counted
   off the diff's lines.

### Acceptance
`bash tools/unattended/check-driver-populations.sh` exits 0 on the unit's commit; each new row and case is seen RED by
removing it once (a direct check of the checker, not a suite run).

### Gates
The pre-commit hook; the `driver populations` leg. The driver suite is a slow suite: its run is warned owed and starts
only on the owner's typed opt-in.

### Non-goals
No change to `tools/unattended/unattended.sh` or to the checker. No build of TOOL-aHoistedArms-4. No driver suite run.

### Limitations
A hostile case must assert on what the verb writes, as the existing cases do; a case that asserts nothing is not one.
A verb whose usage line is wrong is reported, not fixed here.

### Reuse
The existing `PARITY_ROWS` table and the `run_hostile_verb` / `_rf_exempt` seam at tools/unattended/unattended.test.sh@38d29292:4713; the
`record-round` and `wake` cases TOOL-aHoistedArms-1 added are the model.

## Drawn from the session

> aHoistedArms' leg is red on main's driver: land it held, or fix the gaps first?
— agent, 2026-12-02

## Owner confirmation

Asked: aHoistedArms' leg is red on main's driver: land it held, or fix the gaps first?
Answer: Fix the gaps first
