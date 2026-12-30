**Serves:** diff-review TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-1

# aForeignRunner — Tier-2 diff review, round 1

*2026-12-30. The subject is three fixes to the checks behind three red legs of the remote-ci bar, and the merge that joined them to main. Unit 1: `tools/memory-tree/record_causes.py` judges a native cause only where the clone holds a session binding of the build's node, and names and counts the rest as not judged. Unit 2: `tools/check-wiring.sh` asks once per run whether the write gate is wired, and `tools/gate-lint/fork-count.sh` pins `HOME`. Unit 3: `build_commit` gains two opt-in caches, and `check-brief-recorded.sh` reads its store misses in batches. The merge `caeab0181a` keeps main's `Gov-Session` trailer read beside unit 1's rule. Citations carry the blob at the reviewed head.*

**Range reviewed: `b30fe3e1e63ac5a1b5c9ce1489ff3841f7c5f0ca...caeab0181a46fbae54ffd5b41ad96ad32c34dde9`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or HIGH.
Two MEDIUM items are live defects.
M1: a batch whose `awk` or `grep` dies part-way can give a unit a wrong answer, where unit 3 promises a single read instead.
M2: the merge commit carries a stale generated list, seven rows short, and its own check reports them.
M3 is an existing test arm in the runtime kit that unit 1's new answer left unable to fail.
M4 to M7 are rules that are right in today's code and that no arm can see broken.
The four LOW items are two missing arms, one stale spec and one wrong line in the code index.
Ten of the twelve fixes were judged sound, and the two judged instance-only carry the skeptic's class-level fix below.

## Review shape

Intensity full, raw 12, confirmed 12, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

**Adjudicated tally.** By item: 0 BLOCKER, 0 HIGH, 7 MEDIUM, 4 LOW, 11 items. By raw confirmed finding: 0 blocker, 0 high, 7 medium, 5 low, 12 findings. Every finding keeps its binding grade. Finding 11 is LOW inside a MEDIUM item, because it reports the same defect as finding 2.

| item | severity | findings | subject |
|---|---|---|---|
| M1 | MEDIUM | 1 | a record batch cut inside its last row is taken as a whole answer |
| M2 | MEDIUM | 2, 11 | the merge dropped seven rows from the pending-purpose list |
| M3 | MEDIUM | 3 | the intake drain arm passes whether or not its key resolves |
| M4 | MEDIUM | 4 | no plant fails when a node is read past a binding's header |
| M5 | MEDIUM | 5 | no plant reaches the `Gov-Session` trailer read |
| M6 | MEDIUM | 6 | no plant reaches the claim branch of `derive_cause_node` |
| M7 | MEDIUM | 7 | the cost arms of unit 3 count `git` and nothing else |
| L1 | LOW | 8 | the `_WG` reset has no arm |
| L2 | LOW | 9 | the CR branch of the `opened:` read has no arm |
| L3 | LOW | 10 | unit 1's spec describes behaviour the merge changed |
| L4 | LOW | 12 | a trailing comment became another function's recorded purpose |

**Run integrity.** Lenses 5/5 returned, 0 died. Skeptic batches 4/4 returned, 0 died. Contradictory verdicts demoted 0, orphaned duplicate refutations demoted 0, duplicate refutations counted as merged 0, spurious verdicts discarded 0, duplicates 0. Fixes on confirmed findings: 10 judged sound, 0 judged unsound, 2 judged instance-only, 0 none proposed, 0 not judged. Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded. Unverified findings: 0 answered uncertain, 0 with no usable verdict.

**Inputs.** No lens notes were supplied, so every lens ran on the kit's generic brief. Three spec documents were supplied. The checklist held 74 items over the range `b30fe3e1e..caeab0181a`, each assigned to exactly one lens: security 15, correctness 15, seams 15, verification 15, intent 14. By design: the caller's list. Dispositions: `none` was refused, 74 class slugs were handed and 262 leg names were read from `tools/gate-legs.json`.

