# Owner-only policy keys, and settling on the product merge: what was tested and what won

**Serves:** research TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5
**Caused-by:** TOOL-aCountedHours-12

kind: research-return

One researcher answered `2026-12-23-prompt-TOOL-aPunctualDriver-4-question` from the code, the records of dLinkedLibrary and a replay
in scratch clones. No candidate was built and no gate was run. Every figure is PINNED 2026-12-23.

## What happened, corrected

Row 40 of the hours research is right about the wait and wrong about its cause.

- The keys are `memory.library-views` and `gotchas.fields`, both added by TOOL-dLinkedLibrary-52 in `7ff956656d`.
- The leg `policy check` was red because each key had no READER, not because it had no value: `<key> (owner dLinkedLibrary, landed at
  1cea4b4b) has no reader`. A new key owes no value, since an unset one answers the catalogue's default.
- `check_reader_coverage` grades a key only once its owner build has landed. So the product merge itself turned the bar red. The replay
  gives 0 findings at `0c59a0f6` and 4 at `50f60113` (PINNED 2026-12-23).
- The unit had held its readers back until the owner set the values, in ask TOOL-dLinkedLibrary-109. The owner's commit `5020b4745a` set both
  and left both findings. `ad51a0eab7` and `8cb30f3631` added the readers.
- `--settle` would have refused with fail 100, since the record's commit was not on main. This is inferred from the code and the replay.
- Commit times give 25.1 h from the merge to the owner's commit. The 24.3 h of the row could not be reproduced (PINNED 2026-12-23).

## The guard

Ownership is per file. `tools/policy/guarded-paths.txt` lists the files. On a run's branch `check_run_mandate` in `tools/policy/guard.py`
refuses `.governance/policy.toml` alone, unless `policy-file.guard` as landed says otherwise, and here it reads `owner-only`. An agent may raise one
measured cap there on its own terms.

## Unit 4: known at the unit, and before the run

| Candidate | Test that could reject it | Result |
|---|---|---|
| **G1: `check_reader_coverage` also grades each key absent at the compare base, and the leg becomes a fast leg** | the unit's commit shows no more findings than its parent | survives: 2 findings at the parent, 4 at `7ff956656d` |
| G2: the policy-key factory's gate | it cannot see a missing reader | rejected: it has no reader arm and runs before a reader exists |
| G3: the commit hook or `--check-commit` | it catches nothing G1 misses and costs more | rejected, on reasoning; the hook is another session's file |
| **L1: read the policy file out of each spec's Files touched** | at `1f80ac2362` it misses unit 52, or lists a unit that owes nothing | survives: of 91 specs it lists unit 52 alone, with both keys (PINNED 2026-12-23) |
| L2: the `Carries:` line | spec 52 carries neither key | rejected |
| L3: any mention of the file in a spec | it lists specs that owe nothing | rejected: 8 specs, 7 of them fixtures (PINNED 2026-12-23) |

- G1 was measured in about 5 s for one build and 24 to 33 s for the whole arm (PINNED 2026-12-23).
- `policy check` is not a fast leg today, because no row in `tools/run-gates/ceiling-evidence.txt` records its cost. At 13.0 s it fits the budget,
  whose 28 legs sum to 551.3 s of 600 s (PINNED 2026-12-23).
- Open for the spec: which carrier disposes a key whose reader belongs to a later unit. The pass's own spec must never do it.
- L1 must be one call over all specs. One call for one spec took 23.5 s (PINNED 2026-12-23). A spec that does not declare the file is missed, and G1 catches it.

## Unit 5: settling

| Candidate | Test that could reject it | Result |
|---|---|---|
| **S1: `--settle` takes a hand-off whose product is on main, by `check_work_landed`** | it refuses the real hand-off at the product tip, or takes it before the merge | survives: 0 at `1cea4b4b`, 1 at `57c61cf9` |
| S2: carry the key on a DEFERRED unit with an open ask | the arm still reds such a key | shipped already, but the unit must be in the starting roster |
| S3: commit the hand-off before the product merge | the real tip carries no hand-off | rejected: it read `VERIFYING`. Where that order is kept, today's rule settles already |
| S4: waive the red leg while a value is owed | it can pass a red of another cause | rejected: the leg held 4 findings, 2 unrelated |

- S1 sits in the `handed` branch of `run_settle`. On 0 it writes LANDED with the record's witness as the landing commit. On 1 or 2 it refuses as now.
- A commit after the witness that touches anything outside the build folder must refuse, because the predicate stops at the witness. A
  reverted merge refuses. A hold that is no hand-off still fails 96. Check 15 of `check-unattended.sh` must accept the pair written.
- `read_derived_phase` stays as it is.

## The line that holds

G1 only adds findings, L1 only prints, and S1 writes facts of the run record and reads no bar result. None touches `guard.py`,
`policy_edit.py` or the policy file, so none gives an agent a way to write the value.
