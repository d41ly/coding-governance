**Serves:** diff-review TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3
**Caused-by:** TOOL-aNamedLanding-1

# aNamedLanding: Tier-2 closing diff review, round 1

Tier-2 · 2026-12-29 · adversarial fan, full: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds three units. Unit 1 makes the shared remote ladder and the offline readers follow `.governance/landing-branch`. Unit 2 does the same for the unattended kit's live reads. Unit 3 makes the pre-push hook refuse a push that changes that file on the remote's default branch. Every line ref in the items is pinned to its blob at the reviewed sha `2569c1d0`. The refs in the appendix are the finders' own.

**Reviewed range:** `b917efc76fae87c494f6971e1c8de768f9bd03dc...2569c1d0bf821017668d6f2924cbd96cda6ef869`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. The 15 confirmed findings make 9 items: 1 HIGH and 8 MEDIUM.

In this report D is the remote's own default branch and X is the branch that D's `.governance/landing-branch` names.

- **H1 can land a build on D with no bar.** The lander picks its branch before its own fetch brings the declaration in. The window is narrow, which is why it is not a blocker.
- **M1 to M4 break a stated rule of the build in a contained way.** A cache key misses X, several callers drop the ladder's refusal, an unread declaration is taken as none, and the shell and Python parsers disagree on a NUL byte.
- **M5 to M8 are missing checks** over code that is correct today.

No finding shows a way for an unattended run to choose its own anchor.

## Review shape

