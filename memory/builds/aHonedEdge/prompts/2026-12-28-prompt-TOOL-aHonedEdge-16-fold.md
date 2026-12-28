# Fold record — TOOL-aHonedEdge-16: three deviation records into its spec

**Serves:** research TOOL-aHonedEdge-16
**Caused-by:** TOOL-aHonedEdge-16

## The prompt

> open the build, run it unattended.

— the owner, 2026-12-27, on the whole build. The spec states what was built, so the unit's three departures are folded into it.

## The brief

### Goal
FOLD: the spec states what was built, in one rev bump and one revision-log line that names these three records, each read whole first:
`memory/builds/aHonedEdge/build/2026-12-28-build-TOOL-aHonedEdge-16-deviation-29.md`,
`memory/builds/aHonedEdge/build/2026-12-28-build-TOOL-aHonedEdge-16-deviation-30.md` and
`memory/builds/aHonedEdge/build/2026-12-28-build-TOOL-aHonedEdge-16-deviation-31.md`.

### Items
1. Section 4, the table of the self-test, and AC4: the direct call of `measure_range` with no order stands in `check_rules`, which AC4 runs too
2. Section 4, the arm for S1 and its row in the table: `run_step` replaces `prove.measure_command` around every open and hands back the calls, and `check_openings` reads them
3. Section 4, "What the pages say" and "Files touched": `WIRE-INTO-PROJECT.md` says that `measure.py` starts a command only under `--order aimed`

### Acceptance
Each of the three `After` lines is what the spec says, and every other sentence is byte for byte as it was.

### Gates
Memory hygiene, the spec tokens and writing practice over the revised spec.

### Non-goals
Any code, any other spec, any new scope, and the spec's status, which the main loop sets.

### Limitations
The status header moves to the next rev with its date; the base stays as it is.

### Reuse
None: a record edit.
