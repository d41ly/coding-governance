**Serves:** diff-review TOOL-aDeferredReader-1 TOOL-aDeferredReader-2 TOOL-aDeferredReader-3
**Caused-by:** TOOL-aDeferredReader-1

# aDeferredReader — Tier-2 diff review, round 4

*2026-11-30. This review reads the cumulative diff landing on main for build aDeferredReader, units TOOL-aDeferredReader-1, -2 and -3. It is the closing review after the round-3 fix pass: TOOL-aDeferredReader-1 rev-7, where `read_spec_token` reads the first five unfenced lines, and TOOL-aDeferredReader-3 rev-2. Five finder lenses ran, then skeptic batches told to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 3 spec documents were supplied as `specs`, beside the range's commit messages. The checklist had 34 items, each assigned to exactly one lens: security 7, correctness 7, seams 7, verification 7, intent 6. By design: none supplied, with no caller byDesign and no checklist block. Lens notes: none supplied, so every lens ran on the kit's generic brief.*

**Range reviewed: `78dbe002f4ca1547f88d099614e5660d4da335e5...9ee240ba5ac7cafbebb5a160738e3bddf91530a6`**

**Round: 4.**

## Verdict: BLOCKED

By item there is 1, a blocker. By raw confirmed finding there are 4: 1 blocker (id 3) and 3 medium (ids 1, 2, 4). All four findings describe one defect, so they form one item. The shipped reader gives the right answer today. The defect is that the sub-case the README cites as the fence rule's check stays green when that rule is dropped.

Review shape: intensity full, raw 4, confirmed 4, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Run integrity: lenses 5/5 returned, 0 DIED. Skeptic batches 4/4 returned, 0 DIED. 0 contradictory verdicts were demoted to unverified. 0 orphaned duplicate refutations were demoted. 0 duplicate refutations were counted as merged confirmations. 0 spurious verdicts were discarded, and there were 0 duplicates. Fixes on confirmed findings: 4 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED. Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED. Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict. Refuted findings shown: 0. Same-address pairs shown: 0. Dispositions: 34 class slugs and 231 leg names were handed, and unclassed is refuse. Every counter is zero, so this run is complete.

Twins: none. No refuted finding was shown.

The round state is NON-CONVERGENT. Prior rounds confirmed 0, 1 and 0 blockers, and this round confirms 1.

## Blocker

### 1. `carrier-fenced-header` does not red when the fence rule is dropped, yet the README cites it as that rule's check (ids 1, 2, 3, 4)

**Where:** `tools/policy/check_policy.py@fef5a8f7:4593` (the plant, with its comment at :4592), `tools/policy/README.md@ee165a22:720` (the claim). The reader it should guard is `read_spec_token`, `tools/policy/check_policy.py@fef5a8f7:758`. Spec TOOL-aDeferredReader-1 §4 (:358) and S7 describe the plant's fenced line as "the sixth line of the text".

**What is wrong:** rev-7's `read_spec_token` reads `list(tree_lib.unfenced(text))[:5]`. That is two clauses: skip fenced lines, and stop at five lines. The `carrier-fenced-header` plant is the H1, a blank line, an unparsed `PARKED` status line, `RC_CARRIES`, then a fence holding a `DEFERRED` status line. The fenced `DEFERRED` line is raw line 6. Every finder rebuilt the plant from `RC_UNIT_HEADER` and `RC_CARRIES` and ran each reading through `tree_lib.HDR_RE`:

- the shipped `list(unfenced(text))[:5]` gives None;
- with the fence rule dropped, `text.split("\n")[:5]` gives None;
- with the bound dropped, `list(unfenced(text))` gives None;
- only the rev-6 all-lines reading gives `DEFERRED`.

So the five-line bound alone keeps the plant's fenced line out. The case pins only the two clauses together, which is the rev-6 body. AC7's ledger staged only that full rev-6 revert, so it never separated the clauses. The README says each name in parentheses is "the sub-case that reds when its rule is dropped", and names `carrier-fenced-header` for "a fenced status line is not the spec's status". That claim is false. Spec-1's testing line (:504-507) lists only the five-line bound as unchecked, not the fence filter.

