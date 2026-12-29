# Fold record 3 — KICK-aFullMint-2: the third fix pass's two deviations go into the spec

**Serves:** research KICK-aFullMint-2
**Caused-by:** KICK-aFullMint-2

## The brief

### Goal
FOLD: write what these two deviation records state into `memory/builds/aFullMint/spec/2026-12-29-spec-KICK-aFullMint-2.md`, in one rev bump and one revision-log line that names both:

- `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-deviation-8.md`
- `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-deviation-9.md`

The code stands at 3bab58dde9. `W`, `S`, the newest-stamp search and the ancestor test are gone. The spec describes the built end state alone.

### Items
1. Section 1, S2 and S3, §4 "The walk of check 5" with its evidence, inventory and cost: `V` is the commit that introduced the `last-audit` value `HEAD` carries. Check 5 is green exactly where the watched files at `HEAD`
   are those of `V`, version markers aside. Say what each git flag of the search is for, and what an uncommitted stamp gets. The choice of rule cites `2026-12-29-build-KICK-aFullMint-2-stamp-by-value.md`.
2. AC3 and AC4 with their `Red when:` lines, and AC6 where it names `rev-list`: a merge that drops an audited watched change is red whether or not a marker moved, and whichever side stamped later. A stamp made in a merge vouches for that merge.
   Add what the new arms observe: a pure move of the manifest, a stamp picked onto a side that lacks the commit it names, an undone change, an uncommitted stamp.
3. The rule built before, `S` by date with the ancestor test, becomes a rejected alternative, with what it lost to.
4. Section 5 risks: the undone change is green with no marker raised either, and markers raised and put back are green. The drop with no marker moved is red now, so the sentence that leaves it to `KICK-aFullMint-4` goes. Known limit: one stamp picked
   onto two sides that both hold the commit it names, where git's order picks one.
5. S5 and the paragraph on the refusal's list: it compares `V` with `HEAD`, names `V`, and says a merge may have dropped an audited change.
6. The status header's `closes` list gains `KICK-aFullMint-4`, after `TOOL-aMendedFleet-108`.
7. Section 7's `New arm:` line covers the arms this pass added.

### Acceptance
The spec reads rev-4, still INPROGRESS, its §9 line names the two records, and no sentence of it contradicts the code at 3bab58dde9.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary.

### Non-goals
- Any change to code, to the other unit's spec or to a deviation record.
- A status other than INPROGRESS: the main loop closes the unit.

### Limitations
- The two records and this list are the whole input. A disagreement found beyond them goes back in the return, not into the spec.
