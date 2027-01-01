**Serves:** diff-review TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3 TOOL-aNamedLanding-4
**Caused-by:** TOOL-aNamedLanding-1

# aNamedLanding: Tier-2 closing diff review, round 2

Tier-2 · 2026-12-29 · adversarial fan, full: 5 finder lenses (`gov-reviewer`), 3 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). This round reads the fold of round 1 and not the build again. The fold is `2274bab2a3` (H1, M1, M2, M4, M6, M7 and M8 of round 1) and `46379bd37a` (M3 and M5). The range also holds unit 4, `b4dc9adb52`, which is new: two rows of `DEFINITION_SNIFF` in `tools/lexicon/lexicon.py` for PHP's modifiers. Every line ref in the items is pinned to its blob at the reviewed sha `c6aaa36d`. The refs in the appendix are the finders' own.

**Reviewed range:** `2569c1d0bf821017668d6f2924cbd96cda6ef869...c6aaa36de414ef0403dd31c41fafc432cf7f9205`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or high. The 3 confirmed findings make 2 items: 1 MEDIUM and 1 LOW.

In this report D is the remote's own default branch and X is the branch that D's `.governance/landing-branch` names.

- **M1: round 1's M2 repair stops short of two readers.** `bindings.read_binding` now says why it fetched nothing, and two of its callers drop that reason.
- **L1: round 1's H1 repair prints a sentence that is false on a retry.** The lander stops correctly, but it can say that nothing was merged when an earlier attempt of the same run did merge.

Both items lose or misstate a diagnostic. In neither does a wrong push, a wrong pass or a wrong anchor follow. No finding was confirmed against unit 4.

## Review shape

