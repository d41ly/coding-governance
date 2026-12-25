**Serves:** diff-review TOOL-aSingleRefusal-7
**Caused-by:** TOOL-aSingleRefusal-7

# Closing diff review, round 4: aSingleRefusal unit 7, a refresh of the shared hooks replaces each hook whole

Tier-2 · 2026-12-25 · light adversarial fan through `tier2-review.js`: 3 finder lenses (`gov-reviewer`), 2 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`).

The subject is a small Tier-1 fix that the owner asked for. `write_trusted_hooks` in `tools/check-wiring.sh` used to overwrite each hook in `<git-common-dir>/gov/hooks` in place, while a push or a commit could be running it. It now writes every hook into a temporary folder and moves them over the copy. Every line ref in the items is pinned to its blob at `613edbcb05dd92493afa47e4a70819a3d15dcce7`.

**Reviewed range:** `b5f4a5b6e12357fb6bdc6cf120b9f9b92aa8a304...613edbcb05dd92493afa47e4a70819a3d15dcce7`. **ROUND 4.**

## Verdict: CLEAN WITH FIXES

Neither confirmed finding should stop the landing. Both are missing test coverage over code that both skeptics read as correct.

- **M1 should not stop the landing.** The test for "executable" cannot fail on Windows, where this suite runs.
- **L1 should not stop the landing.** Two new failure branches have no test.

**The question that matters most:** can a refresh leave a hook that is missing, partial, not executable or weaker than before, or make a caller that worked now fail? No confirmed finding shows that it can. That answer rests on reading the code and on the two new arms, with these limits:

- **Not executable:** the code runs `chmod` and treats its failure as a failure of the refresh, but no test on Windows proves it (M1).
- **A refused move:** the code cleans up, returns 1 and the caller prints the "NOT refreshed" note, but no test proves it (L1).
- **A move that fails halfway:** spec 7 section 4 accepts that some hooks are then new and some old, each of them whole, until the next refresh.
- **A new failure:** a `chmod` that fails now stops the refresh, where it used to be ignored. Spec 7 section 4 makes this change on purpose, and the old copy stays in force.

## Review shape

Intensity **light** · raw **2** · confirmed **2** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

- Adjudicated tally by item: 2 items, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 1 LOW.
- Adjudicated tally by raw confirmed finding: 2 findings, 0 blocker, 0 high, 1 medium (id 1), 1 low (id 2).
- Every finding keeps its binding grade.

## Run integrity

- Lenses: 3/3 returned, 0 DIED.
- Skeptic batches: 2/2 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 1 judged sound (id 1), 0 judged UNSOUND, 1 judged INSTANCE-ONLY (id 2), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 1 spec document supplied as `specs`.
- Checklist: 37 items from `--for-diff b5f4a5b6e12357fb6bdc6cf120b9f9b92aa8a304..613edbcb05dd92493afa47e4a70819a3d15dcce7`, split correctness 13, seams 12, verification 12.
- By design: the caller's `byDesign`.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin flags.
- Dispositions: unclassed is refuse; 37 class slugs handed for this diff out of a closed set of 223, and 259 leg names read from `tools/gate-legs.json`.

No lens or batch died and no verdict was demoted. This was still a light review, not a full one: the security and intent lenses were NOT run, and their classes were swept only through the checklist shares.

Neither fix below was run. Each skeptic judged its fix from the source, because the role's write guard refused a fixture probe.

## MEDIUM

### M1 · The test for "executable" cannot fail on Windows (id 1)

**Should stop the landing: no.** The shipped code runs `chmod` and fails when it fails.

**Where:** the ASR7 AC1 arm at `tools/check-wiring.test.sh@74c34ccc:2643`, which the finding cites as `:2644`. The code it should cover is `chmod +x` in `write_trusted_hooks`, `tools/check-wiring.sh@78c1f359:979`.

**What is wrong:** The arm checks `[ -x "$hp/pre-commit" ]`. On Git Bash the drives are mounted `noacl`, and there `[ -x ]` is true for any file that opens with `#!`, whatever `chmod` did. The fixture hook opens with `#!/bin/sh`. A skeptic saw such a file still answer true after an explicit `chmod -x`. Every job in `.github/workflows/remote-ci.yml` runs on `windows-latest`. The AC2 arm fails at the missing blob, so it never reaches `chmod`.

**Consequence:** The moved file carries only its own mode, so on a POSIX clone git skips a hook that was not made executable. If a later edit drops the `chmod` or ignores its failure, both new arms stay green on this node and in CI. The arm can still fail on a POSIX run.

**Grade:** medium, binding.

**Fix (judged SOUND by the skeptic):** Add an arm that does not depend on the mode bit. Put a stub `chmod` that exits 1 first on PATH, run `--fix`, and expect all of these:

- the note `NOT refreshed: cannot write`;
- a copy unchanged by `diff -r`;
- no `$hp.*` folder.

Keep `[ -x ]` for POSIX, with a comment that it is always true on MSYS for a file that opens with `#!`.

**Left-shift gate:** that arm, run by the `check-wiring self-test` leg. See it red twice: once with the `chmod` removed, and once with its status ignored. Disposition `class:observed-by-claim-no-arm-discharges`: spec 7 S1 says that the hooks are made executable, "Observed by AC1", and the arm of AC1 cannot show it where it runs.

## LOW

### L1 · Two new failure branches of the refresh have no test (id 2)

