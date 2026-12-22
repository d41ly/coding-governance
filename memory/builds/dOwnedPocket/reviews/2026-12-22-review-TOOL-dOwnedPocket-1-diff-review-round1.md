**Serves:** diff-review TOOL-dOwnedPocket-1
**Caused-by:** TOOL-dOwnedPocket-1

# Diff review, round 1: TOOL-dOwnedPocket-1, the pocket arm reads another local branch's common-dir entry as that branch's

Tier-2 · 2026-12-22 · on `branch/vigilant-swartz-f81614` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The diff is one build commit, `e2ef995b`, and one records commit, `65391b64`: 15 files, +739/−48, DERIVED by `git diff --stat` over the reviewed range. It changes `check_pockets` in `tools/memory-tree/record_kinds.py` under rule D and adds `read_branch_pockets`, `write_fixture_commit`, the split-out `parse_record_kinds` and `derive_pocket_segments`, and the three plants pocket-foreign, pocket-owned and pocket-lingering. The merge `af391894` is the range's base and is outside the diff. Every line ref below is pinned to its blob at the reviewed sha `65391b64`: `record_kinds.py` is blob `99b9cabf`, and `tree_lib.py` is blob `8ab7c7ad`.

**Reviewed range:** `af391894ce127289108f548c93a165113f8572a4...65391b64d03ea999faf87a7a73fcd31f9a25b1ea`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. Two items are MEDIUM and two are LOW. M1 is the one defect in shipped behaviour: an unreadable merge-base registry fails open, which breaks rule D's fail-closed promise on a narrow path. Four findings report it. M2, L1 and L2 leave the shipped code correct. M2 and L1 are selftest gaps under rule D's terms, and L2 is a timeout that crashes the leg where it should print a red line.

## Review shape

Intensity **full** · raw **11** · confirmed **9** · refuted **2** · merged **0** · unverified **0** (0 uncertain) · precision **0.82**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 3 | 1 | 0 | 0 | 0 | 0.75 |
| intent | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |

Adjudicated tally by item: 4 items, 0 BLOCKER, 0 HIGH, 2 MEDIUM, 2 LOW.
Adjudicated tally by raw confirmed finding: 9 findings, 0 blocker, 0 high, 6 medium (ids 1, 2, 4, 5, 7, 11), 3 low (ids 3, 8, 9).
M1 merges ids 1, 2, 5 and 11, and M2 merges ids 4, 7 and 8. Each item's severity is the highest grade among its findings.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 7 judged sound, 0 judged UNSOUND, 2 judged INSTANCE-ONLY (ids 3 and 9), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 1, low to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 1 spec document supplied as `specs`, beside the range's commit messages.
- Checklist: 34 items acquired from `--for-diff af391894ce..65391b64d0`, split security 7, correctness 7, seams 7, verification 7, intent 6.
- By design: the caller's byDesign.
- Refuted findings shown: 2 (ids 6 and 10). Same-address pairs shown: 0.
- Twin flags: none. Ids 6 and 10 concern the acceptance ledger's seen-red line and the spec's CLOSED status. No confirmed finding describes either defect.
- Dispositions: unclassed is refuse; 34 class slugs and 258 leg names were handed.

Every count above is zero where it should be, so this run is complete.

## MEDIUM

### M1 · An unreadable merge-base registry counts as absent, so rule D fails open (ids 1, 2, 5, 11)

**Where:** `tools/memory-tree/record_kinds.py@99b9cabf:1264`, in `derive_blob_segments` nested in `read_branch_pockets`. The effect lands at `:1283-1286`. The None comes from `read_blobs_at`, `tools/memory-tree/tree_lib.py@8ab7c7ad:759-798`.

**What is wrong:** `read_blobs_at` returns None in three cases: the path is missing at the rev, the object is not a blob (a directory or a submodule), or the bytes are not UTF-8. `derive_blob_segments` parses `blobs[(rev, reg_rel)] or ""`, so all three become an empty registry and give `[]`, never None. For a merge-base, `base` is therefore `[]` when the registry exists but cannot be read. The fail-closed guard `if base is None: continue` at `:1284` never fires. `added` becomes every segment the branch declares. This contradicts the function's own docstring ("none where it does not parse") and spec section 5 step 4. It also disagrees with `read_record_kinds` (`:388-391`), which treats non-UTF-8 bytes as "does not parse".

