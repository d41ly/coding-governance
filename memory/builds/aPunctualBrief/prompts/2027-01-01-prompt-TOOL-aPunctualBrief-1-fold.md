# Fold — the deviation records of aPunctualBrief into its three specs

**Serves:** research TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3
**Caused-by:** TOOL-aPunctualBrief-1

## The prompt

What `build_records.py fold` printed over the records, which is why a spec writer folds them:

```text
build-records: fold · memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-1-deviation-1.md · the spec writer folds it · the fold rewrites a section
build-records: fold · memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-1-deviation-2.md · the spec writer folds it · the fold rewrites a section
build-records: fold · memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-1-deviation-3.md · the spec writer folds it · the fold rewrites a section
build-records: fold · memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-2-deviation-1.md · the spec writer folds it · the fold rewrites a section
build-records: fold · memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-2-deviation-2.md · the spec writer folds it · the fold rewrites a section
build-records: fold · memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-2-deviation-3.md · the spec writer folds it · the fold rewrites a section
build-records: fold · memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-3-deviation-4.md · the spec writer folds it · the fold rewrites a section
build-records: fold · memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-3-deviation-5.md · the spec writer folds it · the fold rewrites a section
build-records: fold · memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-3-deviation-6.md · the spec writer folds it · the fold rewrites a section
```

## The brief

### Goal
FOLD: bring each spec of this build to what its unit built, from these deviation records, and change nothing else:
- `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-1-deviation-1.md`
- `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-1-deviation-2.md`
- `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-1-deviation-3.md`
- `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-2-deviation-1.md`
- `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-2-deviation-2.md`
- `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-2-deviation-3.md`
- `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-3-deviation-4.md`
- `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-3-deviation-5.md`
- `memory/builds/aPunctualBrief/build/2027-01-01-build-TOOL-aPunctualBrief-3-deviation-6.md`

Each record names the spec and the section it departs from. Edit that section so that it reads as built, add one revision-log line naming the
record, and move the header one revision per spec, its status kept CLOSED. A record that only lists more files changes the files-touched list. Write no
other file, and run `python tools/memory-tree/gen_build_index.py --write` only if a check asks for it.

### Items
1. Count why it happens, per cause, over every exception on record [planned TOOL-aPunctualBrief-1]
2. Say what the row proves that no other record proves, and keep that [planned TOOL-aPunctualBrief-1]
3. Say why not every unit can be listed at the right time today, and name the step that owns the row [planned TOOL-aPunctualBrief-2]
4. Stop a missing or late row from blocking a build or a landing, with the check still able to fail [planned TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-3]
5. Fit the fix into the current architecture, dClosedLoop's included, and ship its upgrade step and its help page [planned TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3]
6. Shrink the exception list by every row the fix makes unnecessary [planned TOOL-aPunctualBrief-3]

### Acceptance
- A1 One record gives the count per cause over every row of `memory/project/brief-recorded-waiver.txt`, with the command that counted it.
- A2 Each candidate is replayed over the exceptions and over the units that pass, its refusals counted on both sides, and the losing ones are recorded with the figure that lost.
- A3 A pass commit with no usable brief row in its own tree is refused when it is made, and one with the row is admitted.
- A4 A builder's work order is refused while the row is not committed, and rendered once it is.
- A5 The leg accepts a row written in time and committed late, still fails on one never written, and is green on the whole history with a shorter exception list.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh`, green at the push boundary through `bash tools/push-main.sh`. The held
self-test suites need the owner's typed `slow suites:` line, which this prompt does not carry, so any owed is named and not run.

### Non-goals
- Deleting the check, adding exceptions, or exempting a class of unit.
- Rewriting a built commit, or backdating a row.
- Changing which commit the `pass-order` leg reads as a unit's build commit.
- Editing or merging the branch of `aStraightErrand`, which another session is landing.

### Limitations
- Built work is never rewritten (P19), so whatever the commit misses can only be refused before it is made or judged on what history holds.
- The unattended and the roles kits ship to adopters, and an adopter may wire no `commit-msg` hook.
- `aStraightErrand` adds `close_pass.py`, which commits the whole index; the fix must hold for a commit made through it.

### Reuse
- The seams: `verb_brief` and `check_commit_message` in `tools/unattended/unattended.sh`, the leg `tools/unattended/check-brief-recorded.sh`, the one trailer reader `tools/unattended/commit_trailers.py`, `render_handoff` and `facts` in `tools/roles/handoff.py`, and `tools/memory-tree/ratchet.py` for the list.
- Records: `TOOL-aHoistedPass-7`, `TOOL-dBriefedPass-2`, `TOOL-dPolishedVitrine-14`, `TOOL-dPardonedBriefs-1`, `TOOL-dLinkedLibrary-127`, `TOOL-aRepatriatedFork-48`, `TOOL-aRepatriatedFork-51`, `TOOL-aWindowedPass-3`, `TOOL-aLighterUnit-3`.
- Recall terms used: `brief row, brief-recorded, build commit, stage_or_fail, dispatch row, waiver, records commit, run-state file, pass commit, P19, spawn guard, handoff marker`.