**Roles.** Finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.

**Twins.** No refuted finding and no same-address pair was shown, so there is none to flag.

**Order of the fixes.** Fix L4 before M2, because both end in the same render of the pending list.

## MEDIUM

### M1 — a record batch cut inside its last row is taken as a whole answer

**Findings:** 1 (medium).

**Where:** `tools/unattended/check-brief-recorded.sh@e0555638:810`, in `read_unit_batches`, with the printer `UNIT_AWK`, whose `printf` is at line 774, and the closing `grep` at line 801.

**What is wrong.** The function's contract is that a batch cut short sets nothing for that unit, and the loop then makes its single read.
The `r*)` arm sets `U_CLAIM` and `U_ROW` as soon as it sees any line that starts with `r`.
`UNIT_AWK` prints nothing after that row to show it is whole, the closing `grep` adds a missing newline, and the pipeline's exit status is never read.
The size framing guards only a short `git cat-file` answer, not an `awk` or `grep` that dies part-way through a write.
The skeptic dropped the last 10 bytes of `awk`'s output and got a well-formed row ending `memory/buil`, which the reader stores. (PINNED 2026-12-30)

**Consequence.** A row cut in its path grades `nopath`, and one cut in its hash or id grades `badhash`.
One cut right after `r` reds a conforming unit as `norow`, or exempts it as `prebuilt` where a commit before the anchor names it.
On a node with a store the wrong outcome is written and served again on later runs.
It takes a killed filter or a failed write, so the path is narrow, and the per-unit pipeline this replaced had a similar exposure.
The new arms break only the `git` side of each batch, so none of them can see it.

**Fix (judged sound).** Print a terminator after the row in `UNIT_AWK`, for example `e%s\n` with the unit number, and admit `e` in the `grep` class.
Hold the row in a local at `r*)`.
Set `U_CLAIM` and `U_ROW` and queue the path only at an `e*)` line whose number equals `_k`.

**Left shift.** Add an arm to `tools/unattended/check-brief-recorded.test.sh` that puts an `awk` shim first on `PATH`, cuts the output inside the last `r` line, and requires the leg's output to equal the unbroken run.

### M2 — the merge dropped seven rows from the pending-purpose list

**Findings:** 2 (medium), 11 (low).

**Where:** `memory/project/code-purpose-pending.txt@6c9667ae:690`. The cause is the `merge=ours` rule at `.gitattributes:184`.

**What is wrong.** Main added seven rows for `memory/builds/dIndexedDesign/build/2026-12-29-build-TOOL-dIndexedDesign-14-design-pilot.py`: `derive_slice`, `measure_confirmed`, `measure_spec_kb`, `print_history`, `print_scores`, `read_cases` and `read_git`.
The merge kept the branch's copy of the list, which has none of them, and kept main's file, whose seven functions still have no docstring.
The list was not rendered again over the merged tree.
`code_enrich.py --measure` at `caeab0181a` prints all seven, and they are its only difference from the committed list.

**Consequence.** `code_enrich.py --check` compares the list both ways with what HEAD measures, so it reports seven findings on the merge commit.
Main was consistent before the merge, so a build meant to turn the bar green adds a red until the list is rendered.
The effect is contained: `tools/playbook/kit.toml` registers the file as rendered at each landing, and `memory/guides/SESSION-KICKOFF.md` orders the render in the next records commit.

**Fix (judged sound).** Run `python tools/playbook/code_enrich.py --write` over the merged tree, commit the list, and confirm that `code_enrich.py --check` reports 0 findings.
The seven rows should return beside the branch's three new ones.

**Left shift.** The check exists: `tools/playbook/kit.toml` gives the population to the leg `playbook render selftest`.
What is missing is the step before it, so extend the kickoff rule from a pass commit to a merge of the default branch: render each `merge=ours` file in the merge commit itself.

### M3 — the intake drain arm passes whether or not its key resolves