**Consequence:** take a branch whose merge-base with HEAD holds a non-UTF-8 `record-kinds.toml`, or a directory at that path. Every segment that branch declares then exempts matching unmatched common-dir entries as "another branch's" instead of redding them. That includes segments the merge-base already declared and the lingering pocket of a deleted row, which the merge-base subtraction exists to keep red. The path is narrow: the merge-base must hold a corrupt or non-blob registry, which record-kinds would itself have redded at that commit. The exemption is printed under the branch's name and is confined to the pocket arm. Binding grade medium on all four findings. Id 1 was graded low by its finder and re-graded medium by the skeptic, and that grade stands.

**Fix (judged SOUND by the skeptic on all four findings):** tell an absent registry apart from an unreadable one on the merge-base side. Either have `read_blobs_at`, or a sibling reader, report the object kind (`read_batch_objects` already reports `missing`), or probe `git cat-file -e <sha>:<reg_rel>` when the body is None. Map a truly missing path to `[]`. Map every other None to None, so the branch adds no segment.

**Left-shift gate:** add a fixture plant, for example `pocket-unreadable-base`, whose merge-base registry holds a byte such as 0xFF and whose branch declares a segment on top of it. Expect a red naming the entry (`pocket gone` under the pocket-lingering shape). Stage the break by running the plant against the current code and observing exit 0. Record the class in the gotchas checklist. Disposition `new:unreadable-folded-into-absent`.

### M2 · The selftest cannot fail on three rule-D terms that the spec says it covers (ids 4, 7, 8)

**Where:** `tools/memory-tree/record_kinds.py@99b9cabf:1315` (the `if unmatched else ({}, [])` guard), `:1276` (`mb.returncode in (0, 1)`), `:2717` (the `want` row for pocket-owned), `:2772` (the `pocket-registered` shows lambda) and `:2793-2806` (the green-fixture checks in `run_selftest`).

**What is wrong:** the spec's New arm line says the selftest covers AC1 to AC4, but three terms have no arm that reds when the term is dropped:
- AC4 says branches are read only when some entry is unmatched, so a run where every entry matches shows `0 another branch's` and no `pocket · branches` line. The green run (plant None) checks only exit 0 and `stream-plan fence 1 graded`. `pocket-registered` checks only `pocket · stray · stray`. With the `if unmatched` guard deleted, `read_branch_pockets([])` returns no pairs and only adds a `pocket · branches` line, so every arm stays green.
- AC2 says pocket-owned still prints the `another branch's` line for `foreign`. `want['pocket-owned']` is only `('pocket owned',)`, and the if/elif chain never runs `shows` on a `want` plant. An implementation that reds `foreign` too, or that drops the exemption whenever another entry reds, passes. Only pocket-foreign's single-entry exemption is asserted.
- Spec section 5 step 4 says a branch with no shared history (merge-base exit 1) counts every segment as added. Changing `(0, 1)` to `(0,)` keeps every arm green. S2's NOT-OBSERVED list leaves this term out.

**Consequence:** this is a test gap: the shipped code behaves correctly. The perf property of reading branches only when needed, and the mixed outcome (one entry exempted, one red, in a single run), are witnessed only by the builder's one-off direct runs in the ledger. A later edit can break any of the three with the bar green. Binding grades: id 4 medium, id 7 medium, id 8 low.

**Fix (judged SOUND by the skeptic on all three findings):**
- For the green run and for `pocket-registered`, require a count line holding `· 0 another branch's ·` and no line containing ` pocket · branches`.
- For pocket-owned, add a second predicate that runs after the exit-1 check. It requires `record-kinds: pocket · foreign · another branch's · b row foreign` and a count line with `1 another branch's · 1 unmatched`. One way is to let a plant sit in both `want` and `shows`, with `shows` evaluated on red plants too.
- Either add an orphan-branch plant (b made with `checkout --orphan`, committing a registry that declares `foreign`) that must exempt `foreign`, or record merge-base exit 1 as NOT OBSERVED in the spec's S2 list.

**Left-shift gate:** stage each break in turn: delete the `if unmatched` guard, narrow `(0, 1)` to `(0,)`, and make pocket-owned red `foreign`. Observe the selftest go red under each. Disposition `class:observed-by-claim-no-arm-discharges`.

## LOW

### L1 · No fixture reaches read_branch_pockets' fail-closed branches (id 9)

**Where:** `tools/memory-tree/record_kinds.py@99b9cabf:1268-1285`: the `except OSError` return at `:1278-1279`, the `returncode in (0, 1)` filter at `:1276`, exit 1 mapped to None, and the skip of a merge-base registry that does not parse at `:1284`.

