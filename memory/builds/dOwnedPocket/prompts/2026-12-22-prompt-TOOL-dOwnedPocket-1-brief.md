# Brief — dOwnedPocket: the pocket arm reds only a common-dir entry this branch owns

**Serves:** research TOOL-dOwnedPocket-1
**Caused-by:** TOOL-dOwnedPocket-1

## The prompt

Fix the record-kinds gate in coding-governance so it no longer grades the git common dir, which every worktree shares, against each branch's own registry. On 2026-12-20/21 dLightToll's session moved a hook cache to `.git/annotations/grammar-*.json` and later to `.git/gov/`. Every other branch whose registry did not yet list that home then went red on record-kinds ("RED pocket annotations: no row's home under the git common dir matches this entry of the common dir"). That blocked dGradedGrowth's close until the owner moved the file by hand. The evidence: `memory/builds/dGradedGrowth/RUN.md`'s hold-reason, `memory/builds/dGradedGrowth/build/2026-12-21-build-TOOL-dGradedGrowth-1-disposition-2.md`, `memory/builds/dLightToll/build/2026-12-20-build-TOOL-dLightToll-6-red-fix-1.md` and its deviation 4.

Done looks like this:
- A file another worktree's branch wrote into the shared common dir cannot red an unrelated branch's bar.
- The gate still catches an undeclared home that THIS branch's code writes, for example by judging the common dir against the union of homes declared on the default branch and this branch, or only paths this branch's tracked code names. Pick the design through the spec pass.
- The suite has a fixture reproducing the cross-branch red, seen red first, and the "what it does not check" line is stated.

This edits a shipped kit, so it is Tier-2. Open it as an unattended build through `/session-kickoff` and `/unattended --prompt`, land it with `GATE_JOBS=1 bash tools/push-main.sh` (on node d only one full bar may run at a time; check no other bar is running first), and report the landing.

## Placement

request: f2e9339d5d40
placed-utc: 2026-12-21T22:34:37Z
disposition: new
build: dOwnedPocket
playbook: none
reason: A new owner request: no live build owns the pocket arm cross-branch red (dLightToll, dGradedGrowth CLOSED), and the draft build dOwnedPocket, roster TOOL-dOwnedPocket-1, holds its prompt
evidence: memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-brief.md:8-15; memory/builds/dOwnedPocket/README.md:1-11; tools/memory-tree/record_kinds.py:1204-1207; TOOL-dOwnedPocket-1
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
record-kinds' pocket arm stops redding a branch for a git common-dir entry another branch's code wrote, and keeps redding an undeclared common-dir home this branch's own code writes; a fixture reproduces the cross-branch red and is observed red at BASE first.

### Items
1. A file another worktree's branch wrote into the shared common dir reds an unrelated branch's record-kinds leg, because `tools/memory-tree/record_kinds.py#check_pockets` grades every entry against HEAD's registry alone [planned TOOL-dOwnedPocket-1]
2. The arm still reds an undeclared home this branch's code writes; the judging rule is chosen in the spec pass from tested candidates [planned TOOL-dOwnedPocket-1]
3. The suite carries a fixture reproducing the cross-branch red, seen red first, and the arm's "what it does not check" text states the new limits [planned TOOL-dOwnedPocket-1]

### Acceptance
- A1 A fixture repository with two branches: branch B's registry declares a common-dir home `<git-common-dir>/foreign/*` and the entry `foreign/` exists in the common dir; `record_kinds.py --check` on branch A, whose registry lacks that row, reds `pocket foreign` at BASE and passes after the unit, printing the entry as another branch's.
- A2 In the same fixture, an entry no registry on any branch declares, and which A's tracked code writes, still reds on A after the unit.
- A3 The arm's existing plants `pocket-stray` and `pocket-registered` stay green, and the new plant's arm is observed RED on its staged break and GREEN restored, recorded as a seen-red line.
- A4 The record-kinds docstring's "does not check" paragraph and the memory-tree README's arm description name the new rule and what it does not see; the memory-tree kit version is bumped.
- A5 `python tools/memory-tree/record_kinds.py --check` on this repository passes at the build tip.

### Gates
The merge bar `GATE_JOBS=1 bash tools/push-main.sh` green at the push boundary (node d runs one full bar at a time), the record-kinds leg and its plants run directly outside any pass. The held self-tests are not run (no `GATE_SELFTESTS=1`): the owner has not typed `slow suites:`, so the memory-tree self-test suite is named owed.

### Non-goals
- Moving, deleting or rewriting any file under the shared `.git` dir this run did not create.
- `tools/memory-tree/merge-rows.sh` and the code-purpose row re-dating, which sibling builds own.
- Any change to which homes the registry declares, beyond what the fixture needs.
- The record-kinds arms other than the pocket arm.

### Limitations
- The prompt arrived from the coordinating session that started this one, relaying the owner's ask of 2026-12-22, as the `--prompt` value of `/unattended`.
- The unit edits a shipped kit, so it is Tier-2, specced by the spec-writer role and built by the builder role.
- The arm stays read-only over the common dir: it lists entries, never reads their contents, and fetches nothing.
- A rule reading other refs reads them through git's object store only, inside the leg's 122 s ceiling, PINNED in tools/gate-legs.json:5921.

### Reuse
- The seams: `tools/memory-tree/record_kinds.py#check_pockets` (the arm), its inline `common_git_dir` block (`tools/lib/common_dir.py`), `derive_home_globs`, the fixture harness's `pocket-stray` and `pocket-registered` plants, and `tools/lib/compare_base.py#resolve_compare_base` (the default branch a branch is graded against, carried inline).
- Records: TOOL-dTotalRecall-18 (S6, the pocket arm's origin), TOOL-aMendedHold-1 (the same class on `suite-grants`), TOOL-dLinkedLibrary-116 and TOOL-dLinkedLibrary-118 (a deleted row's pocket on node a), TOOL-dLightToll-6's red-fix 1 and TOOL-dGradedGrowth-1's disposition 2 (this incident).
- Recall terms used: `pocket common dir git-common-dir witness row record-kinds home glob stray worktree`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
