# Fold — aLeashedReaper: the two departures of the second review's fixes folded into the unit's spec

**Serves:** research TOOL-aLeashedReaper-1
**Caused-by:** TOOL-aLeashedReaper-1

## The prompt

> land it

— the owner, on 2026-12-24. This record folds what the fixes of the second review departed from.

## The brief

### Goal
FOLD: fold `memory/builds/aLeashedReaper/build/2026-12-24-build-TOOL-aLeashedReaper-1-deviation-10.md` and
`memory/builds/aLeashedReaper/build/2026-12-24-build-TOOL-aLeashedReaper-1-deviation-11.md` into
`memory/builds/aLeashedReaper/spec/2026-12-23-spec-TOOL-aLeashedReaper-1.md`.

### Items
1. Record 10 at section 4, part 4: a candidate that meets every condition is still left, with the reason `its leg still runs`, while its
   group's id is an msys pid of the same listing. AC5 names that case too. The count of four conditions stays: this is part of the third.
2. Record 11 at section 4, part 6: the runner is signalled only while bash's own job table lists it as running, asked by
   `check_runner_job` before the tree is built, before the TERM and before the last KILL. Where the first answer is no, nothing is sent.
   The watch asks the same table. A runner that ends by itself right at the limit keeps its own code. AC7 or AC8 names that last case, and
   the inventory table of names gains `check_runner_job` beside `remove_runner_tree`.
3. The code is at commit 5c521fe963. Read `check_runner_job` and `remove_runner_tree` in `tools/run-gates/pass-legs.sh`, and `cmd_residue`
   in `tools/process-monitor/tether.py`, before stating them.
4. The status line gets rev-3 and the date 2026-12-24, and its status word stays as it is: the main loop sets it. Section 9 gains the rev-3 line,
   which names both records.

### Acceptance
- `python tools/memory-tree/build_records.py fold` over both records exits 3, already folded.
- The spec gains one revision, rev-3, and states no behaviour that either record replaced.

### Gates
None in this pass. The main loop runs the memory checks after it.

### Non-goals
- Change no product code, no design of the unit, and no other spec.
- Commit nothing: the main loop commits.

### Limitations
- A figure with a unit is pinned on its line: an id, PINNED with its date, or DERIVED.

### Reuse
- The **After** line of each record holds the sentence to state.
