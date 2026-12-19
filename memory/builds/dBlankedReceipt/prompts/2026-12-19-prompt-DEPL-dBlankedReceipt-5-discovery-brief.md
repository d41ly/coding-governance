# the discovery adopted at the landing: hygiene check 12 grades the tree being committed, so a merge that brings in the lookup's deletion is graded as the tree it commits

**Serves:** research DEPL-dBlankedReceipt-5
**Caused-by:** DEPL-dBlankedReceipt-1

## The prompt

The landing of dBlankedReceipt found a defect. To land, the run branch has to merge `origin/main` at 16191ff7. That merge brings in main's deletion of `tools/codebase-map/reuse_lookup.py` (b4199ec1c, landed by 0c59a0f6a). It also brings in `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md`. That spec's §10 cites a reuse scout record, which is correct past the lookup's cutoff.

The pre-commit hook refuses the merge commit with HYGIENE check 12. The check decides the §10 lookup cutoff from `git ls-tree -r HEAD` and `git log --diff-filter=D` over HEAD's history. Mid-merge, HEAD is the branch before the merge: it still holds `reuse_lookup.py`, and its history holds no deletion. So check 12 grades the staged spec 116 as if no cutoff existed, and refuses it. At `origin/main` itself the same spec passes check 12 (observed: exit 0 in a detached worktree at 16191ff7).

Every branch that merges main past 0c59a0f6a hits this refusal. A reconciling merge is the act the lander asks for (`push-main.sh --prepare`: "Reconcile on the branch first — 'git merge origin/main' on the branch"). Spec ONE unit that makes check 12's lookup cutoff read the tree being committed, and the history that tree descends from.

## The brief

### Goal
DISCOVERY: hygiene check 12's §10 lookup cutoff (TOOL-dLinkedLibrary-3 S2, `tools/memory-tree/check-memory-hygiene.sh`, the `c12_lcut` block) is derived from HEAD's tree and history. A staged run during a merge commits a different tree: the index, whose parents are HEAD and MERGE_HEAD. The cutoff must be derived from the tree the commit records and from the history of both its parents, so a merge commit is graded as the tree it creates.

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