**Consequence:** a later edit can drop `tree_lib.unfenced` from `read_spec_token` and every fixture stays green. Take a spec whose header does not parse and that has a fenced `**Status:** DEFERRED` example within its first five raw lines. It would be read as DEFERRED again, and a key with no reader would be disposed. That is the R3-1 defect returning with nothing to catch it. `derive_landed_builds` reads through the same helper, so its landed decision is unguarded too (id 2). A dropped bound is also uncaught, so `read_spec_token` can drift from `gen_build_index.parse_spec_head` without a red.

**Grades:** id 3 takes blocker, its binding grade. This is a check documented as certifying a rule it does not check, which the rubric names a blocker. Ids 1, 2 and 4 keep their binding medium. Their skeptics graded the same defect by its contained effect: no shipped result is wrong today. The item's severity is the highest of its grades, blocker.

**Fix (all four fixes judged SOUND by a skeptic; merged here):**

1. **The fence rule (required).** Move the fenced status line inside the first five raw lines, and keep the unparsed `PARKED` header unfenced. Id 3's probed layout puts the fenced line before the carry line: `RC_UNIT_HEADER.format(2, "PARKED") + "```\n" + RC_UNIT_HEADER.format(2, "DEFERRED").split("\n\n", 1)[1] + "```\n" + RC_CARRIES`. The `DEFERRED` line is then raw line 5. The skeptic probed it read-only: the fence-blind `split('\n')[:5]` reads `DEFERRED`, and S6's reading gives None. Ids 1 and 4 offer equivalent layouts (H1, fence, `DEFERRED`, fence, `PARKED`, `RC_CARRIES`), which also work.
2. **The staged break.** The build must stage `text.split("\n")[:5]` as `read_spec_token`'s body, uncommitted, and run the case alone. It must print WRONG and exit 1. Record that run in AC7's acceptance ledger beside the existing rev-6 red.
3. **The five-line bound.** Either add a second `RC_DEFERRED` sub-case whose only unfenced `DEFERRED` header falls on the sixth unfenced line or later, stage `list(tree_lib.unfenced(text))` without `[:5]`, see it red, and cite it in the README's deferred paragraph (id 2). Or keep the README's parenthetical to the fence rule and state in the README that the bound has no check, as spec §7 already does (ids 1, 4).
4. **The prose.** Update spec TOOL-aDeferredReader-1 §4 and S7 ("the sixth line of the text") to match the new plant. If the plant is somehow left as it is, the README and spec-1's testing line must say the sub-case pins only the rev-6 all-lines reading, not the fence filter (id 4).

**Left-shift gate suggestion:** each sub-case a README parenthetical cites must have one staged-break ledger entry per clause of the rule it names. One full revert is not enough. A check over the policy README's `(sub-case)` citations against the acceptance ledgers would catch a citation with no per-clause red. The nearest existing leg is `harness arms (fail branches armed or pinned)`, which could carry a per-clause arm for `reader-coverage-deferred`. Until a gate fits, the class lives as `rule-stated-with-no-check-that-fails` in the checklist.

