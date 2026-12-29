# Fold record 2 — KICK-aFullMint-2: the two fix passes' three deviations go into the spec

**Serves:** research KICK-aFullMint-2
**Caused-by:** KICK-aFullMint-2

## The brief

### Goal
FOLD: write what these three deviation records state into `memory/builds/aFullMint/spec/2026-12-29-spec-KICK-aFullMint-2.md`, in one rev bump and one revision-log line that names all three:

- `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-deviation-5.md`
- `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-deviation-6.md`
- `memory/builds/aFullMint/build/2026-12-29-build-KICK-aFullMint-2-deviation-7.md`

The code stands at a4800d292c. Deviation 7 supersedes deviation 5: the walk and `read_version_only_parent` are gone. The spec describes the built end state alone, so the rule of deviation 5 is
named in section 9 and nowhere else.

### Items
1. Section 2 S2 and S3, §4 "The walk of check 5", its evidence table and paragraph, the inventory and the cost sentence: `S` vouches for the watched files in its own tree. Where `S` does not cover `W`, check 5 is
   green only where `check_version_only_diff diff-tree S HEAD` succeeds. No merge is read, and no parent is chosen. No `S` or a failed `rev-list` is red.
2. AC4 with its `Red when:`: a merge that drops an audited watched change is red wherever the stamp stands, a stale side with a commit of its own, a bundled stamp, and markers raised on the stale side included.
3. The third rejected alternative compared the commit that `last-audit` names. Say what differs from the rule built. The rule of parents becomes a rejected alternative, with what it lost to.
4. Section 5 risks or §4: markers raised and then put back read as an empty patch, so red. A merge that drops an audited change with no marker moved is still green, as before the unit: `KICK-aFullMint-4`.
5. Section 4 "Files touched" and section 3: the closing review's fix pass also edited `tools/govkit/selftest.py` and `tools/run-gates/selftest-budgets.txt`.
6. Section 7's `New arm:` line covers the arms the fix passes added.

### Acceptance
The spec reads rev-3, still INPROGRESS, its §9 line names the three records, and no sentence of it contradicts the code at a4800d292c.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, at the push boundary.

### Non-goals
- Any change to code, to the other unit's spec or to a deviation record.
- A status other than INPROGRESS: the main loop closes the unit.

### Limitations
- The three records and this list are the whole input. A disagreement found beyond them goes back in the return, not into the spec.
