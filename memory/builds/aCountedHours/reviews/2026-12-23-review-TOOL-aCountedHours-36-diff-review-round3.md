**Serves:** diff-review TOOL-aCountedHours-36 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39
**Caused-by:** TOOL-aCountedHours-36

# Diff review, round 3: TOOL-aCountedHours-36 to 39, the repairs of round 2

Tier-2 · 2026-12-23 · on `branch/focused-bell-ce5720` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Three second fix passes repair the eight items round 2 confirmed. This round judges those repairs, not the four units again:

- **Unit 38's pass:** check 23 at the close finds the run's own line without a remote, and asks the commit check's whole status rule about a sibling unit.
- **Unit 39's pass:** the recovery texts name the run's own tree, and start the check that no return carries.
- **Unit 37's pass:** the suite checks what the owner line of a check's copy holds.

Line refs are pinned to blobs at the reviewed sha `1ad01ac7`.

**Reviewed range:** `9c0639a9f7f14017a4c40c303908d633a27edaff...1ad01ac7b87b6eed13fe59bd6c72e19eafa0244a`. **ROUND 3.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. One item is HIGH and should be fixed before the build closes.

- H1: check 23 still counts a write the commit check admitted, where the holder's defer row was staged and landed inside the pass commit itself.

Two items are MEDIUM:

- M1: where one unit has two specs in a build, check 23 releases a path that the commit check holds.
- M2: the commit that recorded round 2 overwrote two existing bug-class records, and their older instances and gate link are gone.

H1 and M1 are both in the status rule that unit 38's pass added to check 23. No finding was confirmed against the new walk to the run's own line, the recovery texts or the owner-line tests.

## Review shape

Intensity **full** · raw **5** · confirmed **3** · refuted **2** · merged **0** · unverified **0** (0 uncertain) · precision **0.60**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| verification | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

