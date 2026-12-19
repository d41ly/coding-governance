# the fold of DEPL-dBlankedReceipt-5's deviation records into its spec

**Serves:** research DEPL-dBlankedReceipt-5
**Caused-by:** DEPL-dBlankedReceipt-5

## The prompt

The pass of DEPL-dBlankedReceipt-5 committed two deviation records under `build.divergence: proceed-recorded`. Fold them into the unit's spec before the build's close, and return.

## The brief

### Goal
FOLD: `memory/builds/dBlankedReceipt/build/2026-12-19-build-DEPL-dBlankedReceipt-5-deviation-10.md` and `memory/builds/dBlankedReceipt/build/2026-12-19-build-DEPL-dBlankedReceipt-5-deviation-11.md`, the deviation records of DEPL-dBlankedReceipt-5's pass df09346b6, into `memory/builds/dBlankedReceipt/spec/2026-12-19-spec-DEPL-dBlankedReceipt-5.md`: one rev bump, one section 9 line naming each record by its file stem, and each section a record's `Departs from` names rewritten to its `After`; no status, label or number changes.

### Items
1. Under `--staged`, the presence test for `reuse_lookup.py` reads the index, the tree being committed, not HEAD [planned DEPL-dBlankedReceipt-5]
2. The deletion's date is read from the history of HEAD and, when one stands, MERGE_HEAD, so a merge bringing the deletion in finds it [planned DEPL-dBlankedReceipt-5]
3. A fixture arm reproduces the refusal: a merge whose second parent deletes the lookup and adds a post-cutoff spec citing a scout record. It is red before the change and green after [planned DEPL-dBlankedReceipt-5]

### Acceptance
Definition of done:
- D8 In a fixture repository, a merge in progress whose MERGE_HEAD deletes `<prefix>/codebase-map/reuse_lookup.py` and adds a spec dated past the deletion whose §10 cites a reuse scout record: `check-memory-hygiene.sh --staged` passes check 12. At the base the same fixture reds check 12 naming that spec.
- D9 The non-merge cases keep their verdicts: HEAD still holding the lookup and no merge in progress means no cutoff; the lookup absent with its deletion in HEAD's history means the cutoff is that deletion's date; a shallow repository skips with its announce line.
- D10 The real merge of `origin/main` into `branch/focused-blackwell-020491` commits through the pre-commit hook with no bypass.

Testing criteria, each observed red on the base first, then green:
- T6 The D8 fixture arm, red at the base and green after.
- T7 The D9 arms, green at both.

### Gates
The memory-tree kit's own suites, run directly as the kit documents, outside any pass. The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary through `bash tools/push-main.sh`.

### Non-goals
- Any other check that reads HEAD during a staged run. A sweep for that class is an ask, not this unit.
- Changing check 12's §10 predicates, or the cutoff's meaning.
- Any write into an adopter repository.

### Limitations
- The unit edits a shipped kit (memory-tree), so it is Tier-2, and the kit's version is minted at the landing, not bumped on the branch.
- A run that is not staged keeps grading the worktree as it does now.

### Reuse
- The seam: the `c12_lcut` block of `tools/memory-tree/check-memory-hygiene.sh` (TOOL-dLinkedLibrary-3 S2), and the `STAGED` flag set at the script's argument read.
- Records: `TOOL-dLinkedLibrary-3` (the derived cutoff), and the memory gotcha class `inputs-inside-the-subjects-reach` (a check that reads an input outside the subject it grades).
- Recall terms used: `check 12 lookup cutoff reuse_lookup deletion staged merge HEAD index MERGE_HEAD`.