Intensity full, raw 16, confirmed 15, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 2 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 9 items, 0 BLOCKER, 1 HIGH, 8 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 15 findings, 0 blocker, 1 high (id 7), 14 medium (ids 1, 2, 3, 4, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16), 0 low.
Every finding keeps its binding grade. An item takes the highest grade among its findings.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation (finding 5, a duplicate of finding 8), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound (findings 3, 7, 9, 11, 13 and 14), 7 judged UNSOUND (findings 1, 4, 6, 8, 10, 12 and 15), 2 judged INSTANCE-ONLY (findings 2 and 16, each curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents were supplied as `specs`.
- Checklist: 7 items, each assigned to exactly one of 5 lenses: security 2, correctness 2, seams 1, verification 1, intent 1.
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 0 class slugs were handed as this run's checklist, and 262 leg names were read from `tools/gate-legs.json`. The class names used below are bug-class records on file.

The caller states that the gate legs the three units owe were run green, and that the held self-test suites and the full bar were not run. So no suite verdict stands behind this report.

This synthesis ran no gate and no self-test. It read the cited code at the reviewed sha. It ran one probe, the NUL count of M4's fix, on three short inputs. Every other probe result in the items is the finders' and the skeptics'.

## Notes for the fold

- **H1 and M3 share one edit.** Both need `push-main.sh` to fetch the branch `<remote>/HEAD` points at, beside `$def`. Make it once, in the attended loop and in `read_tip_object`.
- **M1: two skeptics disagree on one fix.** Finding 9's skeptic judged "key on every ref under the remote" sound. The skeptics of findings 1 and 15 judged the same form unsound. The code bears out the second view, and M1 says why.
- **M3: the skeptics' three corrections differ on one point.** One uses X from the last fetched copy, one only withholds an answer. M3 takes the second and says why.
- **M4 changes the shared block**, so it must be copied again into every inline copy in the same commit.

## HIGH

### H1 — the lander pushes D with no bar when its own fetch brings the declaration in (finding 7, HIGH)

**Where.** `tools/push-main.sh@e600754e:276` sets `def=$RR_BRANCH` once, from the offline ladder. `tools/push-main.sh@e600754e:3031` is the attended loop's fetch, and `tools/push-main.sh@e600754e:1775` is the one in `read_tip_object`, which `--land` uses. The hook's reads are `.githooks/pre-push@cf0ce410:653` and `.githooks/pre-push@cf0ce410:1724`.

**What is wrong.** The lander chooses its branch from this clone's cached copy of D and never asks again. Its own fetch of D can bring in the commit that adds the declaration. The lander then merges that commit and still pushes D. The pre-push hook runs after the fetch, asks the ladder again and gets X. The push of D is therefore not a landing in the hook's eyes, and the hook exits 0 with no bar. The declaration guard passes too, because the file is the same on both sides of the push.

**Consequence.** The build lands ungated on the branch the declaration protects. `check_push_allow` says `landed UNGATED` and exits 4 only after the commit is on the remote, and it blames a killed hook. The state needed is narrow: a person has just added the declaration, and this clone already holds X but has not fetched D since. The reverse also holds. Once `def` is X the lander fetches X alone, so a declaration later changed or removed on D is not seen, and landings keep going to the old X.

**Fix (judged SOUND by the skeptic).** In the attended loop, and beside `read_tip_object`, also fetch the branch `<remote>/HEAD` points at, then call `resolve_remote_sh` again. If it refuses, or if `RR_BRANCH` differs from `$def`, stop before the merge, say that the landing branch changed, and say to re-run. A declaration added after that fetch moves D, so the push is rejected as non-fast-forward.

**Left-shift gate.** An arm in the `push-main self-test` leg. A bare remote holds `main` and `land`, a clone has fetched both, and the declaration is then committed on the remote's `main`. A plain `push-main` run must push nothing to `main`. See it red first. Class: `decision-re-derived-by-a-second-process`.

## MEDIUM

### M1 — the notes hook keeps a stale policy value, because its cache key leaves out X (findings 1, 9 and 15, each MEDIUM)

**Where.** `tools/hooks/annotations-read.js@eba19954:211`, in `readLandedRefs` (lines 192 to 233).

**What is wrong.** The hook keeps the landed value of `annotations.grammar` under a key built from the refs that can name the landed commit. Those are each remote's `HEAD`, the branch it names, and `GOV_DEFAULT_BRANCH` or `main`. The value itself comes from the policy reader, which now follows the declaration and reads at X. The tracking ref of X is not in the key. `check-remote-literals.sh` cannot see this reader, because it joins the ref name at run time and spells `refs\/remotes` inside a regular expression.

**Consequence.** With the clone's pointer on D and D declaring `land`, a landing on `land` that changes `annotations.grammar` leaves the key as it was. The hook serves the old value until some other key input moves. Two finders ran the function over a scratch set of refs and got the same key after `land` moved. The effect is limited to whether the hook pushes notes. `help/annotations.md@d48126ce:205` says that a move of any other branch forces no read, which is now wrong for a declared branch.

**Fix.** The finders' proposals on findings 1 and 15 were REJECTED by their skeptics, and this is the skeptics' corrected fix.

- Keep the key narrow and add the landing ref alone. When the policy is read, store in the kept item, beside `files` and `local`, the tracking ref in force, `refs/remotes/<remote>/<X>`.
- Pass that name to `readLandedRefs` as one more held target, so that its loose or packed value enters the key. D's tip is in the key already, so a changed declaration is a miss and the name is resolved again.
- Update the comment on `readLandedRefs` and the "What it keeps" paragraph of `help/annotations.md`.

The finder's fix on finding 9 was judged SOUND by its skeptic, and it is not the one to build in its simple form. That form keys on every ref under the remote while `GOV_DEFAULT_BRANCH` is unset. The suite unsets that variable, and its AC1 arms "a move of another remote branch leaves the kept answer" and "a new remote branch leaves the kept answer" (`tools/hooks/annotations-read.test.sh@24a67891:237` and `:240`) would go red.

**Left-shift gate.** An arm in the `annotations-read self-test` leg where D declares `land`: a move of `refs/remotes/<r>/land` forces a fresh read, and a move of an unrelated branch does not. Class: `content-key-omits-a-supplied-input`.

### M2 — callers drop the ladder's refusal of a bad declaration and answer from local state (findings 2, 6 and 16, each MEDIUM)

**Where.** Six readers, all named by the findings or their skeptics:

- `tools/loop/claim.py@aee856dc:150`, `derive_origin_sha`
- `tools/loop/loop_parents.py@12a2da7d:125`
- `tools/runtime/unit_holder.py@222d8f12:169`, `read_decision_registers`
- `tools/loop/loop_transition.py@f20b4e95:864`
- `tools/runtime/bindings.py@fc7c7948:652`
- `tools/unattended/unattended.sh@d91d2af1:21595`, `resolve_landed_tip`

**What is wrong.** The ladder now refuses a declaration that is malformed, or that names a branch this clone has not fetched. It does so even in a clone with one remote, where these lines could hardly meet a refusal before. The build's rule is that such a declaration is a refusal and never a fallback. These readers discard the reason and go on with local data. Three of them take only the first element of the answer, so a refusal reads as "no remote". Unit 1 fixed the four readers that fell back to a local `main` and left these.

**Consequence.** Each lasts as long as the bad declaration does.

- `claim.py` takes the newest commit of the caller's own HEAD as the origin commit of a `patch` claim and records it as `origin-sha`. A skeptic reproduced this with an unlanded commit, and nothing was printed. The docstring that unit 1 edited says HEAD is used only where the clone has no default branch.
- `loop_parents.py` reads the parent's `RUN.md` from the work tree instead of the remote's branch.
- `unit_holder.py` lists this repository's own decision refs instead of the fetched ones.
- `loop_transition.py` skips its fetch and says the witness is not here, "fetched or not". `bindings.py` skips its fetch and answers `not-local`.
- `resolve_landed_tip`, with `GOV_DEFAULT_BRANCH` set, falls to the local branch of that name.

**Fix.** The finders' proposals on findings 2 and 16 were judged INSTANCE-ONLY. They cure `claim.py` alone and leave the class standing. The proposal on finding 6 was REJECTED, because it raises on any refusal. A clone with several remotes and no declaration gets a refusal today and goes on with local data, and it must keep doing so. The class-level fix, from the three skeptics:

- In every reader above, unpack the refusal and act only when it starts with `.governance/landing-branch at `, the test that unit 1's other readers use. Every other refusal keeps today's local fallback.
- `claim.py` raises `ClaimRefused` with the text, and its docstring is corrected. `loop_parents.py` raises `ValueError` with it. `read_decision_registers` raises or prints it. `loop_transition.py` returns `(2, refusal)`. `bindings.py` surfaces it instead of a bare `not-local`.
- `resolve_landed_tip` leaves `WR_TIP` and `WR_DEF` empty on that refusal. `print_tip_note` then prints the ladder's reason.

**Left-shift gate.** One arm per reader with a two-line declaration, in the suite that already covers it, for `claim.py` with an unlanded commit in the origin's build folder. Add one arm with several remotes and no declaration whose output does not change. Class: `swallowed-delegate-reads-as-clean`.

### M3 — where the clone lacks D's advertised commit, an unread declaration is taken as none (findings 4, 8 and 12, each MEDIUM)

**Where.** `tools/unattended/lib-unattended.sh@0acf3052:2243`, in `read_declared_tip`. Its callers that go on: `tools/unattended/unattended.sh@d91d2af1:1950` with `tools/unattended/unattended.sh@d91d2af1:2000`, and `tools/unattended/check-unattended.sh@f8a14ca4:1988` with lines 3062 and 3309 to 3311. Finding 5, merged into finding 8, names the same gate line.

**What is wrong.** When the remote advertises a commit for D that this clone does not hold, `read_declared_tip` cannot read the file. It returns 0 with nothing declared, the same answer as a repository with no file. Its comment says every caller then tests for the commit and refuses. Two callers do not refuse, and keep D's name.

The state is ordinary once a branch is declared. `push-main.sh` and the driver's `print_main_changes` fetch only X, so nothing brings D's tip in after a person moves D.

**Consequence.**

- `derive_refreshed_at` prints that the remote advertises `refs/heads/<D>` and writes `refreshed-at: <D sha> · <verb> · unlisted`. The run is anchored on X, so the record names a tip of the wrong branch.
- Check 19 of the kit gate excludes the local D instead of X. Commits other builds landed on X can then be graded as this run's own. Check 15's local arm also tests against D.
- `read_advertised_head` compares D's sha with `GATE_PUSH_BASE`, which is X's tip. Both history legs widen to the whole history for a misleading reason.

Nothing says that the declaration was not read. The effect is contained: no anchor is recorded, the fact is marked `unlisted`, check 19 prints a report, and the widening fails closed. No arm covers this state under a declaration.

**Fix.** The finders' three proposals were REJECTED. Each acts whenever the commit is absent, which also happens in a repository with no declaration. That would turn the arm TOOL-dUnstuckLanding-19 AC6 red (`tools/unattended/unattended.test.sh@71d70a56:28087`) and change behaviour with no file. The skeptics' corrected fix:

- In `push-main.sh`, fetch the branch `<remote>/HEAD` points at beside `$def`, in the attended loop and in `read_tip_object`. This is H1's edit.
- In `read_declared_tip`, keep the return of 0 on an absent commit. Set a flag, `LT_UNKNOWN=1`, only where the last fetched copy of the advertised default branch holds the file, readable or not. The caller passes that tracking ref in.
- With the flag, `read_advertised_tip` empties `ADVQ_REF` and `ADVQ_SHA` and says in `ADVQ_WHY` that the advertised commit is not here, so its declaration could not be read. `derive_refreshed_at` then records `unobserved`.
- With the flag, `check-unattended.sh` empties `ADV_NAME`, so checks 15 and 19 take their existing skip and report paths.
- In `read_advertised_head`, keep the order of the comparison. Only where the commit is absent and the last fetched copy declares a branch, say that D's tip must be fetched to read the declaration.
- With no such evidence, keep today's output and the `unlisted` fact byte for byte.

The skeptic of finding 8 would instead have the gate use X, as the last fetched copy declares it, for its local fallback. This report takes the form that only withholds an answer. The gate's own comment above that read says every `refs/remotes/*` read was removed from this path because the run can write those refs.

**Left-shift gate.** Arms in the driver suite, the kit gate's suite and the pass-order suite that commit on D inside the bare remote without a fetch. Each needs one case where D declares `land` and one with no declaration whose output is unchanged. Class: `fallback-fabricates-the-passing-value`.

### M4 — the shell parser follows a declaration with a NUL byte that Python refuses (finding 10, MEDIUM)

**Where.** `tools/lib/resolve-remote.sh@6d9113e3:29`, in `read_landing_sh`, and its 12 inline copies.

**What is wrong.** Bash drops NUL bytes from a captured blob. For a file holding `la\0nd\n` the shell answered `land` with return code 0 and a bash warning. The Python twin refused the same file. Text saved as UTF-16 without a byte-order mark is accepted the same way. The ladder table in `tools/lib/resolve-python.test.sh@e84d80aa` has no such row, so the check that both parsers agree stays green. Unit 1's spec records the gap, and the by-design list does not hold it.

**Consequence.** A malformed declaration must be a refusal. Here the hooks, the lander, `run-gates` and the unattended kit follow it, while every Python reader refuses. Only a person's edit on D can write such a file, and the branch followed is the one they evidently meant.

**Fix.** The finder's proposal was REJECTED. Its length comparison cannot tell `land\0` from `land\n`, and its count puts single quotes in a block that may hold none. The skeptic's corrected fix:

- In `read_landing_sh`, keep the blob's id in its own variable. Before the capture, count the NUL bytes of the raw blob with `cat-file blob <oid> | tr -dc "\\0" | wc -c`.
- Where the count is not 0, leave `_rl_text` empty, so that the existing content refusal fires. Testing before the capture also keeps bash's warning from printing.
- Copy the block again into every inline copy.

This synthesis ran that count on `la\0nd\n`, `land\0` and `land\n`. It gave 1, 1 and 0.

**Left-shift gate.** Two rows in the ladder table of the `python resolver (behaviour + inline parity + idiom ban)` leg, a NUL inside the name and one at its end, with the row count raised to match. See the shell half red first. Class: `two-answers-to-one-question`.

### M5 — the rule that every remote read is bounded no longer sees the new one (finding 3, MEDIUM)

**Where.** `tools/unattended/lib-unattended.sh@0acf3052:2246`, the `ls-remote` in `read_declared_tip`. The rule is the `lsr_bad` loop at `tools/unattended/unattended.test.sh@71d70a56:8257`, fed at line 8284.

**What is wrong.** The rule says that every `ls-remote` goes through the bounded `observe_remote`. It greps `unattended.sh` and `check-unattended.sh` only. Unit 2 put a network read of the anchor path in the library, which the rule never reads.

**Consequence.** The arm stays green and no longer covers what it claims. If a later edit replaces the runner argument with a plain `GIT ls-remote`, then preflight, close and landed can hang without a bound. Today's call is bounded, because every caller passes a bounded runner or one that makes no call.

**Fix (judged SOUND by the skeptic).** Add `$HERE/lib-unattended.sh` to that grep. Admit only the two runner shapes, `"$1" "$2" ls-remote` inside `read_declared_tip` and `run_history_remote`. The loop reduces quoted strings to `""`, so match the admitted shape in that form or on the raw line.

**Left-shift gate.** The widened arm is the gate. See it red with the call in `read_declared_tip` changed to `GIT ls-remote`. Class: `a-helper-extraction-blinds-a-per-function-rule`.

### M6 — no arm pushes two branches through the declaration guard (finding 11, MEDIUM)

**Where.** `.githooks/pre-push@cf0ce410:779`, with the pattern at line 765. The arms are the `run_ld_push` rows of `.githooks/pre-push.test.sh@668a1416`.

**What is wrong.** Every row pushes one refspec, so the index `_ld_i` is always 0. With `_ld_at=0` in place of `_ld_at=$((4 * _ld_i))`, or with a return after the first branch, every arm stays green. No row uses a source ref that holds a space, so the pattern that reads from the right is untested as well. The ledger of unit 3's ledger records both only as probed by hand.

**Consequence.** The code reads correct today. This is the only local refusal that protects the file. A later edit that breaks the offsets would let a push of two branches change the declaration on D while the first, unchanged branch takes the verdict.

**Fix (judged SOUND by the skeptic).** Add NL3 rows that push two branches in one call. In one, an unchanged or build branch comes first and a `main` that changes the file comes second. In the other the order is reversed. Assert the `landing-declaration` token, `main` unmoved, and exactly one `ls-remote`. Add one row whose source is typed `HEAD^{/a b}`. The skeptic adds two cautions:

- Git hands the hook its refs in name order, not in the order of the command line. The reversed row needs a second branch whose name sorts after `main`.
- The build branch must already exist on the remote, or the guard skips it.

**Left-shift gate.** The new rows, in the `pre-push self-test` leg. See the build-first row red with `_ld_at=0`, and the last row red with a plain left-to-right field split.

### M7 — no arm runs the overlap probe or the lease under a declaration (finding 13, MEDIUM)

**Where.** `tools/unattended/unattended.sh@d91d2af1:7580`, `resolve_overlap_anchor`, called at lines 5227 (lease acquire) and 7597 (`--overlaps`).

**What is wrong.** The function is new and replaces the anchor read of both verbs. The `--overlaps` arms set the clone's pointer to `main` and declare nothing, so the old read and the new one give the same answer. No arm of the new block calls either verb. The ledger of unit 1 says that no arm drives the lease acquire under a declaration.

**Consequence.** The code behaves correctly. If the function went back to the direct read of `<remote>/HEAD`, every arm would stay green, and a lease acquire would judge overlaps against D. The refusal path is unchecked too.

**Fix (judged SOUND by the skeptic).** Add rows beside the `--overlaps` arms where `origin/main` declares `land` and `land` holds a path that would be shared from `main`. Assert that the path is not reported as shared. Assert that a two-line declaration prints the ladder's reason and `UNAVAILABLE` at exit 0. Add one `--lease acquire` over the same fixture, and raise the region floors.

**Left-shift gate.** The same rows in the driver suite, each seen red with the old symbolic-ref read. Class: `fixture-value-equals-the-fallback-it-must-tell-apart`.

### M8 — the playbook renderer's new refusal has no arm (finding 14, MEDIUM)

**Where.** `tools/playbook/render_playbook.py@d0f0d90a:758`, in `derive_default_branch`.

**What is wrong.** The new branch prints a refused declaration and returns an empty string instead of a local `main`. No suite calls the function. The other three readers fixed this way each gained an arm. The branch fires on the opening text of the ladder's message, so a change of that wording would switch it off.

**Consequence.** The behaviour is right today: a skeptic called the function over a two-line declaration and got the refusal and an empty string. If the branch or the wording changed, a rendered playbook would name `main` again with every suite green.

**Fix (judged SOUND by the skeptic).** Add an arm to a self-test that already loads the module, such as `tools/govkit/selftest.py`. Use a scratch repository with a local `main`, `refs/remotes/<r>/HEAD` pointed at `main`, and a two-line declaration at `refs/remotes/<r>/main`. Assert that `derive_default_branch` returns `''` and prints the refusal. Add a valid declaration that answers `land`.

**Left-shift gate.** That arm, in the `govkit selftest` leg. See the first case red with lines 758 to 760 removed. Class: `refusal-branch-with-no-arm`.

review-shape kind=diff-review round=1 intensity=full coverage=skip at=synth raw=16 confirmed=15 refuted=0 merged=1 unverified=0 blocker=0 high=1 medium=14 low=0 agents=10 out-tokens=117785 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/annotations-read.js@eba19954:211 | medium | medium | confirmed | tools/hooks/annotations-read.js@eba19954:195-233: checkHeld admits only refs/replace, HEAD's symbolic target, names ending in /<GOV_DEFAULT_BRANCH or main>, and the local branch. The kept value comes from readPolicyValue at the revision policy-shim.sh `landed` prints. That is refs/remotes/<remote>/<RR_BRANCH>, and RR_BRANCH is now the declared branch X. deriveGrammarKey hashes the HEAD file, config files and policy kit files, but nothing that moves with X. A policy change landing on X therefore leaves the key equal and the old value served. At the base the ladder answered HEAD's target, which is in the key, so this diff made it reachable. The effect is a stale annotations.grammar hint, so it is contained. The fix is unsound. Holding every remote ref breaks a stated, tested invariant: annotations-read.test.sh AC1 arms 'a move of another remote branch leaves the kept answer' and 'a new remote branch leaves the kept answer' would go red. The alternative runs the bash shim on every key derivation, which is the start this cache exists to spare. | unsound | - | class:content-key-omits-a-supplied-input |
| 2 | security | tools/loop/claim.py@aee856dc:150 | medium | medium | confirmed | tools/loop/claim.py@aee856dc:149-152 sets tip to HEAD whenever `refusal` is non-empty, and the refusal text is never printed or raised. resolve_remote returns empty remote and branch with a reason for a malformed declaration or an unfetched X. The only caller (run_claim_verb, disposition patch) then writes the HEAD-derived sha into the claim body as origin-sha, and refuses only when no commit is found. At the base the refusal arose only from remote-choice faults. The landing refusal is new here, and falling back on it contradicts the stated model and the updated docstring ('HEAD where the clone has none'). The effect is limited to a wrong provenance sha in a claim record. The fix cures this reader, but other callers still swallow the same new refusal and fall back to local state. tools/runtime/unit_holder.py@222d8f12:169 takes only [0], so a refusal reads as 'names no remote' and the local decision refs are used. tools/unattended/unattended.sh@d91d2af1:21595 resolve_landed_tip, with GOV_DEFAULT_BRANCH set, falls to refs/heads/<that branch>. | instance | - | class:swallowed-delegate-reads-as-clean |
| 3 | security | tools/unattended/lib-unattended.sh@0acf3052:2246 | medium | medium | confirmed | The lsr_bad loop in unattended.test.sh is fed by `grep -n 'ls-remote' "$SCRIPT" "$HERE/check-unattended.sh"` and never reads lib-unattended.sh. The driver's comment at tools/unattended/unattended.sh@d91d2af1:662 says every remote observation goes through observe_remote and that the source arm asserts no ls-remote appears outside it. This diff put a network ls-remote used by observe_anchor and read_advertised_tip at tools/unattended/lib-unattended.sh@0acf3052:2246, outside the scanned files. The library's earlier ls-remote belonged to the history legs' own reader, so the driver's anchor path leaving the scan is new. The new AC4 stall arm covers the current call only on the quiet-reader and preflight paths, and the source rule no longer covers the class it claims. Today's call is bounded, so there is no live hang and the effect is contained. The fix works: the library's remaining matches are comments, the already admitted `--get-url` call, run_history_remote and the `"$1" "$2"` runner call. The loop collapses quoted strings to `""`, so the admitted pattern must be matched in that form or on the raw line. | sound | C6 | class:a-helper-extraction-blinds-a-per-function-rule |
| 4 | correctness | tools/unattended/unattended.sh@d91d2af1:1950 | medium | medium | confirmed | read_declared_tip (tools/unattended/lib-unattended.sh@0acf3052:2243) returns 0 with LT_REF empty when the advertised commit is absent. read_advertised_tip therefore keeps D's ref and sha, fails its object test and returns 1 with the pair filled. derive_refreshed_at (tools/unattended/unattended.sh@d91d2af1:1997-2000) treats a filled pair as observed, prints D's ref and writes `<D sha> · <verb> · unlisted`. Spec 2 relies on each caller refusing the missing tip in its own words, and this caller records it instead. print_main_changes fetches only the ladder's branch X, so a clone lagging on D is ordinary. The record then names the wrong branch's tip, and nothing says the declaration was unread. The effect is contained: no authorization reads it, and the value is marked unlisted. The fix is unsound because emptying the pair whenever the commit is absent also hits remotes with no declaration. The existing arm TOOL-dUnstuckLanding-19 AC6 (tools/unattended/unattended.test.sh@71d70a56:28083-28087) requires `$RX_TIP · park · unlisted`, 'never unobserved', and would go red. It also breaks the rule that with no file every tool behaves and prints as before. | unsound | - | class:fallback-fabricates-the-passing-value |
| 5 | correctness | tools/unattended/check-unattended.sh@f8a14ca4:1990 | medium | - | refuted | duplicate of id=8. Same line, same mechanism: read_declared_tip returns 0 with LT_REF empty when `cat-file -e` fails, ADV_NAME stays D, and check 19 at tools/unattended/check-unattended.sh@f8a14ca4:3309-3311 falls to refs/heads/D. The mechanism is true. id=8 covers it and adds the landing path that makes it recur. The fix is unsound because it clears ADV_NAME whenever the advertised commit is absent. That also happens in a repository with no declaration, where today check 19 grades with local D excluded and check 15's local-anchor arm (line 3062) reads that ref. Both would turn into skips, against the rule that with no file every tool behaves as before. | unsound | - | - |
| 6 | correctness | tools/loop/loop_parents.py@12a2da7d:125 | medium | medium | confirmed | Read both callers. tools/loop/loop_parents.py@12a2da7d:125 and tools/runtime/unit_holder.py@222d8f12:169 take `resolve_remote(...)[0]` and drop the refusal. The new hop returns ("","","",why) for a malformed declaration, or one naming an unfetched branch, even with a single configured remote. That state could not refuse at the base unless GOV_REMOTE or branch.<x>.remote named a non-remote. loop_parents then skips `git show refs/remotes/<remote>/<branch>:...RUN.md` and silently uses the tree's copy. read_decision_registers skips its fetch and lists the local refs/gov/decisions/<slug>/ namespace. Neither prints the reason. tools/loop/loop_transition.py@f20b4e95:864 likewise skips its fetch and then says `fetched or not`; tools/runtime/bindings.py@fc7c7948:652 turns the refusal into no fetch and `not-local`. The effect is stale or missing answers while the bad declaration lasts, so it is contained. The spec's line that other callers need no edit is an assumption this contradicts, not a listed by-design item. The fix is unsound because it raises on ANY refusal. A clone with several remotes, none chosen and no declaration gets a refusal today and these callers go on with local data; they would now fail, against the rule that with no file every tool behaves as before. | unsound | C2 | class:swallowed-delegate-reads-as-clean |
| 7 | seams | tools/push-main.sh@e600754e:3031 | high | high | confirmed | Traced end to end. push-main.sh sets def=$RR_BRANCH once from the offline ladder. The attended loop's `git fetch "$remote" "$def"` updates refs/remotes/<r>/D, bringing in the declaration, then merges it and pushes D. Nothing re-reads the ladder. The pre-push hook runs resolve_remote_sh after that fetch, gets X, and matches only refs/heads/X, so main_local stays empty for the push of D. The declaration guard passes because the file's blob is equal on both sides (`_ld_new = _ld_old` continues). The hook then takes its non-default path with no bar and writes no allow record. git reports success, and check_push_allow says `landed UNGATED` and exits 4 only after the commit is on the remote, blaming a killed hook. --land has the same shape: read_tip_object fetches $def, then it pushes HEAD:refs/heads/$def. The reverse also holds: with def=X only X is fetched, so a changed or removed declaration on D is not seen. An ungated landing is the consequence, but the window is narrow: the first landing from a clone that already holds X and has not fetched D since the declaration. The fix covers the attended loop and every read_tip_object path, runs before the merge, and stops on a refusal or a changed branch. A declaration added after that fetch moves D, so the push is rejected as non-fast-forward. | sound | C3 | class:decision-re-derived-by-a-second-process |
| 8 | seams | tools/unattended/check-unattended.sh@f8a14ca4:1988 | medium | medium | confirmed | Read the code. read_declared_tip answers 0 with nothing declared when the advertised commit is absent, although its own comment says every caller then refuses. tools/unattended/check-unattended.sh@f8a14ca4:1988-1990 keeps ADV_NAME=D and sets ADV_HEAD_OK=0. Check 19 (3309-3311) then excludes refs/heads/D, so commits other runs landed on X stay in the live run's own list and can be graded as its own. Check 15 empties `b`, and check_derived_landed returns 2 for checks 6, 7, 23 and 24. The landing half is also true: push-main fetches only $def, which is X once declared, at lines 1775 and 3031. So after D moves on the remote the push-time bar lacks D's tip, where at the base the same fetch supplied it. read_advertised_head compares D's sha with GATE_PUSH_BASE, which is X's tip, before testing that the commit is here, so it widens with a `two observations disagree` reason. The effect is contained: widening and extra attribution fail closed, and check 19 reports its local-ref reading. The fix is unsound. Fetching D in push-main is right, but emptying ADV_NAME whenever the commit is absent also hits repositories with no declaration, where check 19's grading and check 15's local-anchor arm would become skips. Moving the presence test before the comparison in read_advertised_head likewise changes the printed reason with no file. | unsound | C3 | class:fallback-fabricates-the-passing-value |
| 9 | seams | tools/hooks/annotations-read.js@eba19954:211 | medium | medium | confirmed | Read tools/hooks/annotations-read.js@eba19954:195-232. With GOV_DEFAULT_BRANCH unset, checkHeld admits only the targets of the HEAD pointers, refs ending in /main, refs/replace, and the local branch where there is no remote. The cached value comes from policy.py derive_landed_revision, which calls resolve_remote. After this diff that returns the declared X, so the value is read at refs/remotes/<r>/X. X's ref is therefore an input the key lacks, and deriveGrammarKey hashes no other file that moves with X (HEAD, config, remotes and the policy kit only; a reftable clone is covered by tables.list). A fetch that moves only X leaves the key equal and the old value is served. At the base the ladder answered the pointer's target, which is in the key, so this diff made it reachable. tools/hooks is untouched by the diff. The effect is contained: a stale annotation-push mode in an advisory hook. The fix's simple form, keying on every ref under refs/remotes/<r>/ when the variable is unset, covers X whatever it is named. A move of D that edits the file already changes the key. An unexpected symbolic ref only yields no key. No other .js file under tools reads refs/remotes. | sound | C3 | class:content-key-omits-a-supplied-input |
| 10 | verification | tools/lib/resolve-remote.sh@6d9113e3:29 | medium | medium | confirmed | Re-ran the probe. For a blob `la\0nd\n`, read_landing_sh returned rc 0 with RR_LANDING=land and bash's 'ignored null byte' warning, while Python read_landing returned the 'does not hold one line naming one branch' refusal. BOM-less UTF-16 bytes for `land` were also accepted by the shell. The ladder table in resolve-python.test.sh has no NUL row. Spec 1's checklist says 'The shell drops a NUL byte Python refuses; no row covers it', which records the gap, but the by-design list does not include it and the security model says a malformed declaration must be a refusal. Contained: only a person's edit on D can write those bytes, and the branch followed is the evidently intended one. The proposed fix is faulty as written. Its length comparison allows for stripped trailing newlines, so it cannot tell `land\0` from `land\n`. Its counting form puts single quotes in a block whose header says it carries none, so that a caller may embed it in a single-quoted program. | unsound | - | class:two-answers-to-one-question |
| 11 | verification | .githooks/pre-push:779 | medium | medium | confirmed | Read every run_ld_push call in .githooks/pre-push.test.sh (2450-2477): each passes one refspec, so _ld_i is only ever 0 and `_ld_at=$((4 * _ld_i))` is never exercised at another offset. No row uses a source ref holding a space, so _ld_re's right-anchored match is untested too. The unit 3 acceptance ledger records the two-branch push only as 'Probed beside the arm'. The shipped code reads correct at .githooks/pre-push:779, so this is a coverage gap on the only local refusal for the anchor file, with no present wrong result. The fix covers the indexing and the space parsing. One caution: I probed git's hook input, and git lists refs in the remote's name order, not the command line's (pushing `main:main main:build` fed build first). The 'order reversed' row therefore needs a second branch whose name sorts after main, and that row is not red under `_ld_at=0`; the build-first row is the one that goes red. The build branch must already exist on the remote, or the guard skips it. | sound | - | gate:pre-push self-test |
| 12 | verification | tools/unattended/lib-unattended.sh@0acf3052:2243 | medium | medium | confirmed | Read lib-unattended.sh read_declared_tip: `cat-file -e "$4^{commit}" \|\| return 0` leaves LT_REF and LT_WHY empty, the same answer as 'nothing declared'. In unattended.sh read_advertised_tip, ADVQ_REF and ADVQ_SHA then stay D's while it returns 1, and derive_refreshed_at (1996-2000) prints D and records `<D sha> · verb · unlisted`. In check-unattended.sh ADV_NAME stays D and ADV_HEAD_OK is 0, so check 19 (3309-3311) excludes local refs/heads/<D>, and check 15's local arm (3062) tests ancestry against local D. The new arms cover an unfetched `land` tip, not an unfetched D tip that declares. Spec 2 accepts that an unfetched D hides the declaration on the ground that each caller refuses it, and these callers do not refuse. Contained: no anchor is recorded, the fact is marked unlisted, and check 19 prints a report. The fix is faulty: the absent-commit state is identical for an adopter with no declaration, so writing `unobserved` or dropping the ADV_NAME fallback there changes no-file behaviour, which must stay as before. The existing arm at tools/unattended/unattended.test.sh@71d70a56:28087 (TOOL-dUnstuckLanding-19 AC6) requires `unlisted` with D's sha in exactly that state and would go red. | unsound | - | class:fallback-fabricates-the-passing-value |
| 13 | verification | tools/unattended/unattended.sh@d91d2af1:7580 | medium | medium | confirmed | Read tools/unattended/unattended.sh@d91d2af1:7580 and its two callers (5227 lease acquire, 7597 print_overlaps). No *.test.sh names resolve_overlap_anchor. The --overlaps arms (test lines 1340-1400) only run `remote set-head origin main` with no declaration, and the new aNamedLanding-2 block runs preflight, close, landed and the quiet reader, never --overlaps or --lease. Preflight takes its anchor from observe_anchor, so it does not cover this function. The unit 1 ledger's last line says no arm drives the lease acquire under a declaration, and spec 1 section 7 has no arm in unattended.test.sh. Reverting the function to the direct pointer read would leave the suite green. The code itself behaves correctly, so the effect is a missing regression check. The fix drives both callers and the refusal path: a refusal sets RR_WHY, leaves ASHA empty, and reaches the UNAVAILABLE line. | sound | - | class:fixture-value-equals-the-fallback-it-must-tell-apart |
| 14 | verification | tools/playbook/render_playbook.py@d0f0d90a:758 | medium | medium | confirmed | tools/playbook/render_playbook.py@d0f0d90a:758-760 is new. `git grep derive_default_branch` finds only the definition, the DERIVE table row at 1120, the generated map and records, and no suite. The sibling prefix matches in pre-commit, runlog/model.py and routed_commits.py each have an arm. Spec 1 section 7 gives the render half of AC10 no arm. I called the function over a scratch clone with a two-line declaration: it prints the refusal and returns ''. So the behaviour is right today, but nothing would go red if the branch or the message prefix changed, and the code below it would answer local main. The proposed arm covers the only unarmed prefix match among these readers, and govkit/selftest.py already loads render_playbook.py. The fixture also needs refs/remotes/<r>/HEAD pointed at main. | sound | - | class:refusal-branch-with-no-arm |
| 15 | intent | tools/hooks/annotations-read.js@eba19954:211 | medium | medium | confirmed | readLandedRefs (tools/hooks/annotations-read.js@eba19954:200-233) holds only each remote's HEAD, the branch HEAD names, `/main` or GOV_DEFAULT_BRANCH, and refs/replace. readGrammar returns a kept value with no expiry while that key matches. The value comes from policy.py derive_landed_revision, which now follows the declaration to refs/remotes/<remote>/<X>. With D=main declaring land, a move of origin/land is outside the key, so the old annotations.grammar is served until another input moves. At the base the landed ref was the one HEAD names, which the key held, so this diff made the defect reachable. The effect is limited to whether the notes hook pushes. The recommended fix is unsound: holding every ref under the remote breaks two existing arms in annotations-read.test.sh, line 237 ('a move of another remote branch leaves the kept answer') and line 240 ('a new remote branch leaves the kept answer'), and it drops the kept answer on every fetch. The finding's alternative is the workable one. | unsound | - | class:content-key-omits-a-supplied-input |
| 16 | intent | tools/loop/claim.py@aee856dc:150 | medium | medium | confirmed | Reproduced. In a scratch clone whose refs/remotes/origin/main holds a two-line declaration and whose HEAD is one unlanded commit ahead touching memory/builds/tX, resolve_remote returned the 'does not hold one line' refusal, and claim.derive_origin_sha returned the unlanded HEAD commit without printing anything. Its caller at tools/loop/claim.py@aee856dc:336-340 writes that as origin-sha, and the guard 'no default-branch commit touches the origin's build folder' passes on it. The HEAD fallback line predates the build, but this refusal for a one-remote clone is new, so the diff made it reachable. The effect is limited to the claim's provenance field. The fix cures this site, but two other readers turn the same refusal into 'no remote' and answer from local data: tools/loop/loop_parents.py@12a2da7d:125 (`resolve_remote(root)[0]`, then the tree's own RUN.md instead of the remote tip's) and tools/runtime/unit_holder.py@222d8f12:169 (`facts.resolve_remote(repo)[0]`, then this repository's own decision refs instead of the fetched ones). | instance | - | class:swallowed-delegate-reads-as-clean |