**Findings:** 3 (medium).

**Where:** `tools/memory-tree/record_causes.py@cd0e8a3a:518`, read by `run_case_drain` at `tools/runtime/intake.py@c4a84319:779`.

**What is wrong.** The arm `AC4 the README opened on it naming a planted intake key passes` calls `check_causes(root)` and asserts that no red names `fCaused`.
Its fixture clone holds no session binding, so under unit 1's rule an intake key that does not resolve is not judged and gives no red.
The unjudged causes are held only in `g["unjudged"]`, and this caller passes no `g`.
The skeptic rebuilt the fixture with no `.intake` file and got no finding for `fCaused`.
Before this diff the same call redded.

**Consequence.** The arm is the runtime kit's proof that a drained root's intake key resolves from `<git-common-dir>/requests/*.intake`.
A regression in `read_intake_keys`, in the registry's native row or in the requests path now goes green there.

**Fix (judged sound).** In `run_case_drain`, write a session binding whose header says `node: f` under `.git/gov/session-bindings` before the call, and add a sibling README on an unplanted key that must red.
Passing `g = read_grading(root)` and asserting that `g["unjudged"]` is empty also works.
See the arm red with the `.intake` write removed.

**Left shift.** The sibling README is the gate: it is the case that must red, so the arm cannot pass on an unjudged cause again.

### M4 — no plant fails when a node is read past a binding's header

**Findings:** 4 (medium).

**Where:** `tools/memory-tree/check-memory-hygiene.test.sh@9463474d:3995`, over `read_binding_nodes` at `tools/memory-tree/record_causes.py@cd0e8a3a:387`.

**What is wrong.** The arm's comment, the unit 1 spec's AC1 and its section 7 all say that `cause-not-local` goes red on a node read past a header.
It cannot.
Every binding the plant writes has a header `node:` line before the card's `node:` line, and the reader takes only the first match.
With `itertools.takewhile` replaced by a pass-through, `cause-not-local` and `cause-malformed` both still exit 0 with `PASS`.
The seen-red record lists five breaks, and this is not one of them.

**Consequence.** The rule that the card is never read has no check that can fail, while the suite and the spec say it has one.
If the bound is dropped, a binding with no header `node:` line takes its node from the card, and that clone brings back the false reds this unit removes.
The shipped code is right, and `build_header` always writes the line, so the effect is contained.

**Fix (judged sound).** Add a fourth `CAUSE_STATES` case: a binding with no `node:` line in its header and `node: f` in its card, expected to give the same result as `none`.
The state writer must learn to leave the header line out.

**Left shift.** The new state is the gate, in the leg `memory-hygiene self-test`.
See it red with the `takewhile` removed, and add that break to the seen-red record.

### M5 — no plant reaches the `Gov-Session` trailer read

**Findings:** 5 (medium).

**Where:** `tools/memory-tree/record_causes.py@cd0e8a3a:371`.

**What is wrong.** The merge keeps two answers to a foreign session: main's, that a `Gov-Session` trailer of a commit HEAD reaches resolves it, and unit 1's not-judged rule.
No memory-tree fixture or plant makes a commit with that trailer.
The one other fixture, `35 AC8` in `tools/runtime/selftest.py`, names a session that also has a binding in the same clone, so the trailer read changes nothing there.
With the trailer read removed, both cause plants still pass.

**Consequence.** The missing fixture is older than this diff, but its cost is new.
At the base a broken trailer read redded the real tree in a foreign clone, and now the not-judged rule turns that red into a count with exit 0.
All 20 session causes in the real build READMEs are named by reachable trailers, so this is the live path on CI.
A clone that holds a binding of the build's node would still red.

**Fix (judged sound).** Add a commit carrying `Gov-Session: <session>` to a fixture, and require that session's cause to resolve under `none` and `own`: no not-judged line, no causes red, and its record reached.
Use a separate plant or a separate session, because the trailer on `CAUSE_SESSION` inside `cause-not-local` would contradict that plant's count of 3 and its door refusal.

