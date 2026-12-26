# Fold — aSharedRows: the builder's three departures, folded into the spec

**Serves:** research TOOL-aSharedRows-1
**Caused-by:** TOOL-aSharedRows-1

## The prompt

> Fix it in the repo

> Go

— the owner, 2026-12-26, whose build this fold belongs to.

## The brief

### Goal
FOLD: fold each deviation record listed under Items into the spec named above it: `memory/builds/aSharedRows/build/2026-12-26-build-TOOL-aSharedRows-1-deviation-1.md`, `memory/builds/aSharedRows/build/2026-12-26-build-TOOL-aSharedRows-1-deviation-2.md`, `memory/builds/aSharedRows/build/2026-12-26-build-TOOL-aSharedRows-1-deviation-3.md`.

### Items
1. Into `memory/builds/aSharedRows/spec/2026-12-26-spec-TOOL-aSharedRows-1.md`, each at the section its **Departs from** line names:
   - record 1 — `memory-records` and `extractor-removed` are re-keyed too
   - record 2 — the third worktree of `dead-on-build` carries an extractor of its own
   - record 3 — `shared-rows` step 4, and `dead-on-build` steps 5, 7 and 9
2. Into the same spec's section 4, one sentence: `read_namespaces` refuses a `namespace` that is not a list of tables.

### Acceptance
Section 4's plants say what `tools/playbook/gov_tag.py` does at 40d75ecdce. The revision log holds one rev-2 row that names the
three records.

### Gates
`memory hygiene` · `spec tokens (a spec's own names resolve)`

### Non-goals
No change to a criterion's label or number, to the scope or to any figure, and none to any other file.

### Limitations
The status stays INPROGRESS: the main loop closes the unit.

### Reuse
The fold of `TOOL-aProvenMerge-1`, `memory/builds/aProvenMerge/prompts/2026-12-24-prompt-TOOL-aProvenMerge-1-fold.md`.