**Should stop the landing: no.** Both branches read as correct: they remove the temporary folder, return 1, and the caller prints the "NOT refreshed" note.

**Where:** the failed `mv -f` at `tools/check-wiring.sh@78c1f359:984`, and the branch for no tracked hook at `:983`. The only assertion on a failure of this function is at `tools/check-wiring.test.sh@74c34ccc:2650`.

**What is wrong:** Spec 7 S2 says "Every failure takes the new folder away and returns 1 with a reason. Observed by AC2". AC2 drives only the blob that cannot be read. No test asserts `cannot move the new hooks` or `tracks no file under .githooks/`. AC1 also uses a hard link to stand for a running hook, so no test moves a hook over a file that is held open. On Windows an open file is the likely cause of a refused move.

**Consequence:** If a later edit loses the failure branch of the move, a refused move is reported as a successful refresh while the old hooks stay in force. Every arm would stay green.

**Grade:** low, binding.

**Fix (the skeptic's class-level fix, since the finder's proposal was judged INSTANCE-ONLY):**

1. Add an arm with a stub `mv` that exits 1 first on PATH. Run `--fix` and expect `NOT refreshed: cannot move the new hooks`, a copy unchanged by `diff -r`, and no `$hp.*` folder.
2. In the AC1 arm, hold the hook open during the refresh with `exec 9<"$hp/pre-commit"`, then compare `cat <&9` with the old bytes. Close fd 9 before the fixture is restored.
3. Add an arm where the default ref tracks no file under `.githooks/` while the working tree still tracks `.githooks/pre-commit`, for example with `GOV_DEFAULT_BRANCH` naming a branch without the folder. Run `--fix` and expect `NOT refreshed: ... tracks no file under .githooks/`, a copy unchanged by `diff -r`, and no `$hp.*` folder.

The finder's proposal is steps 1 and 2 without closing fd 9, and cures the cited instance alone.

**Left-shift gate:** those arms, run by the `check-wiring self-test` leg. See the first red by removing the `|| { ...; return 1; }` after the `mv`. Disposition `class:refusal-branch-with-no-arm`: each branch is code that runs and prints its own line, and no arm reaches it.

review-shape kind=diff-review round=4 intensity=light at=synth raw=2 confirmed=2 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=1 agents=6 out-tokens=24219 trigger=- shape=- efforts=- role-sha=-
review-round round=4 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | verification | tools/check-wiring.test.sh@74c34ccc:2644 | medium | medium | confirmed | Confirmed; this should not stop the landing. OBSERVED: `mount` prints `noacl` for / , /c and /tmp. In the session scratchpad, a file opening with `#!/bin/sh` still answered `[ -x ]` true after an explicit `chmod -x`, and a file with no shebang answered false. The ASR7 AC1 fixture hook opens with `#!/bin/sh`, so its `[ -x "$hp/pre-commit" ]` conjunct cannot go red on this node. All four jobs in remote-ci.yml are `runs-on: windows-latest`. The AC2 arm drives the failure through a missing blob, so `git cat-file` fails and chmod's status is never reached. Neither new arm therefore goes red if chmod is removed or its failure is ignored. Both the arm and the spec's AC1 say 'executable', and the spec's section 4 names a failed chmod as a new failure, so the diff introduced the gap. The shipped line does run chmod and does fail on its error, so the effect is limited to missing regression coverage on Windows. The arm can still fail on a POSIX run. FIX, judged from source: `write_trusted_hooks` calls plain `chmod` through PATH, and check-wiring.sh never resets PATH. The suite already puts shims first on PATH (lines 1779, 2246). A stub that exits 1 makes the shipped code print `NOT refreshed: cannot write`, and with chmod removed or its status ignored the refresh succeeds and prints no such note, so the arm goes red. I did not run this end to end: scratch-guard refused my fixture probe as a write by this role, and I did not retry it. My first command did leave two small probe files, `a` and `b`, in the session scratchpad outside the repository. | sound | - | class:observed-by-claim-no-arm-discharges |
| 2 | verification | tools/check-wiring.sh@78c1f359:984 | low | low | confirmed | This diff adds the `mv -f ... \|\| { rm -rf "$tmp"; echo "cannot move the new hooks into $1"; return 1; }` branch at tools/check-wiring.sh@78c1f359:984; the base had no move. Spec S2 says every failure takes the new folder away and returns 1 with a reason, 'Observed by AC2'. I re-ran the search over tools, skills and .githooks: the only assertion on a write_trusted_hooks failure is tools/check-wiring.test.sh@74c34ccc:2650, which matches 'NOT refreshed: cannot write', the unreadable-blob branch. Nothing asserts 'cannot move the new hooks'. AC1 uses a hard link and no open descriptor, as claimed. By reading, if the branch were lost, the function would go on to print the ref and return 0, and the caller at line 1046 would skip the NOT refreshed note. The code as written is correct: it cleans up, returns 1, and the caller prints the note. So this is a test gap with no effect on behaviour, and it SHOULD NOT stop the landing. The fix was judged from source, not run: my role's write guard blocked the probe. A stub `mv` on PATH does reach line 984, because the script calls `mv` by name and resets no PATH. The fix is graded instance because S2 covers every failure, and the empty-population branch at line 983, whose `rm -rf "$tmp"` is also new here, would still have no arm. | instance | rule-stated-with-no-check-that-fails | class:refusal-branch-with-no-arm |