**Left shift.** The new plant is the gate, in the leg `memory-hygiene self-test`.
See it red with the union at line 371 removed.

### M6 — no plant reaches the claim branch of `derive_cause_node`

**Findings:** 6 (medium).

**Where:** `tools/memory-tree/record_causes.py@cd0e8a3a:503`.

**What is wrong.** `read_drained_roots` grades a claim's `content-key:` through `check_graded_cause`, under a name of the form `claims/<slug>`.
`derive_cause_node` has a branch that strips that prefix to find the build's node.
The skeptic wrapped the function and ran four plants: it was called 20 times and never with a `claims/` name.
No memory-tree test and no plant contains `content-key`.

**Consequence.** Claims are the third population unit 1 changes.
If the prefix strip breaks, the node reads as `c`, a clone on the build's own node stops judging its claims, and a clone holding a node `c` binding falsely reds them.
Every plant stays green.
The shipped branch is right today.

**Fix (judged sound).** Add to `cause-not-local` a cached claim at `refs/gov/remote/claims/fKeyed`, dated on or after a build-claim root-until, whose content-key is an intake key that does not resolve.
Expect it not judged under `none` and `other`, and red under `own`.
The plant's expected counts of 3 and the matching suite lines move with it.

**Left shift.** The claim is the gate, in the leg `memory-hygiene self-test`.
See it red with the prefix strip removed.

### M7 — the cost arms of unit 3 count `git` and nothing else

**Findings:** 7 (medium).

**Where:** `tools/unattended/check-brief-recorded.test.sh@566b7a52:1159`. The pass-order arm has the same gap at `tools/unattended/check-pass-order.test.sh@008fa66e:1207`.

**What is wrong.** Unit 3's goal is no process per unit, and spec 3's section 7 says the arm covers AC3, which is red on any process per unit.
The arm's stub logs only `git` calls, so two regressions pass it.
One is a per-unit `awk "$CLAIM_AWK"` or `grep | tail` put back beside the kept answers.
The other is a leg that stops opting in to the `_BC_CANDS` map: the walk then visits every commit in bash and starts no extra `git`.
The pass-order arm counts only `git show --name-only` and misses the same two.
`memory/project/fork-ceilings.txt` has no row for either leg, and AC3 and AC6 ran only from scratch files that were not kept.

**Consequence.** By spec 3's own table the walk is 723 s of the 1979 s cold run, its largest part, and it can come back with every arm green. (PINNED 2026-12-30)
The first sign would be the CI leg over its ceiling again, which is the failure this build exists to fix.
Outcomes stay right, so the effect is contained to cost.

