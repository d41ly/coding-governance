**Serves:** research TOOL-dSettledFork-2
**Caused-by:** TOOL-dSettledFork-2

# Fold — TOOL-dSettledFork-2: 4 deviation record(s) into its spec

## The brief

### Goal
FOLD: fold this unit's deviation records into its spec, memory/builds/dSettledFork/spec/2026-12-20-spec-TOOL-dSettledFork-2.md, each in the section it departs from, with a rev bump and a revision-log line naming every record: `memory/builds/dSettledFork/build/2026-12-20-build-TOOL-dSettledFork-2-deviation-4.md`, `memory/builds/dSettledFork/build/2026-12-20-build-TOOL-dSettledFork-2-deviation-5.md`, `memory/builds/dSettledFork/build/2026-12-20-build-TOOL-dSettledFork-2-deviation-6.md`, `memory/builds/dSettledFork/build/2026-12-20-build-TOOL-dSettledFork-2-deviation-7.md`.

### Gates
The merge bar `GATE_JOBS=1 bash tools/run-gates/run-gates.sh` green at the push boundary. No slow suite runs and `GATE_SELFTESTS=1` is never set, since the owner typed no opt-in: an arm in a slow suite is observed by a direct check, and the suite is named OWED.

### Non-goals
- No change to the pre-push hook, the lander or the bar runner `tools/run-gates/run-gates.sh`.
- No widening of what a run may do about a safety refusal, a permission, spending, or another party's work.
- No change to the owner's policy keys or their defaults: `run.on-owner-question` and `flow.on-exhausted` still mean what they say.
- No rewrite of a landed run's record: an old decision row with no pick keeps the reading its record was written under.

### Limitations
- A typed owner refusal still binds, and it outranks any pick.
- The pre-push hook is never bypassed.
- The rendered copies of the contract are generated from their templates and never edited by hand.
- Build dGradedGrowth is live on this node and edits `tools/roles/`, `tools/playbook/` and `tools/gate-lint/sh_hygiene.py`; this build edits none of them.

### Reuse
- The seams: `park()` and `verb_park` in `tools/unattended/unattended.sh`, the driver's one writer of a decision row; the typed tail a `refusal` row already carries and `REFUSAL_TAIL_RE` in `tools/loop/position.py` reads; `read_open_decisions`, `derive_interrupts` and `derive_answer` there; `checkFreeAction`, `readOpenReds` and `checkRedLane` in `tools/hooks/scratch-guard.js`; `check_red_fixes_seen` and the memory-tree kit's `build_records.py seen red-fix`; the grant arm of `tools/unattended/gate-guard.js` and the `SUITE_PHRASE` reader of scratch-guard.
- Records: TOOL-aAnsweredPark-1 and TOOL-aAnsweredPark-5 (a decision settles by its own answer), TOOL-dUnstuckLanding-18 and TOOL-dUnstuckLanding-23 (the close-decision table), KICK-dKeptSession-8 (the `actions.free` arm), TOOL-aNimbleMend-8 and TOOL-aNimbleMend-14 (the red-fix lane), TOOL-dLinkedLibrary-114 (a red fix's leg seen green), TOOL-dEarlyRed-4 (the one-suite grant), TOOL-dBlankedReceipt-3 (the same stop met through a stale tip).
- Recall terms used: `parked decision owner-decision awaiting position mandate delegated fork pick veto hand-off HELD best-effort-recorded on-owner-question`.
