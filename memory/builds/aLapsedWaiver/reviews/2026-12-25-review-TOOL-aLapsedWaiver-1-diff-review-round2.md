**Serves:** diff-review TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3
**Caused-by:** TOOL-aLapsedWaiver-1

# aLapsedWaiver: Tier-2 diff review of the fix pass over the closing review, round 2

*2026-12-25. Three finder lenses (gov-reviewer), four skeptic batches told to refute each finding (gov-skeptic), then this synthesis (gov-synthesizer). The subject is the one commit that answers round 1 of the closing review of the routed-commits check. Every line reference in the items is pinned to its blob at the reviewed sha.*

**Range reviewed: `969db45c01393b0fc36879b1c8f5e31573a799ae...bd954c24c32a8c5c694d4bc0ae6040c7784b87f1`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a blocker and none is high. Four items are MEDIUM.

The review was asked whether each round 1 item is answered at its class, and whether the pass brought a new defect:

- **The shared log reader.** It brought one new defect, M2. Two consumers in other kits now refuse a history they could read before, where `log.showSignature` is on and a signed commit is in range.
- **The paths with several merge bases.** They brought one new defect, M1: `--debt-check` names a remedy that does nothing in that state. They also left a test gap, M4: three readers of the landed points could go back to one point with every test green.
- **The refusal of a commit that cannot be read.** The code is correct. No test hands the push hook the new exit 3, which is M3.
- **The amend of a merge, which could let an unspecced product commit through.** No confirmed finding shows it. The security and intent lenses did not run, so this is not evidence that it cannot happen.
- **The other round 1 items.** No confirmed finding says that one is unanswered, under the same caveat.

M1 and M2 are wrong behaviour that this pass introduced. M3 and M4 are missing tests over code that is correct today.

This synthesis read the cited code and ran no gate and no probe. The observed results below come from the finders and the skeptics.

## Review shape

Intensity light, raw 4, confirmed 4, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 4 items, 0 BLOCKER, 0 HIGH, 4 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 4 findings, 0 blocker, 0 high, 4 medium (ids 1, 2, 3, 4), 0 low.
The two tallies agree because no two findings describe one defect.
Every finding keeps its binding grade.

No refuted finding was shown, so no twin is flagged.

## Run integrity

This was a light run and not a full review. The security and intent lenses were not run, so their classes were swept only through the checklist shares.

- Lenses: 3/3 returned, 0 died.
- Skeptic batches: 4/4 returned, 0 died.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 0 judged unsound, 1 judged instance-only (id 4), 0 with none proposed, 0 not judged.
- Severity on confirmed findings: 0 left ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 4 spec documents supplied.
- Checklist: 59 items, each given to exactly one lens (correctness 20, seams 20, verification 19).
- By design: the caller's list, and 1 invariant from the checklist's by-design block.

## Items

### M1 · MEDIUM · With several merge bases, `--debt-check` names a remedy that does nothing (id 1)

**Where:** `tools/memory-tree/routed_commits.py@76de2341:1255`, the last line of `check_debt_file`. The write that does nothing is `write_debt_file`, at `tools/memory-tree/routed_commits.py@76de2341:1181`.

**What is wrong.** Where a branch and the default branch merged each other, HEAD and the tip have several best merge bases. This pass makes `--debt-write` print `nothing written` there and exit 0 without touching the file. `--debt-check` still judges the file in that state. When it fails, its last line always tells the reader to run `--debt-write`.

**Consequence.** Take such a history, and a `routed-debt.txt` that holds a torn line, two mark lines from a conflict kept both ways, or a row whose commit has not landed. The check exits 1. The command it names changes nothing and reports success, so the check stays red and its output gives no way out. `regen.py` meets the same dead end, because the `[[generated]]` row at `tools/memory-tree/kit.toml@ba08aaa4:806` uses these two verbs as its check and its write.

Before this pass the write took one merge base and rewrote the file, so the pass introduced this. Spec TOOL-aLapsedWaiver-3 S12 says that `--debt-write` repairs whatever `--debt-check` refuses, and that no longer holds here. The help page repeats the gap: `help/commit-checks.md@419276d1:175` says that the check prints the command that repairs the file, and the section at line 195 says that the write leaves the file as it is.

The effect is contained. It needs both the mutual merge and a damaged file, the write does say that it wrote nothing, and a later landing with one merge base repairs the file.

**Evidence.** Read from both verbs. The `cross` fixture asserts the dead end as expected: its case `a row not landed` wants the check to exit 1, the write to exit 0 with `nothing written: `, and the file unchanged.

**Fix (judged sound by the skeptic).**