**Fix (the skeptic's class-level fix).** Cover both legs.
For brief-recorded, add a `fork-count.sh` arm over two fixture sizes that requires equal totals.
For pass-order, add a `fork-count.sh --sites` arm that requires no `lib-unattended.sh` site to grow with the unit count, because its whole total grows per unit by design (AC6).
For each leg, also assert from a cold run's xtrace that `build_commit` took the candidate-map branch (`_bc_map=1`, `_BC_AT_OK=1`) and visited only the unit's candidates.
The finder's proposal, equal fork counts and a map check for brief-recorded alone, cures only the cited instance.

**Left shift.** The four arms are the gate, two in each leg's suite.

## LOW

### L1 — the `_WG` reset has no arm

**Findings:** 8 (low).

**Where:** `tools/check-wiring.sh@bf5a9910:1449`.

**What is wrong.** The line `unset _WG; _WG=""` stops an exported `_WG` from answering for the run.
No suite sets `_WG`.
Spec 2's AC4 states this check and was observed once by hand, and section 7 names no arm for it.

**Consequence.** If the reset is removed or moved below the arms, an exported `_WG=yes` reports a gate that is not there, and `_WG=no` hides a wired gate that lacks its skill.
The suite stays green either way.
The reset works today, and the name is an unlikely one to export.

**Fix (judged sound).** Add one arm to `tools/check-wiring.test.sh` beside the `RQ5 AC9` case: run `_WG=no HOME="$_nohome" chk --check` over the wired fixture and require the `UNWIRED  skill` line.

**Left shift.** The arm is the gate, in the leg `check-wiring self-test`.
See it red with the reset removed.

### L2 — the CR branch of the `opened:` read has no arm

**Findings:** 9 (low).

**Where:** `tools/unattended/check-brief-recorded.sh@e0555638:653`.

**What is wrong.** The new bash read of `opened:` hands a value ending in a CR to the old `sed | head` pipeline, so each platform keeps its answer.
Every README fixture in the suite is written with LF, and the only CRLF fixture converts a `RUN.md`.

**Consequence.** If the branch is dropped, a CRLF README on Windows fails the date pattern, and its whole build is counted under `skipped_cutoff` instead of graded.
The branch is right today, and this repository pins its records to LF, so only an adopter could hold such a file.

**Fix (judged sound).** Add an arm with a CRLF README over a unit that has no brief row.
Compare the leg's output with what the old pipeline gives for that value on the running platform: graded where `sed` drops the CR, skipped where it keeps it.

**Left shift.** The arm is the gate, in `tools/unattended/check-brief-recorded.test.sh`.
It goes red on Windows if the branch is dropped.

### L3 — unit 1's spec describes behaviour the merge changed

**Findings:** 10 (low).

**Where:** `memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-1.md@6b7dac2b:182`, sections 4 and 6, against `tools/memory-tree/record_causes.py@cd0e8a3a:498`.

**What is wrong.** The merge changed what a session cause resolves against and what its refusal says, and the spec stayed CLOSED at rev-1 with no deviation record.
AC3 states the output as `this node holds no session <id>`, and the code adds `, and no commit HEAD reaches names it in a Gov-Session trailer`.
AC4 says a fresh clone lists each build README whose cause is a session, and a session named by a reachable trailer now resolves there and is not listed.
Section 4 never mentions the trailer rule.

**Consequence.** Two criteria do not match the reviewed code, and the ledger's evidence, `5 cause(s) not judged`, was taken at `cfaf8d46`, before the merge.
The tool is right, and its docstring, README and help page were updated, so only the record is stale.

**Fix (judged sound).** File a deviation record for the merge and fold it at rev-2.
Add the trailer rule to the section 4 table, change AC3 to `prints a line opening with ...`, and change AC4 to `lists each native cause that no trailer HEAD reaches resolves`.
Then take the AC4 reading again in a fresh clone at the merged sha and update the ledger.

**Left shift.** No leg re-runs a closed unit's criteria, so this goes to the class checklist: a merge that changes a closed unit's behaviour owes that unit a deviation record.

### L4 — a trailing comment became another function's recorded purpose

**Findings:** 12 (low).

**Where:** `tools/check-wiring.sh@bf5a9910:1449`, read by `derive_source_purpose` at `tools/playbook/code_enrich.py@071f0fc5:96`.

**What is wrong.** The `_WG` reset ends in a trailing comment and sits directly above `read_tree_listing()`.
`derive_source_purpose` counts any comment on the lines above a definition as its header, so the code index now gives `read_tree_listing` the purpose of `_WG`.
The diff holds a second case: at `tools/unattended/check-brief-recorded.test.sh@566b7a52:1090` the trailing comment of `write_commit()` becomes the purpose of `write_state()`.

**Consequence.** The index holds a wrong purpose, and `read_tree_listing` left the pending list as if it had been documented.
Nothing changes at run time.

**Fix (the skeptic's class-level fix).** Make `derive_source_purpose` count only whole-line comments as a header block.
Then run `code_enrich.py --write`, which returns `read_tree_listing`, `write_state` and any older case to the pending list.
The finder's proposal, moving the `_WG` line away from the function, cures only the cited instance.

**Left shift.** Add an arm to the `code_enrich.py` selftest with a trailing comment on the line above an undocumented shell function, and require `no header comment`.

review-shape kind=diff-review round=1 intensity=full coverage=skip at=synth raw=12 confirmed=12 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=7 low=5 agents=10 out-tokens=86657 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=3 prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/unattended/check-brief-recorded.sh@e0555638:810 | medium | medium | confirmed | I ran the file's own UNIT_AWK over one whole object, then dropped its last 10 bytes before the closing grep. The output was a newline-terminated `rx brief · item TOOL-a-1 · reason 0123456789ab memory/buil`. In read_unit_batches the `r*)` arm sets U_CLAIM and U_ROW on any line starting with `r`. Nothing after it checks completeness, and the pipeline status of `_l=$(...)` is never read. The grading loop then takes U_ROW because U_CLAIM is set, so no single read is made. That breaks the function's stated contract, 'cut short sets nothing for that unit', and the 'never a wrong answer' intent. The size framing guards only the git side. It is reachable only when awk or grep dies or fails a write mid-stream. The old per-unit pipeline had a similar exposure to a killed filter, so the effect is contained: medium. The fix works. A terminator carrying the unit number, compared whole against `_k`, rejects every cut, including one inside the number. The second batch already checks object-id length, and read_commit_paths discloses its own separate limit. | sound | - | class:one-row-of-a-partial-run-read-as-the-whole-run |
| 2 | seams | memory/project/code-purpose-pending.txt:690 | medium | medium | confirmed | Row counts re-run: 0 at 391f0ab1, 0 at 9e9a5889aa, 7 at b30fe3e1, 0 at caeab0181a. The design-pilot blob is 07707dbc1e at both main and the merge. I ran the read-only `code_enrich.py --measure` at HEAD caeab0181a and diffed it against the tracked list. Exactly the seven design-pilot rows are measured and undeclared, with no other difference. run_check compares the two both ways as a declared set, so it reports seven findings on this commit. The cause is `.gitattributes:184`, merge=ours. SESSION-KICKOFF says to render this list in the next records commit, and playbook/kit.toml registers it as rendered at each landing. The staleness is therefore expected to be repaired, but it is real at the reviewed sha and was not present on main. Contained, so medium. `--write` re-renders from the measurement and cures all seven rows. Of the other merge=ours files, those main changed (holds-now.md, routed-debt.txt) did take main's change in the merge. | sound | - | gate:playbook render selftest |
| 3 | seams | tools/memory-tree/record_causes.py@cd0e8a3a:518 | medium | medium | confirmed | I rebuilt the run_case_drain fixture with write_fixture 'drain', the build-readme row, and fCaused naming 0a1b2c3d4e5f with no .intake file planted. check_causes gave no finding for fCaused, and g['unjudged'] held ('memory/builds/fCaused/README.md','0a1b2c3d4e5f'): ('intake-key','f'). After I added a session binding with `node: f`, the same tree reported 'caused-by 0a1b2c3d4e5f does not resolve: this node holds no intake-key'. At the base, read_drained_roots called check_cause_target directly, so the unplanted key redded there. The arm at tools/runtime/intake.py@c4a84319:779-785 calls check_causes(root) without `g` and asserts only that fCaused is not red. It therefore passes whether or not the key resolves, and this diff made it so. It is a test arm that no longer checks its claim, not a product fault: medium. The fix works, as the probe shows the binding restores judgement. A search of tools/ found intake.py to be the only caller of check_causes outside its own kit. | sound | - | class:fixture-passes-by-finding-nothing |
| 4 | verification | tools/memory-tree/check-memory-hygiene.test.sh@9463474d:3995 | medium | medium | confirmed | I re-ran both cause plants with record_causes' itertools.takewhile replaced by a pass-through. cause-not-local and cause-malformed both still returned rc 0 and 'PASS · every state'. check_cause_plant always writes a header `node:` line before the card's `node:` line, and read_binding_nodes takes only the first match, so the header bound is never exercised. Spec AC1 'Red when', section 7 and the suite comment at line 3995 all say a node read past the header goes red. The seen-red record lists five breaks and this is not one of them. A probe binding with no header `node:` line and a card line `node: f` read {'f'} with the bound dropped and an empty set with the real code, so the case is discriminating. The effect is contained: the shipped code is correct, and build_header always writes a `node:` line, so a header without one is unusual. The fix cures it: under the proposed state, dropping the bound makes the clone judge node f and reds the plant. The state writer must learn to omit the header node. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 5 | verification | tools/memory-tree/record_causes.py@cd0e8a3a:371 | medium | medium | confirmed | No memory-tree test file contains Gov-Session, and the plants only match the refusal wording. I replaced the session members with the binding stems alone, with no trailer read, and cause-not-local and cause-malformed both still passed. In runtime/selftest.py '35 AC8', the trailer's session SN_S2 also has a binding in clone a, and clone b expects exit 3, so the trailer read changes nothing there either. The trailer read and its missing fixture already existed at the base, but this diff changes the consequence. At the base, a broken trailer read would red the real tree in a foreign clone. Now check_graded_cause turns that into 'not judged' with exit 0. All 20 session causes in the real build READMEs are named by reachable trailers, so the masked path is the live one on CI. A clone holding a binding of the build's node would still go red, so the effect is contained. The fix is sound when taken as a separate plant or session. Putting the trailer on CAUSE_SESSION inside the existing cause-not-local states would contradict that plant's count of 3 and its door refusal. | sound | - | class:filter-term-no-fixture-reaches |
| 6 | verification | tools/memory-tree/record_causes.py@cd0e8a3a:503 | medium | medium | confirmed | derive_cause_node and its `claims/` branch are new in this diff, and read_drained_roots passes `claims/<slug>` names through check_graded_cause. I wrapped derive_cause_node and ran cause-not-local, cause-malformed, claim-root and orphan: it was called 20 times and never with a `claims/` name. CAUSE_PLANTS holds only READMEs and records, and no memory-tree test file contains `content-key`. If the prefix strip broke, `claims/<slug>`[:1] would read `c` and every plant would stay green. The shipped branch is correct, so this is a contained coverage gap. The proposed cached claim discriminates: under `own`, a node misread as `c` would be left unjudged instead of red. The plant's expected counts of 3 and the matching suite lines must move with it. | sound | - | class:filter-term-no-fixture-reaches |
| 7 | verification | tools/unattended/check-brief-recorded.test.sh@566b7a52:1159 | medium | medium | confirmed | Read the arms and the leg. The stub at tools/unattended/check-brief-recorded.test.sh@566b7a52:1150-1159 logs only git processes and compares FB1 with FB3, so a per-unit `awk "$CLAIM_AWK"` or `grep \| tail` beside U_CLAIM/U_ROW adds no logged call. If build_commit stops taking the map (at the base this leg's map was BR_CANDS, which build_commit never read), the walk goes through `_bc_vis=(- $_bc_list)` and _SUBJ in bash. That starts no git and gives identical answers. The check-pass-order arm logs only `show --name-only`. The check-unattended arms at 5136 compare answers only, and no .test.sh mentions _BC_AT_OK or _BC_AT_N. fork-ceilings.txt has no row for either leg. Spec 3 section 7 says the arm covers AC3, whose red condition is any process per unit, so the arm is narrower than its criterion. The effect is contained to cost, because outcomes stay right. Fix: equal fork counts would cure the awk/grep half here, and the _BC_AT_OK/visit check would cure the opt-out half here. Both address brief-recorded only, so check-pass-order, which the claim also names, keeps the same two gaps. | instance | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 8 | verification | tools/check-wiring.sh@bf5a9910:1449 | low | low | confirmed | A grep for _WG over tools finds only check-wiring.sh lines 1449 and 2256-2260, and no suite sets it. check_write_gate skips the pipeline whenever _WG is non-empty, so without the reset an exported `no` makes the skill arm skip over a wired gate, and `yes` makes both arms report a gate that is not there. Spec 2's AC4 states exactly this check, and section 7 lists arms only for AC1 and AC2. The reset works today, so this is a missing regression arm that needs an unlikely exported name. The fix cures it: chk runs `bash "$SCRIPT"`, so the prefix assignment reaches the child, and the fixture at the RQ5 AC9 case is wired with no skill under $_nohome. The arm goes red if the reset is removed or moved below the arms. | sound | - | class:observed-by-claim-no-arm-discharges |
| 9 | verification | tools/unattended/check-brief-recorded.sh@e0555638:653 | low | low | confirmed | The CR branch is at tools/unattended/check-brief-recorded.sh@e0555638:653. In the suite, every README is written LF (lines 395, 945, 1021, 1102) and the only CR added is to RUN.md at line 1095. The branch is reachable: read_bh_info reads the blob with `read -d ''`, and I observed that bash here keeps a CR through both `read` and `$(...)`, while this node's sed drops it (`2026-06-01\n`). Without the branch, the date pattern would fail on `2026-06-01\r` and the build would go to skipped_cutoff on Windows, ungraded. The by-design entry covers the branch's behaviour, not its missing arm. The branch is correct today, and this repository pins memory/**/*.md to eol=lf, so only adopters could commit such a blob. The proposed arm derives the expected result from the platform's own sed, so it holds on both platforms and goes red on Windows if the branch is dropped. | sound | - | class:filter-term-no-fixture-reaches |
| 10 | intent | memory/builds/aForeignRunner/spec/2026-12-30-spec-TOOL-aForeignRunner-1.md:182 | low | low | confirmed | I ran AC3's command on the merged tree. It prints 'this node holds no session 00000000-..., and no commit HEAD reaches names it in a Gov-Session trailer' (tools/memory-tree/record_causes.py@cd0e8a3a:498-499), which is not the string AC3 states. The spec is CLOSED at rev-1, never mentions a trailer, and has no deviation record, while units 2 and 3 do. For AC4, every session id named by a build README's caused-by has between 7 and 114 commits reachable from HEAD carrying its Gov-Session trailer. A fresh clone would therefore resolve them rather than list each one, and the ledger's '5 cause(s) not judged' was taken at cfaf8d46, before the merge. Only the record is stale; behaviour is correct. The fix covers the section 4 rule, both criteria and the ledger reading. | sound | - | class:amendment-leaves-its-other-half-standing |
| 11 | intent | memory/project/code-purpose-pending.txt:690 | low | low | confirmed | The base list holds 7 rows for the dIndexedDesign-14 design-pilot script and caeab0181a holds 0, though the .py file is still tracked. I joined `code_enrich.py --measure` output against the committed list, and those seven keys are the only difference, so the list is stale against its generator. The effect is contained: kit.toml declares the file as a generated output re-measured at each landing, and push-main.sh has a run_regen step for generated outputs. Running `--write` renders the whole population, which restores every missing row. | sound | - | gate:playbook render selftest |
| 12 | intent | tools/check-wiring.sh@bf5a9910:1449 | low | low | confirmed | I ran derive_source_purpose over the shipped check-wiring.sh at line 1450. It returns 'the answer `check_write_gate` keeps, reset for the same reason' as the header purpose of read_tree_listing. With line 1449 removed it returns no header comment, so the diff caused this, and the function's row left the pending list. Nothing changes at run time. The fix cures this function, but the same diff adds a second case: in tools/unattended/check-brief-recorded.test.sh the trailing comment on the write_commit() one-liner becomes the purpose of write_state() at line 1090, 'subject -> one commit of the whole tree'. The proposed fix leaves that one standing. | instance | - | new:trailing-comment-read-as-the-next-header |