**What is wrong:** no plant enters these branches. Spec S2 marks the path NOT OBSERVED because it "reduces to BASE's red, which AC4's pocket-stray already observes". That reason does not hold. pocket-stray has no branch declaring a matching segment, so no merge-base runs and no read fails.

**Consequence:** a mutation that inverts the fail-closed choice keeps every selftest arm green. Examples are `except OSError` returning every entry as exempt, the returncode filter widened to any code, or exit 1 treated as a failure. Such a mutation turns a git failure into an exemption, the opposite of the deny-by-default rule, and only a monkeypatched one-off run in the ledger witnesses the path. The current code fails closed as written. Binding grade low.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** make `read_branch_pockets`' git runner injectable, or add a fixture plant that runs with a failing git, for example a PATH shim that makes `git merge-base` exit 128 and `git for-each-ref` fail. Assert that each read failure leaves `foreign` red with a `branches unread` line or no exemption: the OSError path, a merge-base exit outside 0/1, and a merge-base registry that does not parse. Keep the orphan plant for exit 1. Stage each break by flipping its branch. The finder's proposal cures the cited instance alone: two git-only plants, `pocket-unparsed-base` (an unparseable registry at the fork point, `foreign` must red) and `pocket-orphan` (merge-base exit 1, `foreign` exempt).

**Left-shift gate:** the failing-git plant above, with one staged break per fail-closed branch. Correct S2's NOT-OBSERVED reason in the next spec revision. Disposition `class:filter-term-no-fixture-reaches`.

### L2 · A git timeout in the branch read crashes the leg where it should print a red line (id 3)

**Where:** `tools/memory-tree/record_kinds.py@99b9cabf:1279` (`except OSError` in `read_branch_pockets`), with `run_git` at `:298-300` and the `for-each-ref` call at `:1257`, which sits outside any try.

**What is wrong:** `run_git` calls `subprocess.run` with `timeout=120` and catches nothing. A slow git raises `subprocess.TimeoutExpired`, which is not an `OSError`. The `git merge-base` calls are caught only by `except OSError`, the `for-each-ref` call is not caught at all, and `check_pockets` catches only `(RecordKindsError, OSError)`. The exception escapes through `check_record_kinds` as a traceback. The documented `pocket · branches unread` line is never printed.

**Consequence:** on a slow git, for example a large repository on a network drive, the whole record-kinds leg crashes. The gate still exits non-zero, so it does not fail open. Every other arm's output is lost, though, and the red cannot be diagnosed. Binding grade low.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** catch the timeout at its source. Make `run_git` turn `subprocess.TimeoutExpired` into an `OSError`, or into a `CompletedProcess` with a non-zero returncode and a stderr naming the timeout. Every `run_git` caller in the kit then fails closed through its existing handler: `check_writer_programs`, `read_tracked`, and the new `for-each-ref` and `merge-base` calls. Also move the `for-each-ref` call inside `read_branch_pockets`' try. The finder's proposal cures the cited instance alone: widen this one handler to `except (OSError, subprocess.SubprocessError)` and cover the `for-each-ref` call with it.

