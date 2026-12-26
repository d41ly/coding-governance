# TOOL-dIndexedDesign-33 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-33
**Caused-by:** TOOL-dIndexedDesign-33

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `c7a8f914eb` with the pass's edit in
place. S1's token, its line in the hygiene template and that line's render stood already, from the pass of
TOOL-dIndexedDesign-13; this pass built the arm the spec's Gates section declares, and the deviation record beside this
file says so.

**Evidences:** TOOL-dIndexedDesign-33
- AC1 — `tree_lib.read_bindings` — over a scratch repository, the record named `-reuse-scout.md` and bound
  `**Serves:** seams TOOL-tFix-1` with its `**Index:**` line read `bound` with kind `seams`.
- AC2 — `tree_lib.read_reuse_scouts` — over the same repository it returned the `seams` record with its sections parsed;
  the `-reuse-scout-b.md` record bound `research` read `bound` with kind `research`, and came back without sections.
- AC3 — `'seams' in tree_lib.TYPED_RECORD_KINDS` — printed `False`, and the same test on `RECORD_KIND_TOKENS` `True`.

Beside the criteria: `gen_build_index.py --latest-records` printed a `seams` line over the scratch build, and
`--reuse-scouts tFix --check` selected the `seams` record for grading, refused it because the fixture's index sha names
no commit, and passed the `research` one over. The kind list reads the same in the hygiene template and its render.

The arm's staged break was seen by the builder, `test_seams_records` called in process outside the suite: with `seams`
dropped from `RECORD_KIND_TOKENS` the AC1 arm read `malformed` and the reader returned the `research` record alone; with
`seams` typed, the AC1 arm read `malformed` on the file name; restored, every arm passed.

Owed to the close: the legs of the spec's Gates section, `check_roles.py`, and the RED-first reading of the new arm.
