# Fold record — KICK-aFullMint-2: the build pass's four deviations go into the spec

**Serves:** research KICK-aFullMint-2
**Caused-by:** KICK-aFullMint-2

## The brief

### Goal
FOLD: write what these four deviation records state into `memory/builds/aFullMint/spec/2026-12-29-spec-KICK-aFullMint-2.md`, in one rev bump and one revision-log line that names all four:

- `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-deviation-1.md`
- `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-deviation-2.md`
- `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-deviation-3.md`
- `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-deviation-4.md`

The code is built and landed on the run's branch as d0b1b05dc1. The spec describes what was built; nothing is redesigned.

### Items
1. Section 2 S2, §4 "The walk of check 5" and AC4: a merge is never passed over against a parent that is a strict ancestor of the `last-audit` commit.
2. Section 4 "Files touched": `memory/project/shell-role.txt` with its widen record.
3. Section 6 AC6: the `Red when:` no longer claims that a missing flag reds the arm. The flags stay as a guard.
4. Section 4 "Evidence": the row of 570a931e1e says that check 3 refuses its stamp, so check 5 never ran there.

### Acceptance
The spec reads rev-2, still INPROGRESS, its §9 line names the four records, and no sentence of it contradicts the code at d0b1b05dc1.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary.

### Non-goals
- Any change to code, to the other unit's spec or to a deviation record.
- A status other than INPROGRESS: the main loop closes the unit.

### Limitations
- The four records are the whole input. A disagreement found beyond them goes back in the return, not into the spec.