**Left-shift gate:** add a selftest arm that calls `run_git` with a tiny timeout against a command that blocks, and asserts a non-zero CompletedProcess or an OSError rather than `TimeoutExpired`. Disposition `new:subprocess-timeout-escapes-an-oserror-handler`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=11 confirmed=9 refuted=2 merged=0 unverified=0 blocker=0 high=0 medium=6 low=3 agents=10 out-tokens=62143 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/memory-tree/record_kinds.py@65391b64:1264:1264 | low | medium | confirmed | duplicate of id=2. Same mechanism, observed in the same code: in read_branch_pockets, `blobs[(rev, reg_rel)] or ""` turns read_blobs_at's None (non-UTF-8 or non-blob) into [], so `base is None` never holds and every declared segment counts as added. It fails open on a narrow path, against the docstring's promise. | sound | - | new:unreadable-folded-into-absent |
| 2 | correctness | tools/memory-tree/record_kinds.py:1283 | medium | medium | confirmed | Confirmed against the code at 65391b64. read_blobs_at (tree_lib.py) returns None in three cases: a missing object (the `missing`/`ambiguous` header), a non-blob (`body if kind == "blob" else None`), and a UnicodeDecodeError. In read_branch_pockets, derive_blob_segments does `blobs[(rev, reg_rel)] or ""`, so all three cases parse "" into []. The `if base is None` guard therefore never fires for an unreadable merge-base registry. `added` then equals every segment the branch declares, which contradicts the docstring's 'none where it does not parse'. The diff adds this function, so the defect is in scope. It is reachable only with a non-UTF-8 registry or a non-blob at reg_rel in the merge-base, and the wrong result is limited to unmatched entries whose segment that branch declares: a stray pocket goes un-redded. That is a real fail-open with a contained effect. | sound | - | new:unreadable-folded-into-absent |
| 3 | correctness | tools/memory-tree/record_kinds.py:1279 | low | low | confirmed | Confirmed at 65391b64. run_git (record_kinds.py:296-299) calls subprocess.run with timeout=120 and catches nothing, so a slow git raises subprocess.TimeoutExpired, which is not an OSError. In read_branch_pockets, the `git merge-base` calls inside the try are caught only by `except OSError`. The for-each-ref call sits outside any try, and check_pockets catches only (RecordKindsError, OSError). A timeout therefore escapes as a traceback instead of the documented 'pocket · branches unread' line. These calls are new in this diff. The gate still exits non-zero, so the effect is diagnosability only. | instance | - | new:subprocess-timeout-escapes-an-oserror-handler |
| 4 | seams | tools/memory-tree/record_kinds.py:1315 | medium | medium | confirmed | I read run_selftest at 65391b64. For plant None its only content check is `stream-plan fence 1 graded`. `shows` holds pocket-foreign's line and nothing for pocket-owned, and `want['pocket-owned']` is just ('pocket owned',), which any red line naming it satisfies. So none of these mutations reds a selftest arm: dropping `if unmatched else ({}, [])` at :1315, which only adds a `pocket · branches` line and leaves the result alone; turning `(0, 1)` at :1276 into `(0,)`; or a pocket-owned run that also reds `foreign`. The spec's AC4 states the no-plant terms (`0 another branch's`, no `pocket · branches` line), and AC2 states the `another branch's` line for foreign. Its New arm line says the selftest covers AC1 to AC4, but those terms were only checked by direct runs in the ledger. Step 4 states merge-base exit 1, and S2's NOT-OBSERVED list leaves it out. The gap is in the tests only: the shipped code behaves correctly, so the effect is contained. | sound | filter-term-no-fixture-reaches | class:observed-by-claim-no-arm-discharges |
| 5 | seams | tools/memory-tree/record_kinds.py:1264 | medium | medium | confirmed | I read tree_lib.read_blobs_at's docstring and code at 65391b64. It returns None when the rev lacks the path, when the object is not a blob, and when the bytes are not UTF-8. derive_blob_segments at :1264 folds that None into `""`, which parses as an empty registry and gives [] rather than None. So for an unreadable merge-base registry, the `if base is None: continue` check at :1284 never fires, and every segment the branch declares counts as added. That contradicts the docstring and spec section 5 step 4, which say a merge-base registry that does not parse adds nothing. An entry that lingers on a branch is then exempted under that branch's name instead of redding. This is fail-open on a narrow path: the merge-base must hold a corrupt or non-blob registry, a registry the --check would itself have redded at that commit. The exemption is also printed by name, so the effect is contained. | sound | - | new:unreadable-folded-into-absent |
| 6 | verification | memory/builds/dOwnedPocket/build/2026-12-22-build-TOOL-dOwnedPocket-1-1-acceptance-ledger.md:44 | medium | - | refuted | The record does not certify a red that never happened. The seen-red line states the method itself: at e2ef995bf9, read_branch_pockets was patched to return no pair. That staged break is exactly what the spec's own New arm line names ("the staged break is `check_pockets` with the branch read returning no pair"). The by-design note covers this monkeypatched observation. Red sha == green sha is the tree's convention: 416 of the 473 seen-red lines at 65391b64 have the same sha twice. The departure from AC5's two-commit wording is recorded, not hidden. Deviation 1 states that no commit holds the plants beside BASE's body for AC5's red sha, and the ledger's AC5 bullet records AC5 as owed. `Follow-through: usage spec-revised` is a `usage <key>` value from HYGIENE.md's deviation grammar, not a claim that the spec was revised, and under that grammar a spec departed from by a deviation record stays at its frozen revision. | unsound | - | - |
| 7 | verification | tools/memory-tree/record_kinds.py:1315 | medium | medium | confirmed | At 65391b64 check_pockets:1315 reads branches only when `unmatched` is non-empty. In run_selftest, the plant=None run is checked only for rc==0 and the `stream-plan fence 1 graded` rows line. The `pocket-registered` lambda (:2772) checks only `pocket · stray · stray`. Nothing asserts that the `pocket · branches` line is absent or that the count reads `0 another branch's`. Yet spec AC4 names both, its Red-when includes 'the arm reads branches while every entry matches', and the §7 New arm line claims the selftest covers AC4. If the guard is dropped, read_branch_pockets([]) returns ({}, [branches line]) and every run stays green. The consequence is contained: a perf property and an overstated coverage claim, not a wrong verdict. | sound | - | class:observed-by-claim-no-arm-discharges |
| 8 | verification | tools/memory-tree/record_kinds.py:2717 | low | low | confirmed | The `want` row for pocket-owned (:2717) requires only rc==1 and a red containing 'pocket owned'. The if/elif chain in run_selftest never evaluates `shows` for a plant in `want`, and `shows` has no pocket-owned entry. So AC2's second half, the `another branch's` line for `foreign` in the same run, is unchecked, although the New arm line claims the selftest covers AC2. Only pocket-foreign's single-entry exemption is asserted, so an implementation that drops the exemption in a mixed run would stay green. The effect is a test gap, with no wrong behaviour in the current code. | sound | - | class:observed-by-claim-no-arm-discharges |
| 9 | verification | tools/memory-tree/record_kinds.py:1279 | low | low | confirmed | The cited code, read_branch_pockets :1268-1285, is confirmed: the `except OSError` branch, the returncode-in-(0,1) filter, exit 1 mapped to None, and a merge-base registry that does not parse being skipped. None of the plants reaches these paths. pocket-stray has no branch declaring a matching segment, so no merge-base runs. Spec S2 itself marks the path NOT OBSERVED, and its reason (it 'reduces to BASE's red, which pocket-stray observes') does not hold, since pocket-stray never enters these branches. The current code does fail closed as written, so this is a missing guard against a future mutation, with contained effect. | instance | - | class:filter-term-no-fixture-reaches |
| 10 | intent | memory/builds/dOwnedPocket/spec/2026-12-22-spec-TOOL-dOwnedPocket-1.md:3 | high | - | refuted | By design under this repository's build protocol. The builder instruction (tools/workflows/unattended-unit.js:205 and instructions.toml:4439) says: "The spec is the design and you edit it only in its status header." Where spec and code disagree, each mismatch is recorded as a deviation record whose Follow-through is the fixed `usage spec-revised`, and "no spec revision and no re-dispatch happens before your commit". HYGIENE.md:797-807 makes deviation records the way to depart from a spec once its code has started, and the as-built view renders from those records. So an unchanged rev-1 body is not a broken promise of a rev-2: `usage spec-revised` is a usage key, not a pending edit. Every departure the finding lists is recorded. Deviation 1 departs from Rollout, AC1 and AC5: one commit replaces two, and the red-at-BASE run happened in the working tree. Deviation 2 re-pins AC7 to 2.202 at af391894. Deviation 3 covers FIXTURE_POCKETS and derive_blob_segments. Replacing AC5's red sha with a staged break observed under a monkeypatched read_branch_pockets is exactly what the harness's BY DESIGN note accepts. AC5's Red-when (a red sha where pocket-foreign was not observed red) is also not met: the ledger records pocket-foreign exiting 1 at e2ef995b under that staged break. | unsound | criterion-asserts-what-its-own-command-cannot-show | - |
| 11 | intent | tools/memory-tree/record_kinds.py:1264 | medium | medium | confirmed | Observed in record_kinds.py@65391b64. In read_branch_pockets, the nested derive_blob_segments calls parse_record_kinds(blobs[(rev, reg_rel)] or ""). tree_lib.read_blobs_at, unchanged from base, returns None for a body that is not UTF-8 and for a non-blob object, the same value it returns for a missing path. So a merge-base registry that is not UTF-8 parses as empty: base == [], not None, and the `if base is None: continue` guard never fires. Every segment the branch declares then counts as added and exempts the matching entry. That contradicts the function's own docstring ("none where it does not parse") and read_record_kinds:388-391, which treats non-UTF-8 bytes as 'does not parse'. It fails open, including for a lingering pocket the merge-base subtraction exists to keep red. This diff introduced it. The path is very narrow: it needs a merge-base commit whose registry is not UTF-8 or is not a blob, and record-kinds would have redded that commit. The effect is limited to one common-dir entry going unflagged, so it is graded medium. | sound | - | new:unreadable-folded-into-absent |