- In `check_debt_file`, choose the last line by the number of landed points. With one point, keep the `--debt-write` line.
- With several points, name a step that works: merge the default branch, which leaves one merge base, and then run `--debt-write`.
- `git checkout <landed point> -- <path>` is a second way out. The skeptic notes that it works only where that point holds a clean copy of the file, and in the `cross` fixture no point does.
- Say the same in the help section on mutual merges.

**Left shift.** Extend the `cross` arm's case `a row not landed`, in the `routed-commits selftest` leg. Assert that the output does not offer `--debt-write` alone, then follow the printed step and assert that the check turns green.

**Disposition:** class:route-names-an-output-its-actor-never-emits.

### M2 · MEDIUM · The new log framing refuses a signed commit for two consumers that bring their own runner (id 2)

**Where:** `tools/runtime/bindings.py@ea3630f0:267`, and the same reader in `tools/lib/commit_trailers.py`, `tools/memory-tree/commit_trailers.py` and `tools/unattended/commit_trailers.py`. The two consumers are `run_git` at `tools/runtime/trace.py@a87992ff:140` and `read_git_stdout` at `tools/workflows/replay_scorer.py@5633e5eb:1567`.

**What is wrong.** `read_commits` now frames the log on NUL bytes and raises when anything stands before a record. The reader's own runner and the one in `routed_commits.py` pin `log.showSignature=false`. The runners of `trace` and of the replay scorer do not. With that setting on, git prints the signer's text ahead of a signed commit's record, and the reader takes it for a cut stream.

**Consequence.** With `log.showSignature=true` and a signed commit in range, `trace` and the replay corpus read refuse with `the log stream ends inside a commit record; a truncated stream is not a clean one`. The message blames a cut stream, which is not the cause. The effect is a loud refusal in two read-only tools, so it is contained.

One part of the finding is corrected. It says that both tools worked before this pass. By the skeptic's reading of the old parser, the replay read, which asks for paths, already took signature text as a path of the previous commit where several commits were signed.

**Evidence.** The skeptic ran both versions of `read_commits` over the real HEAD through both consumers' runners, with one signer line put ahead of git's output. The old version returned the commit in all four cases, with and without paths. The new version raised in all four. No real signed commit was run end to end, because this repository holds none. That git puts the signer's text on stdout rests on AC7 of the push hook's suite and on the comment at `tools/codebase-map/map_diff.py@05559427:194`.

**Fix (judged sound by the skeptic).** Pass `--no-show-signature` in the argument list that `read_commits` builds, in all four copies. Every runner then gets it and no consumer can forget it. The new reader ran cleanly with that flag inserted, and `map_diff.py` already uses it.

**Left shift.** Add an arm that runs `read_commits` with an unpinned runner over a signed commit, with `log.showSignature=true` and the stub signer that AC7 of `.githooks/pre-push.test.sh` uses. Expect the commit to be read. See it red before the flag goes in. It belongs beside the pass's `oddbytes` arm in the `routed-commits selftest` leg, which today uses only pinned runners.

**Disposition:** class:verdict-reads-unpinned-git-settings.

### M3 · MEDIUM · No test hands the push hook the new exit 3 (id 3)

**Where:** `.githooks/pre-push.test.sh@02fc9f1a:3875`. The code it leaves uncovered is the `case` at `.githooks/pre-push@0b60f4d9:1083`.

**What is wrong.** The fix for round 1's H1 is a contract between two files. `--grade-commits` exits 3 where a listed commit cannot be read, and the hook refuses that push as `routed-commits-unjudged`. Only the first half is tested, in the selftest of `routed_commits.py`. The hook's suite covers the grader's exits 0, 1 and 2 and never 3. Its new arm with the byte 0x1e no longer reaches exit 3, because the reader now parses that subject and the push is refused through exit 1. The new remedy text `or the commit it names` is asserted nowhere.

**Consequence.** The code is correct today. If the hook's `2:*` branch, which lets the push go on, became `[23]:*`, every test of the hook would stay green. One unreadable commit would again publish a whole ref ungraded, and no later push would list its commits. That is the hole H1 closed.

**Evidence.** Read from the suite. Its routed-commits block uses the real grader, stubs that exit 1, and one stub that exits 2. The token `routed-commits-unjudged` is asserted at line 3929 alone, for exit 1. The two stubs that exit 3, at lines 1726 and 3527, stand in for `policy.py`.

**Fix (judged sound by the skeptic).** Beside the arm that stubs `sys.exit(2)`, stub the verb with one printed line and `sys.exit(3)`, then push a bad commit. Expect a non-zero exit, the token `routed-commits-unjudged`, `(exit 3)` and `or the commit it names` in the output, and the branch absent on the remote.