The 3 confirmed findings form **3 items**, one finding each.

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 2 MEDIUM · 0 LOW** (3 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH · 2 MEDIUM · 0 LOW** (3 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 2 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY (it cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 5, high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: supplied for security, correctness, seams, verification and intent.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 5 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 71 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 15, correctness 14, seams 14, verification 14, intent 14.
- By design: the caller's byDesign, and 2 invariants from the checklist's by-design block.
- Shown to synthesis: 2 refuted findings and 1 same-address pair. Id 2 is a twin of id 4, noted under H1. Id 3 is a twin of nothing confirmed.
- Dispositions: unclassed is `refuse`. 71 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded.

H1 and M1 were confirmed from source and by running the shipped functions in memory with git stubbed. No skeptic replayed either over a whole git history.

## HIGH

### H1. Check 23 misses a defer row that lands inside the pass commit (id 4)

- **Where:** `tools/unattended/check-unattended.sh@413251c0:4609` (`scan_held_writes`). The rule it should match is `read_open_passes`, `tools/unattended/unattended.sh@38a77cea:20034`.
- **What is wrong:** a deferred unit holds no paths. Both checks establish that from the unit's spec status and from its defer row in the run-state file `RUN.md`. The commit check reads `RUN.md` from the working tree. Check 23 reads it at P, the state of the run's line just before the write landed. For a pass built in the run's own tree, P is the parent of the pass commit. A defer row that is only staged when the pass commits is in the working tree and not at P.
- **How a run gets there,** with a unit built alone in the run's own tree:
  1. X is dispatched declaring `p`, and leaves no pass commit. Its spec is committed as DEFERRED.
  2. `--rescope --act defer X` adds the defer row and only stages `RUN.md`.
  3. Y is dispatched, and its pass commit writes `p` without declaring it. The commit check admits `p`, because X is deferred.
  4. That commit also carries the staged `RUN.md`, as `tools/unattended/VERBS.template.md@3f1f233f:1444` says every pass commit does.
  5. At the close, X's spec reads DEFERRED at P but its defer row is not there. Check 23 says `p` was `declared by X`.
- **Seen:** the skeptic ran the shipped functions in memory, with X's spec DEFERRED at P. With the row present at P the path is free. With the row absent it is held. The commit check's own test, over rows that hold the defer row, answers deferred.
- **Not rescued by the older lookup:** check 23 also ends a released unit's window at its release. Here the release is Y's own commit, which is not in P's history, so X still counts as open.
- **Consequence:** `UNDECLARED_WRITE_BUDGET` is 0, so one such write fails check 23. The write is already committed, so an unattended run can neither repair it nor land. This is the consequence round 2's H1 had. `help/parallel-passes.md` also says that a write the commit admits is not counted at the close. The path is narrow: the spec must be committed as DEFERRED before the row, with no records commit between the row and the pass. This repo's defers are usually carried by records commits.
- **Not a documented limit:** the function's header names only a status read from an uncommitted spec. Deviation 48 states the read at P and does not name this gap.
- **Twin:** id 2 (seams, refuted) describes the same read at P against the working tree, and is flagged here as a twin. Its example also leaves the spec status uncommitted, which is the header's documented limit, and it was refuted as by design and pre-existing. It is not counted.
- **Fix (judged SOUND by the skeptic):**
  1. Where the pass commit is on the run's own line, so that `_lp` is `$1^`, read the run-state file from the pass commit itself with `git show "$1:$6"`. That is the content the commit check saw.
  2. Keep `$_lp:$6` for a pass merged from its own tree. `pass-tree.sh` refuses a changed `RUN.md` on such a branch.
  3. Keep a failed read holding every path.
  4. Move the failing-git stub at `tools/unattended/check-unattended.test.sh@13ae0de1:4674` with the change. It matches `show $_h38_p^:memory/builds/tRun/RUN.md` and must match the pass commit's own object. The verdict it pins stays the same.
- **Left-shift gate:** one more history beside the deferred one in `tools/unattended/check-unattended.test.sh`, in the `unattended kit gate` suite.
  - Commit unit 2's spec as DEFERRED first, then append its defer row without committing it.
  - Run `--check-commit` for unit 1 writing unit 2's path, and expect exit 0. Then commit everything together.
  - Expect `check 23 UNHELD ARCH-tRun-1` and no `check 23 FAILED`, on the branch and on the prepared merge.
  - See it red on the shipped code first. The existing deferred history commits the row before the pass, so it cannot catch this.

## MEDIUM

### M1. Two specs of one unit: check 23 releases on any of them, the commit check reads the first (id 1)

- **Where:** `tools/unattended/check-unattended.sh@413251c0:4602` (`read_unit_statuses`) and the release `case` at `tools/unattended/check-unattended.sh@413251c0:4618`. The same fault is in the window-release lookup at `tools/unattended/check-unattended.sh@413251c0:4752`. The rule to match is `load_spec_facts`, `tools/unattended/unattended.sh@38a77cea:8734`.
- **What is wrong:** when a build holds two specs of one unit, the commit check and `pass-tree.sh --merge` take the status of the first spec by path. If that spec has no Status line, the unit still holds its paths. Check 23 collects one status per spec, drops a spec that has none, and releases the unit if any status reads CLOSED, WONTDO, or DEFERRED with a live defer row.
- **Seen:** the finder ran the shipped functions in a scratch repo. With a READY first spec and a DEFERRED or CLOSED second one, the path came out free. The skeptic fed the shipped reader two specs of one unit and got both statuses. It also saw the reader drop a first spec that had no status.
- **New or old:** the any-match for CLOSED and WONTDO was there before. The DEFERRED release is new in this range, and so is the header's claim that the rule is the commit check's own.
- **Consequence:** a path the commit check refuses is reported at the close as `UNHELD` and not counted, so the close no longer catches a commit made with `--no-verify`. The effect is contained. The commit check must have been bypassed, the write is still printed, and no build in this repo holds two specs of one unit today. `--new-spec` refuses a second spec, but no gate was found that refuses one written by hand.
- **Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY):** make both places in check 23 read the first spec by path.
  1. In `read_unit_statuses`, print a unit once, on first sight of its id, whether or not that spec has a status. An empty status then matches no release arm, and the unit holds.
  2. In the window-release lookup, take `dsst` from that same reader at HEAD, read once per record, and not from any matching row of the README units region. Release nothing where that first status is empty, or is neither terminal nor deferred.
- **Alternative (also the skeptic's):** close the class at its source with a gate that refuses two tracked specs of one build whose H1 carries the same unit id.
- **What the finder's proposal leaves open:** it is step 1 alone, so it cures the cited instance only. The README region has one row per spec, so a unit with two specs can still have its window ended by the second one, and a later write is then never compared with it.
- **Left-shift gate:** arms in `tools/unattended/check-unattended.test.sh` with a READY first spec and a second spec of the same unit.
  - Give the second spec DEFERRED with a defer row, then CLOSED.
  - For each, commit the release before the dispatch, then inside the window.
  - Every time, `--check-commit` must refuse and check 23 must print `declared by ARCH-tRun-2`. See each red on the shipped code first.

### M2. Recording round 2 overwrote two existing bug-class records (id 5)

- **Where:** `memory/gotchas/invariant-held-on-one-admission-path.md@45572a8e:3` and `memory/gotchas/comment-claims-a-check-the-case-does-not-run.md@72aad10c:3`, both rewritten by commit `da96a93f02`.
- **What is wrong:** that commit says it adds the two classes round 2 found. Both records already existed, the first since `b4c4b2bbaf` (2026-10-12) and the second since `4007204bb3` (2026-11-04). It replaced their text instead of adding an instance to each.
- **What was lost:**
  - The first record lost its instances from aPairedSlots, dClosedLoop and dRenderedAnchor. It also lost `gate: run-gates turnstile`, the note that names arm 46, and the remedy of listing every admission path in an audit.
  - The second lost its dFairHearing instance and its notes on the fix and the gate.
- **Consequence:** the review checklist selects a class by the paths its record cites. `gotchas.py --for-paths tools/run-gates/run-gates.sh` no longer lists the first class, and the same command for `tools/policy/check_policy.py` no longer lists the second. A reviewer of either file is not handed a class that already bit there. The effect is contained: the checklist is advisory, the turnstile gate still runs, and the old text is in git.
- **Grade:** MEDIUM, the skeptic's binding grade. The finder graded it high.
- **Fix (judged SOUND by the skeptic):**
  1. Restore both files from `9c0639a9f7`, with their original `description`, `cause`, `language`, `from` and `gate` keys. The second file never had a `gate` key.
  2. Append round 2's item to each as one more instance: M3 to `invariant-held-on-one-admission-path`, L2 to `comment-claims-a-check-the-case-does-not-run`.
  3. Render `memory/gotchas/INDEX.md` again.
  4. Confirm with `gotchas.py --for-paths` that `tools/run-gates/run-gates.sh` and `tools/policy/check_policy.py` select their classes again.
- **Left-shift gate:** the step that writes a `new:` class refuses a slug that already has a file under `memory/gotchas/`, and says to add an instance there instead. The check in the review harness cannot see this case. `checkDisposition` (`tools/workflows/tier2-review.js@8a49653a:4502`) compares a `new:` slug only with the slugs handed to that run, so an existing class that was not handed passes as new.

## Order of repair

1. H1 and M1 together. Both change how `scan_held_writes` learns a sibling's status, and their arms go into the same block of the same suite. Raise that suite's assertion floors by the assertions added.
2. M2 on its own. It touches records only. Restore the two files before any further class is written from this report.

review-shape kind=diff-review round=3 intensity=full at=synth raw=5 confirmed=3 refuted=2 merged=0 unverified=0 blocker=0 high=1 medium=2 low=0 agents=11 out-tokens=112988 trigger=owed shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=6,2 count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/check-unattended.sh@413251c0:4602 | medium | medium | confirmed | The mismatch is real. I fed the shipped `read_unit_statuses` a stubbed git-grep output, not a real repo. It printed `T-t-2=READY T-t-2=DEFERRED T-t-3=CLOSED`: one pair per spec, and T-t-3's first spec, which has no Status line, was dropped. The `case` in `scan_held_writes` then releases a unit if any of its pairs is CLOSED, WONTDO, or DEFERRED with a live defer row. The commit check goes `read_sibling_declarations` -> `load_spec_facts` -> `read_open_passes`. It uses SPEC_PATH, where the first path wins (tools/unattended/unattended.sh@38a77cea:8734), and treats an empty status as not terminal. So it holds a path that check 23 reports UNHELD and does not count. In scope: the base's `read_closed_units` already had the any-match for CLOSED/WONTDO, but it kept a DEFERRED sibling as held. The DEFERRED release is new in this diff, and the header now says the rule is the commit check's own. The documented limits name only an uncommitted spec status, not this case. The path is narrow. The text of check 21 (`doc.hygiene#the-check-catalog-all-in-tools-memory-tree-check-memory-hygiene-sh-this-file-is-the-prose-home`) says a build holds one spec per unit, `--new-spec` refuses a second spec with the same H1, and my scan found no duplicate in the tracked builds. I found no gate that enforces it on a hand-written spec. The commit check must also have been bypassed, and the write is still printed as UNHELD. The effect is therefore contained. The proposed awk works on the same input: it printed `T-t-2=READY T-t-3= T-t-4=CLOSED`, which holds the first two units. It leaves one instance of the class in the same check. The window-release lookup (`for dss in CLOSED WONTDO DEFERRED` over `id_rows "$ds_units"`) also takes any matching row of the build README. The generator renders one row per spec with a status header, so two specs give two rows. When the release was committed inside the window, a READY+DEFERRED or READY+CLOSED sibling with no pass commit has its window ended there. A later write is then never compared with it. | instance | two-answers-to-one-question | class:two-answers-to-one-question |
| 2 | seams | tools/unattended/check-unattended.sh@413251c0:4608 | high | - | refuted | Covered by the by-design list, and pre-existing. The mechanism is real as read: read_sibling_declarations loads spec status and RUN.md from disk, while scan_held_writes reads both at P. But the scan_held_writes header block (tools/unattended/check-unattended.sh@413251c0:4563) already states the limit: `WHAT THIS DOES NOT SEE: a status the commit check read from an uncommitted spec.` In the finding's input, X's DEFERRED (or CLOSED) status is uncommitted when the commit check runs and rides in Y's pass commit, so X reads INPROGRESS at P. That is this limit exactly, so the claim that no function header lists it is wrong. The task's by-design list says not to report limits in that header. The behaviour is also not introduced by this diff. At base 9c0639a9 the same header line stands (line 4562), and scan_held_writes there calls read_closed_units at the same $_lp. A CLOSED flip riding in the pass commit was therefore held in the same way, and a deferred sibling was held whatever commit carried its defer. The diff only narrows the held set, for a defer committed before the pass; the bundled case keeps its base verdict. The reverse case (a re-dispatch riding in Y's commit) needs a --no-verify commit that bypasses the commit check. The fix, judged separately, reads statuses and RUN.md at $1 only when _lp is `$1^`. That matches the tree the commit check saw, and merges, which pass-tree.sh makes only from a clean tree, stay at P. I saw no caller it breaks. A status left unstaged on disk would remain unseen, which no committed-history reader can cure. | sound | two-guards-one-question-two-answers | - |
| 3 | verification | tools/unattended/check-unattended.test.sh@13ae0de1:4970 | medium | - | refuted | PRE-EXISTING, so out of scope. The defect itself is real. The arms at lines 4970, 4980 and 4999 source only lib-unattended.sh. read_attribution_tokens (tools/unattended/lib-unattended.sh@185f0c6d:1911-1914) returns 2 when no `resolve_python` function is declared, and neither the library nor this suite declares one. My read-only probe with the bare library on c8b9151ca8 printed 'found no python launcher', rc=2 and an empty build_commit answer. The same build_commit call after sourcing unattended.sh printed c8b9151ca81a281e5c707e68dedbc08ca35e41eb. So by reading, the three `same` assertions compare an empty answer with a real sha and fail. I did not run the suite. The diff neither introduced this nor made it reachable. At base 9c0639a9 the same three arms stand unchanged at lines 4910, 4920 and 4939, with the same bare-library source. The missing-launcher return comes from 3d335c77be (TOOL-dDeclaredLoop-23), and this diff does not touch lib-unattended.sh, unattended.sh or commit_trailers.py. The launcher test comes before commit_trailers.py is used, so the arms fail at the same statement with or without the new `cp`. The finding says the commit message presents the added file as the whole cure. The message and the fixture comment claim only that without the file check 23 graded nothing. That holds for check 23, because check-unattended.sh defines its own resolve_python at line 150. The fix brief and the round-2 review do not name the build_commit arms, so this is not an incomplete repair of a confirmed item. The finder also says the failure predates the diff. It is worth filing as a separate item, because the full suite will fail on these arms. Fix: sourcing the driver supplies resolve_python. Sourcing it does not declare _BC_MEMO, so the undeclared half of the memo arm still holds. The reader's token walk uses `git log`, so it should not disturb the arm's rev-list count. I probed the driver-sourced call and the memo on this repo, not the three arms themselves. | sound | - | - |
| 4 | intent | tools/unattended/check-unattended.sh@413251c0:4609 | high | high | confirmed | Read from the shipped code. scan_held_writes takes the rows from `git show $_lp:$6`, and `_lp` is `$1^` for a pass on the run's own line. The commit check goes check_commit_message -> read_sibling_declarations -> read_open_passes -> check_unit_deferred, over the working-tree RUN.md. verb_rescope ends in park plus stage_or_fail, so it only stages the row. tools/unattended/VERBS.template.md@3f1f233f:1444 says every pass commit carries that file. The shipped order for a unit built in the run's own tree asks for no records commit first; that step is given only for worktree passes. I re-ran the shipped read_unit_statuses, scan_held_writes and check_unit_deferred in memory, with GIT, resolve_landing_parent and check_path_held stubbed and the spec DEFERRED at P. Defer row present at P: held=[] free=[work/p]. Defer row absent at P: held=[work/p (declared by T-t-2)] free=[]. check_unit_deferred over the rows with the defer row: rc=0, so the commit check admits the write. The older release lookup does not rescue it. dsr2 would be the sibling's own pass commit, which is not in P's history, so the window still counts as open. The budget of 0 then fails the run over committed history. I did not replay a whole git history. Scope: the base also answered held here, but this diff added the read at P as the H1 repair, and its header claims the commit check's status rule. So this is a defect in that fix, not a repeat of H1. The header's documented limit covers only a status read from an uncommitted spec, not an uncommitted defer row. Deviation 48 states the read at P but not this gap. The path is narrow: the DEFERRED spec must be committed before the row, no records commit may fall between, and the sibling must write that path undeclared. This repo's history shows defers usually carried by records commits. Hence high, not blocker. Fix: the pass commit's RUN.md holds the staged row the commit check read, so reading it there on the run's own line gives the same answer, including for a staged re-dispatch row. A pass merged from its own tree keeps the read at P, and pass-tree.sh refuses a changed RUN.md on such a branch. A failed read still holds every path. The remaining sibling case, a spec status uncommitted at the commit check, is the documented limit. One existing arm must follow the change: the failing-git stub in check-unattended.test.sh matches ` show $_h38_p^:memory/builds/tRun/RUN.md `, and must match the pass commit's own object instead. The verdict it pins does not change. | sound | - | class:two-guards-one-question-two-answers |
| 5 | intent | memory/gotchas/invariant-held-on-one-admission-path.md@45572a8e:3 | high | medium | confirmed | Observed in the diff and re-run. Commit da96a93f02, inside the range, rewrites both files in place (git status M, not A), though its subject calls them 'the two classes it found'. git log shows the first record since b4c4b2bbaf (2026-10-12) and the second since 4007204bb3 (2026-11-04). The first lost its aPairedSlots, dClosedLoop and dRenderedAnchor instances, `gate: run-gates turnstile`, the arm 46 note and the audit-column remedy. The second lost its dFairHearing instance, fix and gate note. I built the records from both revisions with the catalogue's own build_record and selectable functions. At base the first selects on tools/run-gates/run-gates.sh and the second on tools/policy/check_policy.py; at head neither does. gotchas.py --for-paths at head lists neither class for its path. INDEX.md drops the first class from 5 anchors to 2. The fix brief does not name either class. No by-design note or deviation item handed to me covers it. Graded medium, not high: the loss is in an advisory review checklist, the turnstile gate itself still runs, and the old text is recoverable from git. The fix is sound: restoring the base text brings back the anchors and the gate link, and appending the new instances keeps the new anchors selecting. The proposed refusal also covers the cause, because checkDisposition in tools/workflows/tier2-review.js refuses a `new:` slug only when it is one of the slugs handed to that run, so an existing class that was not handed passes as new. | sound | - | new:new-record-overwrites-the-one-of-its-name |
