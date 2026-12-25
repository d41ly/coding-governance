# Fix brief 2 — aBusyIdler unit 1: one close folds all its deviation records together

**Serves:** research TOOL-aBusyIdler-1
**Caused-by:** TOOL-aBusyIdler-1

## The prompt

> Fix what the closing review confirms

## The brief

### Goal
The close rule folds every deviation record of one close in one act, as `help/deviation-close.md` already says, so no record is
passed over because another one moved the spec's header first.

### Items
The source is memory/builds/aBusyIdler/reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round2.md, item 1.
1. The close bullet of `tools/unattended/VERBS.template.md` and the table and text of `help/parallel-passes.md` state the set rule in
   place of the split by record: `build_records.py fold` is run once over all the commit's records, and where it declines any of
   them, the spec writer folds them all in one rev bump and one revision-log line. What they say of the leg that names an unfolded
   record stays true, its limit included. The new text is no longer than the text it replaces.
2. Render the verbs guide again by the kit's own command.
3. Where no arm of the self-test of `tools/memory-tree/build_records.py` calls the verb over one record of each hand-off, add one: it
   exits 1 and writes nothing. Where one does, name it in the ledger and add none.

### Acceptance
- On a scratch spec at rev-1 with one record of each hand-off, the single call exits 1 and leaves the spec as it was. Folding the
  `spec-revised` one alone first is seen to hide the other from `read_unfolded_records`, which is why the rule changes.
- The guide equals its template, and no text under `help`, `memory/guides` or `tools` still sends each record to a folder by its own line.
- A new arm, if one is added, is seen red by a direct probe.

### Gates
`docs` · `unattended skill wiring` · `kit/dogfood doc parity` · the legs guarded by the files the pass touches.

### Non-goals
- Any change to `deviation_join.py` or to what the fold verb accepts, and any run of a self-test suite.

### Limitations
- The rule quoted in section 4 of the spec follows after this pass, by the spec writer. Leave one deviation record for it.

### Reuse
The set rule in `help/deviation-close.md`, and the fold fixtures of `tools/memory-tree/build_records.py`.