**Left shift.** The arm is the gate, in the `pre-push self-test` leg. See it red with the hook's `2:*` branch widened to `[23]:*`.

**Disposition:** class:refusal-branch-with-no-arm.

### M4 · MEDIUM · Three readers of the landed points are never tested with a debt file at the merge bases (id 4)

**Where:** `tools/memory-tree/routed_commits.py@76de2341:1236` for the settled rows, `:1035` for the unreadable lines, and `:1245` for a row's landing.

**What is wrong.** Round 1's M3 asked that what has landed be read from every best merge base. This pass widened these readers to loop over all of them. The only fixture with two best merge bases is `cross`, and it commits no debt file at either one. Every debt file in it is written to the working tree alone. The first two readers therefore find nothing at both points, whether they read all of them or only the first. The third reader runs only where a row names another landing than the derived one, and no row in `cross` gets that far.

**Consequence.** The code is correct today. If one of these loops went back to the first point, every test would stay green:

- `settled`: a row that landed at the second base would be judged again under today's rules, and `--debt-check` and `regen.py --check` could exit 1 on it. `--debt-write` could not clear that, because it writes nothing with several bases.
- `torn`: an unreadable line that landed at the second base would go unreported.
- The landing check: it would refuse a row whose named landing only the second base holds.

**Evidence.** Judged from source. No self-test and no mutation was run.

**Fix (the finder's was judged instance-only; this is the skeptic's class-level fix).** Give the case a fixture of its own beside `cross`, so that the `linear` expectation of `cross`, which needs no landed debt file, stays valid.

- Commit a debt file in each of the two commits that become the merge bases, each with a row whose finding differs from what today's rules say. Expect `--debt-check` to judge neither row.
- Put a line that does not parse in the landed copy on each side in turn. Expect the leg to print it.
- Add an unsettled row for a commit that both bases hold. Its named landing is a commit that only one base holds and that is not the derived landing. Do this with each base in turn, and expect `--debt-check` to accept it.

The finder proposed to extend `cross` with the first two of these. That cures the two cited readers and leaves the third one uncovered.

**Left shift.** The arm goes in the `routed-commits selftest` leg. See it red with each of lines 1035, 1236 and 1245 reading only `points[0]`.

**Disposition:** class:filter-term-no-fixture-reaches.

## Where the fixes land

| File | Items |
|---|---|
| `tools/memory-tree/routed_commits.py`, code | M1 |
| `tools/memory-tree/routed_commits.py`, selftest | M1, M2, M4 |
| `tools/runtime/bindings.py` and the three copies of `commit_trailers.py` | M2 |
| `.githooks/pre-push.test.sh` | M3 |
| `help/commit-checks.md` | M1 |