Intensity full, raw 3, confirmed 3, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 2 items, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 3 findings, 0 blocker, 0 high, 1 medium (id 2), 2 low (ids 1 and 3).
Every finding keeps its binding grade. An item takes the highest grade among its findings.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 0 judged sound, 1 judged UNSOUND (finding 3), 2 judged INSTANCE-ONLY (findings 1 and 2, each curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 4 spec documents were supplied as `specs`.
- Checklist: 6 items, each assigned to exactly one of 5 lenses: security 2, correctness 1, seams 1, verification 1, intent 1.
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 0 class slugs were handed as this run's checklist, and 262 leg names were read from `tools/gate-legs.json`. The class name used below is a bug-class record on file.

The caller states four things about what was run. Each new arm was seen red and green by a direct run. The gate legs of each commit were run green but for records. Two whole landings ran end to end over `46379bd37a`. The held self-test suites and the full bar were not run, so no suite verdict stands behind this report.

This synthesis ran no gate, no self-test and no probe. It read the cited code at the reviewed sha. The probe results in M1 are the skeptics'. L1 rests on reading alone: neither its finder nor its skeptic ran it.

## MEDIUM

### M1 — two callers of `read_binding` still drop the ladder's refusal (findings 1 and 2, LOW and MEDIUM)

**Where.**

- `tools/runtime/session_node.py@e454b522:158`, in `resolve_act` (lines 148 to 163). Line 163 is the bare `unresolved` answer.
- `tools/runtime/act_binding.py@3d6d6e89:240`, in `read_act_facts`.
- `tools/runtime/act-binding.js@66d8635d:123`, which writes the denial from what `read_act_facts` returns.

**What is wrong.** Where D's declaration is malformed, or names a branch this clone has not fetched, `bindings.read_binding` fetches nothing. Since the fold it returns `not-local` with the ladder's reason in `why`. `derive_act_verdict` and `bindings.py --read` print that reason. The two callers above do not.

- `resolve_act` tests `source` alone. With no act record tracked here it answers `unresolved`. With a tracked record of a session that is not local it answers `not-local: node unknown`.
- `read_act_facts` copies `source` and `epoch` alone.

Both skeptics reproduced this over the kit's own fixture with a two-line declaration pushed to `main`. `test_declaration_refused` (`tools/runtime/selftest.py`, line 1631) drives neither caller, so it stays green.

**Consequence.** `session_node.py show <act>` prints a bare `unresolved` and exits 1, the same answer as for an act that exists nowhere. A fetch could have answered `not-local: node <x>`. The act guard denies the call as `stale epoch: the act's binding reads not-local`, which points a person at the wrong repair. The effect is contained: the verb still fails, the guard still denies, and nothing passes wrongly. Both callers printed the same before this range. What is new is a repair of the class that does not reach them.

**Grades.** Finding 1 keeps LOW and finding 2 keeps MEDIUM. They are one defect: both name the same two callers.

**Fix (both proposals were judged INSTANCE-ONLY; this is the skeptics' class-level fix).**

- In `resolve_act`, test `held.get("why")` directly after the `local`/`ref` return and before the `malformed` or recorded-act branch, and raise `Refused(held["why"])` there. `main()` prints it and exits 2. Neither `unresolved` nor `not-local: node unknown` then hides the refusal.
- In `read_act_facts`, carry `why` in the `binding` dict, only where it is set.
- In `act-binding.js`, append `b.why` to the `not-local` denial where it is present. Leave that text unchanged where it is absent.

The finders' proposals cure the cited instance alone. Finding 2's raises just before the `unresolved` return, which leaves the recorded-act branch dropping the reason. Finding 1's carries `why` in `act_binding.py` and does not change the denial, which is built from `b.source` only.

The undeclared case is safe. `read_binding` sets `why` only for a refusal that opens with `.governance/landing-branch at `, so several remotes with none chosen still set none.

**Left-shift gate.** Checks in `test_declaration_refused`, which the `runtime selftest` leg runs, each seen red first over today's callers:

- `resolve_act` with no act record refuses with the ladder's reason;
- `resolve_act` with a tracked record of a session that is not local refuses the same way;
- `read_act_facts` carries `why`, and the denial text names `.governance/landing-branch`;
- with several remotes, none chosen and no declaration, both callers answer as they do today.

Class: `swallowed-delegate-reads-as-clean`, the class round 1 gave the findings of its M2.

## LOW

### L1 — the lander says nothing was merged after an earlier attempt merged (finding 3, LOW)

**Where.** `tools/push-main.sh@6130e6fd:1793`, and the same words at lines 1784 and 1789, all in `check_landing_branch`. `help/landing.md@d6f57d7b:90` makes the same promise.

**What is wrong.** All three refusals say `Nothing was merged or pushed`. That holds on the first attempt only. The attended loop calls the check after the fetch of every attempt (`tools/push-main.sh@6130e6fd:3060`). Attempt 1 may already have made the reconcile merge at line 3064, and the mint, steps and regen commits. If its push loses a race to the commit on D that adds the declaration, the `race)` arm only raises `attempt` and drops no commit. Attempt 2 then fetches the declaration and stops here, with the commits of attempt 1 still on the checked-out branch.

`--prepare`, `--land` and `--prepared` reach the same check through `read_tip_object`. The skeptic found that `--land` under `verdict.tree` build-tip can also merge in attempt 1 and stop in attempt 2. That merge sits on the run's own branch, not on the local default branch.

**Consequence.** No wrong push happens, and `Nothing was pushed` stays true. A person is told that the tree is untouched while it holds a merge made for a branch that is no longer the landing branch. They may carry those commits to X without knowing it.

**Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix).**

- In all three messages, replace `Nothing was merged or pushed` with words that hold on every attempt and in every mode, and that need no attempt number. For example: `Nothing was pushed; any merge an earlier attempt of this run made is still on the checked-out branch`.
- Do not name `$def` as the place of those commits. Under `--land` it would be wrong.
- Change `help/landing.md` line 90 to say that the lander stops before it pushes anything, and that a merge made by an earlier attempt of the same run stays on the checked-out branch.
- Update any assertion in `tools/push-main.test.sh` that matches the old text. This synthesis found none: rows 117 to 123 match other parts of the messages.

**Left-shift gate.** A retry arm in the `push-main self-test` leg, seen red first. A pre-push stand-in pushes a commit that adds `.governance/landing-branch` to the remote's `main` during attempt 1. The run must exit 2 on attempt 2, push nothing, and print no claim that nothing was merged while HEAD has moved. Rows 117 to 123 cover attempt 1 alone.

review-shape kind=diff-review round=2 intensity=full coverage=skip at=synth raw=3 confirmed=3 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=2 agents=9 out-tokens=74271 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=1 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/runtime/session_node.py@e454b522:163 | low | low | confirmed | Reproduced by a direct run over bindings.build_bindings_fixture with a two-line .governance/landing-branch pushed to main. read_binding returned source not-local with `why` = '.governance/landing-branch at refs/remotes/origin/main does not hold one line naming one branch...'. `session_node.py show act-0a1b2c3d4e5f` in the same clone printed only `unresolved` and exited 1. act_binding.read_act_facts returned binding {'source': 'not-local', 'epoch': None}, with no reason. The code agrees: resolve_act (tools/runtime/session_node.py@e454b522:158-163) reads only `source`, and tools/runtime/act_binding.py@3d6d6e89:239-240 copies only source and epoch. On scope: session_node.py is unchanged in this diff and printed the same line at the base. What this diff added is the `why` key and a repair of this class that stops short of two direct callers, and the review context asks for exactly that, so I do not refute it as pre-existing. Low, because only a diagnostic is lost: the exit stays 1 and the act hook still denies, so nothing passes wrongly. The fix is judged 'instance'. Raising Refused in resolve_act cures the cited verb, since main() prints it and exits 2. Carrying `why` in act_binding.py's dict has no effect alone, because tools/runtime/act-binding.js@66d8635d:123 builds its denial from b.source only and would still say 'stale epoch: the act's binding reads not-local'. | instance | C2 | class:swallowed-delegate-reads-as-clean |
| 2 | verification | tools/runtime/session_node.py@e454b522:158 | medium | medium | confirmed | Reproduced at c6aaa36d with the kit's own fixture and a pushed two-line declaration. bindings.read_binding returned not-local with `why` '.governance/landing-branch at refs/remotes/origin/main does not hold one line...'. session_node.resolve_act returned ('unresolved', None), and act_binding.read_act_facts returned binding {'source':'not-local','epoch':None}. Both are identical to the undeclared case, so the reason is lost. session_node.main prints a bare `unresolved` and exits 1. tools/runtime/act-binding.js@66d8635d:123 denies as `stale epoch: the act's binding reads not-local`, with no reason. The consumers' behaviour is the same at the base, but `why` is new in this fold and the M2 repair claims the reader no longer drops the refusal. This is a class cured in one place and left in another, which the round asks for, so I do not refute it as pre-existing. Spec 1 line 189 names act_binding.py only to explain why read_binding does not raise; it does not declare the drop by design. test_declaration_refused covers neither consumer. The effect is contained: the guard still denies and nothing passes wrongly, but the diagnosis is misleading. The fourth consumer, tools/runtime/commit_keys.py@ec2c6cc8:267, also reads only `fields`, but its callers print derive_act_verdict's line with the reason beside it, so it is not a silent drop. On the fix: raising just before the `unresolved` return leaves the preceding branch of resolve_act standing. Where an act record is tracked here but its session is not local, that branch still answers `not-local: node unknown` with the reason dropped, although the skipped fetch could have named the node. | instance | C4 | class:swallowed-delegate-reads-as-clean |
| 3 | intent | tools/push-main.sh@6130e6fd:1793 | low | low | confirmed | Read at c6aaa36d, not run. All three refusals of check_landing_branch (tools/push-main.sh@6130e6fd:1784, 1789, 1793) say 'Nothing was merged or pushed'. The attended loop (3053-3207) calls the check after the fetch on every attempt. Attempt 1 may already have run `git merge --no-ff $remote/$def` (3064) and the mint, steps and regen commits (3090, 3119, 3147) on the checked-out default branch. The `race)` arm (3197-3200) only prints and increments `attempt`; the only resets in the loop go to HEAD, so they drop no commit. A commit on D that adds the declaration during attempt 1's gate makes derive_push_failure answer `race`. Attempt 2 then fetches it and stops here with attempt 1's commits still on the branch, so 'Nothing was merged' is false for the run. help/landing.md:90 makes the same promise. Neither the function nor its messages exist at base 2569c1d0, so this is in scope, and no by-design item covers it. 'Nothing was pushed' stays true and behaviour is correct, so only the wording is wrong: low. On the fix: the function is shared through read_tip_object with --prepare, --land and --prepared. Under verdict.tree build-tip, --land also makes its merge in attempt 1 (write_prepared_merge) and can stop here in attempt 2. The proposed addition for attempt > 1, that the commits are 'on $def', would be false there, because that merge sits on the run's own branch and the local default branch is never written. A `refenced` retry can also reach attempt 2 with no commit made, so 'the commits an earlier attempt made' may name none. | unsound | - | gate:push-main self-test |