review-shape kind=diff-review round=4 intensity=full at=synth raw=4 confirmed=4 refuted=0 merged=0 unverified=0 blocker=1 high=0 medium=3 low=0 agents=10 out-tokens=55811 trigger=- shape=- efforts=- role-sha=-
review-round round=4 limit=- prior=0,1,0 count=1 state=NON-CONVERGENT

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/policy/check_policy.py@fef5a8f7:4593 | medium | medium | confirmed | The plant at tools/policy/check_policy.py@fef5a8f7:4593 is built from RC_UNIT_HEADER(2,'PARKED') + RC_CARRIES + a fence holding the DEFERRED status line. Its raw lines are: 1 the H1, 2 blank, 3 the PARKED status (PARKED is not in STATUS_TOKENS, so HDR_RE at tools/memory-tree/tree_lib.py@c9a2a7e8:636 does not match it), 4 Carries, 5 the fence opener, 6 the DEFERRED status, 7 the fence closer. With the fence rule dropped and the bound kept, raw[:5] stops before line 6 and gives None. With the bound dropped and the fence rule kept, unfenced() strips lines 5-7 and gives None. Only the rev-6 body, with neither clause, finds DEFERRED. So the sub-case pins only the combination of the two clauses. Yet README.md:719-723 cites it as the sub-case that reds when the fence rule is dropped. read_spec_token at :754 and this sub-case are both new in this range. The effect is a coverage gap plus a misleading README claim, and today's output is not wrong, so I grade it medium. | sound | - | class:rule-stated-with-no-check-that-fails |
| 2 | seams | tools/policy/check_policy.py@fef5a8f7:4593 | medium | medium | confirmed | This diff added both the `carrier-fenced-header` plant (tools/policy/check_policy.py@fef5a8f7:4593) and `read_spec_token`'s `list(tree_lib.unfenced(text))[:5]` (line 758). I rebuilt the plant's text from RC_UNIT_HEADER and RC_CARRIES. Its lines are: H1, blank, PARKED status, Carries, fence open, then the fenced DEFERRED status on raw line 6. I ran each reading through tree_lib.HDR_RE. The shipped reading gives None, the no-fence mutant `text.split('\n')[:5]` gives None, and the unbounded mutant `list(unfenced(text))` gives None. Only an any-raw-line read gives DEFERRED. So dropping the fence rule or the five-line bound leaves this sub-case green. Yet README.md:719-723 says `carrier-fenced-header` is the sub-case that reds when the fenced-line rule is dropped. That is a check documented as covering a rule it does not cover. The production reader is correct today, so the effect is limited to future drift going unguarded. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 3 | verification | tools/policy/check_policy.py@fef5a8f7:4592 | blocker | blocker | confirmed | The finding holds. The `carrier-fenced-header` entry at tools/policy/check_policy.py@fef5a8f7:4592-4594 is new in this diff; it does not appear in the base 78dbe002's check_policy.py. Its plant is the H1, a blank line, the PARKED status line, RC_CARRIES, a fence, the DEFERRED status line, then a fence, so the DEFERRED line is raw line 6. I rebuilt the plant from RC_UNIT_HEADER and RC_CARRIES (tools/policy/check_policy.py@fef5a8f7:4558, :4573) and ran it through tree_lib.HDR_RE with tree_lib.unfenced. The fence-blind five-line read `split('\n')[:5]` gave None, S6's read gave None, the unbounded fence-aware read gave None, and only the rev-6 unbounded raw read gave DEFERRED. So the five-line bound by itself keeps the case green and drops nothing that S6's fence rule adds. A reader that reverted to `split('\n')[:5]` would pass. That contradicts README.md:718-722, which names this as the sub-case that goes red when its rule is dropped, and the spec's S7 and section 4 prose ('the sixth line of the text'). The ledger's red run was against the rev-6 body only. By the rubric this is a check that certifies what it does not check. | sound | comment-claims-a-check-the-case-does-not-run | class:comment-claims-a-check-the-case-does-not-run |
| 4 | intent | tools/policy/check_policy.py@fef5a8f7:4593 | medium | medium | confirmed | I read tools/policy/check_policy.py@fef5a8f7:4593-4594. The plant is H1, a blank line, the unparsed PARKED status line, RC_CARRIES, an opening fence, the fenced DEFERRED status line, then a closing fence. That puts the fenced DEFERRED line on raw line 6. A reading of `text.split("\n")[:5]` never reaches line 6, so if the fence filter in read_spec_token (line 758) is dropped and the `[:5]` cut is kept, the result is still None and the sub-case stays green. The fence half of the rule therefore has no check that fails. README.md:719-723 names `carrier-fenced-header` as the sub-case that reds when this rule is dropped, and it says 'a fenced status line is not the spec's status'. Spec-1's testing line (:504-507) lists only the five-line bound as unchecked, not the fence filter. In scope: the base 78dbe002f has neither `carrier-fenced-header` nor read_spec_token, so this diff introduced both the plant and the README claim. The effect is contained to how much the fixture covers: no shipped result is wrong today, but the README misstates what is gated. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