review-shape kind=diff-review round=2 intensity=light at=synth raw=4 confirmed=4 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=4 low=0 agents=8 out-tokens=59987 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=1 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | tools/memory-tree/routed_commits.py@76de2341:1255 | medium | medium | confirmed | I read both verbs at bd954c24. With more than one landed point, `write_debt_file` prints `nothing written` and returns 0 before it reads the file. `check_debt_file` still judges unparsed lines, missing or doubled marks and rows that have not landed. On any of them it exits 1, and its last line always says `write the file again with ... --debt-write`, whatever `len(points)` is. The `cross` fixture case `a row not landed` asserts this pair: check exits 1, write exits 0 with `nothing written: `, and the body is unchanged. At base 969db45c the write took one merge base and rewrote the file, so this diff introduced the dead remedy. Spec TOOL-aLapsedWaiver-3 S12 says `--debt-write` repairs whatever `--debt-check` refuses, and that no longer holds here. The fix brief (M3) and deviation 13 ask for the write to leave the file alone, but neither covers the check still naming that command, so the by-design list does not cover it. The kit.toml [[generated]] row uses these verbs as its write and check, so regen has the same dead end. The effect is contained: it needs a criss-cross history plus a damaged debt file, the write's output does say nothing was written, and a later landing with one merge base repairs it. Fix: the message is chosen by the number of points, in the one place that prints it, and the help is corrected too. Merging the default branch makes the tip the only merge base, after which `--debt-write` works. The `git checkout <landed point>` alternative works only where that point holds a clean copy of the file, and in the `cross` fixture no point holds one. The fix asks for a step that works and for an arm that follows the printed step to green, which forces the merge route there. | sound | route-names-an-output-its-actor-never-emits | class:route-names-an-output-its-actor-never-emits |
| 2 | verification | tools/runtime/bindings.py@ea3630f0:267 | medium | medium | confirmed | Read at bd954c24c3: tools/runtime/bindings.py and the three commit_trailers.py copies raise when tokens[at] is non-empty. trace.py run_git (callers at lines 315 and 348) and replay_scorer.py read_git_stdout (called through read_commits at line 1707) pass their own runner, and neither pins log.showSignature=false. The reader's own runner and the one in routed_commits.py do. I loaded both versions of bindings.py in memory and ran them over the real HEAD through trace.run_git and rs.read_git_stdout, with one signer line put ahead of git's output. The base version returned the commit in all four cases, with and without files. The new version raised 'the log stream ends inside a commit record' in all four. The diff therefore introduced the regression. It needs log.showSignature=true and a signed commit in range. Not established: I had no real signed commit to run end to end, because this repository holds none and my role may not write a fixture. That git puts the signer's text on stdout rests on the hook's AC7 arm and the comment at tools/codebase-map/map_diff.py@05559427:194. One correction to the claim: from reading the base parser, replay with files=True and several signed commits already took signature text as a path of the previous commit, so replay did not fully work before. The effect is a loud refusal in two read-only tools, so it is contained. Fix: read_commits always builds a `log` argv, so --no-show-signature there reaches every runner and all four copies. The new reader ran cleanly with that flag inserted, and tools/codebase-map/map_diff.py@05559427:197 already uses it. | sound | fixture-inherits-ambient-machine-state | class:verdict-reads-unpinned-git-settings |
| 3 | verification | .githooks/pre-push.test.sh@02fc9f1a:3875 | medium | medium | confirmed | Read at bd954c24c3. In .githooks/pre-push:1083-1090, `2:*` goes on and only the catch-all `*)` sets _rl_dead, so exit 3 refuses as routed-commits-unjudged; today's code is correct. In pre-push.test.sh the routed-commits block (3804-3963) hands the hook only these grader exits: the real grader's 0 and 1, the ImportError stub's 1 (3922, 3932), and the `sys.exit(2)` stub (3942). The two `sys.exit(3)` stubs, at 1726 and 3527, are for policy.py. The 0x1e arm (3875-3881) expects the token `routed-commits` and a named L1 finding, which is exit 1. A grep finds `routed-commits-unjudged` asserted only at 3929, for exit 1, and `or the commit it names` in no test. Exit 3 from the verb is asserted only in the routed_commits.py selftest (2569-2594), and the transition-audit arm that calls --grade-commits does not go through the hook. Widening `2:*` to `[23]:*` would therefore leave every hook arm green and reopen the H1 bypass. This pass introduced exit 3 and the new remedy text, so the gap is in scope. It is a missing regression check over correct code, so the effect is contained. The proposed arm drives the hook's own case with exit 3 and asserts refusal, token, exit number, remedy text and the absent branch; the `[23]:*` mutation would let that push land and turn it red. The producer's side is already covered. | sound | second-implementation-is-not-a-second-opinion | class:refusal-branch-with-no-arm |
| 4 | verification | tools/memory-tree/routed_commits.py@76de2341:1236 | medium | medium | confirmed | Judged from source; no self-test or mutation was run. At the base both readers took one `point`. This diff made `torn` (:1035) and `settled` (:1236) loop over `points`, so the gap is in scope. The only fixture with two best merge bases is `cross` (:2955-2986). The other merge fixtures do not have HEAD and the tip merging each other, and no .test.sh stages this for the debt file. The commits of `cross` hold only src/w.txt, src/m.txt and the `started` files. The debt file is written only with `(at / debt).write_bytes(body)` and is never committed, so read_debt_copy(repo, path, point) returns None at both bases in all five cases. Both sets are therefore empty whether the loop reads `points` or points[0]. The AC15 torn arms use build_debt_repo with a linear history, so they have one point. Cutting either loop back to points[0] would leave every arm green. The stated consequence follows from the code: a settled row of the second base would be judged again and could exit 1, and write_debt_file returns early where len(points) > 1, so it could not clear that. The code is correct today, so the effect is contained to an unguarded regression. On the fix: committing a differing debt file at each base, with the bad line on each side in turn, does turn both named readers red whatever order git lists the bases in. It leaves a third reader that this diff widened in the same way without a fixture: `check_ancestor(repo, brought, *points)` at :1245. It runs only where a row's landing differs from the derived one, and in `cross` every landed row names itself as its landing, while the s[3] row stops at the 'has not landed' branch. | instance | - | class:filter-term-no-fixture-reaches |
