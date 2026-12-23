# Brief — aPunctualDriver: four waits the unattended driver makes a run pay

**Serves:** research TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6
**Caused-by:** TOOL-aCountedHours-8

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, on 2026-12-23, relayed by the session that split the work, which handed this session the driver's group.

## The brief

### Goal

Remove four waits the unattended driver makes a run pay, each an open ask of aCountedHours. The evidence is rows 4, 5, 40,
46, 55 and 56 of `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md`.

### Items

They share `tools/unattended/unattended.sh`, so they build in this order, one after another.

1. **TOOL-aPunctualDriver-1, order 1, Tier-2, closes TOOL-aCountedHours-8.** `--wake` renews the claim itself, through
   `write_claim_beat`, as its last act and only where a due claim is the one reason the tick would read FULL. Only the verb's own
   `renewed` line makes it HEALTHY. Every other answer stays FULL. The tested candidate and its five runs are in the record
   `2026-12-23-build-TOOL-aPunctualDriver-1-research-wake-and-main`. The texts that say the wake writes nothing change with it.
2. **TOOL-aPunctualDriver-2, order 2, Tier-2, closes TOOL-aCountedHours-7.** `--dispatch` writes the orientation card's route where the
   card does not route this build yet, by one bounded call of the kickoff check script. The record
   `2026-12-23-build-TOOL-aPunctualDriver-2-research-card-and-deferred` holds the tested candidate, A-3, and shows that one route a build is
   enough. A card that cannot be written costs one line and never the dispatch. The text that asks for an append at each new unit changes.
3. **TOOL-aPunctualDriver-3, order 3, Tier-2, closes TOOL-aCountedHours-19.** Each full resume names what main changed under the
   running build's own folder: one bounded fetch, then the content-based list the same record picked, printed from
   `print_resume_orientation`. The driver only prints. The run reads each named path's diff before its next pass, then merges main or
   amends its spec, and the printed lines and the guide say so. A folder main did not change prints nothing.
4. **TOOL-aPunctualDriver-4, order 4, Tier-2, closes no ask, the first half of TOOL-aCountedHours-12.** The record
   `2026-12-23-build-TOOL-aPunctualDriver-4-research-owner-only-keys` corrects the ask: the red was a key with no reader, graded
   only once the build had landed. Build its picks G1 and L1.
   - `check_reader_coverage` also grades each key the branch adds over its compare base, landed or not, and its leg becomes a fast leg.
     The finding names the ways out: ship the reader with the key, or leave the row out and file an ask, or carry the key on a
     DEFERRED unit. A key whose reader is another live unit's of the same build is announced and not red. The pass's own spec never
     disposes its own key.
   - `--preflight` lists each unit whose spec declares the owner-only policy file, with the keys it names, in one call over all specs.
     The same line in `--plan` is worth having only if it is cheap and breaks no reader of that verb. The `start:` line does not move.
5. **TOOL-aPunctualDriver-5, order 5, Tier-2, closes TOOL-aCountedHours-12.** Build the pick S1 of that record: `--settle` takes a
   hand-off whose product is on main, asked of `check_work_landed`, where the record's own commit is not on the advertised tip. The
   guide says how an owed owner value is carried: an open ask that names the key, the file and the command the owner runs.
6. **TOOL-aPunctualDriver-6, order 6, Tier-2, closes no ask, a part of TOOL-aCountedHours-20.** `--check-specs` names forked and deferred
   specs at exit 0, and `--dispatch` refuses a deferred spec before its slow check: candidate B-2 of the same record.

### Acceptance

- Each unit's ask states its own observable end, and each is met by a probe over a scratch repository.
- 1: a tick whose claim alone is due answers HEALTHY after renewing it, and a stalled run still reads FULL.
- 2: a unit is dispatched and built with no separate card append.
- 3: a spec amended on main is named by the next full resume.
- 4 and 5: a build that adds an owner-only key learns of it at that unit's pass, and its landing does not wait for the value.
- 6: a forked and a deferred spec are named by `--check-specs`, and a deferred one is refused before the spec-token check.

### Gates

The legs over the files each unit touches, by `tools/run-gates/pass-legs.sh`. The full bar runs once, at the end.

### Non-goals

- No agent may write an owner-only value, by any new route. Only the landing stops waiting for it.
- `check_path_held`, the `start:` line and the open-pass reader stay as they are.
- `memory/guides/BUILD-METHOD.md` with its template, and `.githooks/`, belong to sibling sessions.
- The rest of `TOOL-aCountedHours-20`.
- No merge into main and no push.

### Limitations

- dFurnishedOrders is a live run in another worktree. Nothing here reads or writes it.
- Every probe runs in a scratch repository under `%TEMP%` with short paths.
- Self-test suites run only on the owner's typed opt-in, so no builder runs one.
- The shipped kits may spell no install path of this repository.
- The driver has one refusal site left under its ceiling, and unit 6 takes it. Units 1 to 5 add none.
- Each spawn is dear on Windows with Git Bash. A wake must stay cheap.

### Reuse

- The `--beat` write, `verb_wake`, `verb_resume`, `verb_dispatch`, `verb_check_specs`, the kickoff check script's `--card --append`,
  and the owner-only guard of `tools/policy/`.
- Classes: `two-answers-to-one-question`, `two-guards-one-question-two-answers`, `destructive-step-before-its-precondition`,
  `a-merged-in-check-can-refuse-a-pinned-record`, `degradation-known-but-unreported`.

## Owner confirmation

Asked: which of the open fixes of aCountedHours to start.
Answer: Start all fixes that can run in parallel, dont wait
