**Serves:** diff-review TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6
**Caused-by:** TOOL-aPunctualDriver-1

# Diff review, round 1: TOOL-aPunctualDriver-1 to 6, the unattended driver and the policy kit

Tier-2 · 2026-12-23 · on `branch/fix-driver-ceaa6d` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The six units are reviewed as one change:

- **Unit 1:** `--wake` renews a due claim itself when the claim is the only reason it would read FULL. It answers HEALTHY only when the renewal printed its renewed line.
- **Unit 2:** `--dispatch` appends the orientation card's route for the unit it admits, once per build, and never changes its own exit.
- **Unit 3:** a full `--resume` lists what main changed under the running build's own folder.
- **Unit 4:** `policy check` grades a catalogue key the branch adds for a reader before its owner lands. `--preflight` lists the live specs that declare the owner-only policy file.
- **Unit 5:** `--settle` takes a hand-off whose product is on main though the record's commit is not, by `check_handoff_product`.
- **Unit 6:** `--check-specs` names FORKED and DEFERRED specs, and `--dispatch` refuses a DEFERRED one early. `check_order_verb` merges two malformed-order refusals, so the driver stays at its refusal ceiling.

The change was also held to a security line: no verb may write or waive an owner-only policy value, no refusal may be weakened, and no new path may let a run read a red as green.

Line refs are pinned to blobs at the reviewed sha `0ba190a5`.

**Reviewed range:** `2199c446a025c1c1743a60dfb45e5780cb695556...0ba190a51b9925a1c528931098d8156f048b65a6`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

Nothing is graded BLOCKER or HIGH, and no confirmed finding breaks the security line. Five of the eight items (M2 to M5 and L1) are missing or weak test arms over code the skeptics read as correct today.

Six items are MEDIUM:

- M1: the new FORKED and DEFERRED lines never reach the run when the harness writes the specs.
- M2: two tests that decide whether a card already routes the build can be cut with the suite still green.
- M3: four arms for "main changed nothing" also pass when the read failed.
- M4: no fixture reaches the paths where the added-key check compares nothing.
- M5: the hand-off check's refusals on a failed read have no arm.
- M6: a HIGH ask reads as done while half of its acceptance is still open.

Two items are LOW:

- L1: the pattern test in `derive_live_readers` has no fixture.
- L2: preflight calls DEFERRED specs live in one line.

## Review shape

Intensity **full** · raw **8** · confirmed **8** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

The 8 confirmed findings form **8 items**, one finding each.

Adjudicated, by item: **0 BLOCKER · 0 HIGH · 6 MEDIUM · 2 LOW** (8 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 0 HIGH · 6 MEDIUM · 2 LOW** (8 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 4 judged sound, 2 judged UNSOUND, 2 judged INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 6 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 75 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses, 15 to each.
- By design: the caller's byDesign, and 1 invariant from the checklist's by-design block.
- Shown to synthesis: 0 refuted findings and 0 same-address pairs, so there is no twin to flag.
- Dispositions: unclassed is `refuse`. 75 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, so the finding set is not cut short by a lost agent.

## MEDIUM

### M1. The FORKED and DEFERRED lines of `--check-specs` never reach the run through the harness (id 1)

- **Where:** `tools/unattended/unattended.sh@3e13237f:20847`, in `check_dispatch_specs`. The reader that drops the lines is the spec commit stage: its prompt at `tools/workflows/instructions.toml@39598f36:2818` and `SPEC_COMMIT_SCHEMA` at `tools/workflows/unattended-build.js@d8cb0090:1527`.
- **What is wrong:** `--check-specs` names each FORKED or DEFERRED spec and exits 0. The commit prompt asks for the command's output only when it exits non-zero, and the schema has no field for these lines. The writer prompt (`tools/workflows/instructions.toml@39598f36:2764`) and `tools/roles/agents/gov-spec-writer.agent.md@e6b447a9:47` speak only of refusals to fix. The agents see the lines, but nothing asks them to pass the lines on.
- **Consequence:** when a writer leaves an open fork or a DEFERRED spec, the harness commits it and says nothing. The attended roster check skips a unit specced in the same call, so that unit is handed out as ready. The run may first learn of it at `--dispatch`, which is the late discovery unit 6 set out to remove. The effect is contained: `--dispatch` still holds a FORKED unit and refuses a DEFERRED one, and a run that re-reads `--plan` can see FORKED earlier.
- **Fix (judged SOUND by a skeptic):**
  1. In the `harness.unattended-build.commit` prompt, say that at exit 0 every `grades FORKED` or `reads DEFERRED` line is returned verbatim in a new optional `held` field.
  2. Add `held` to `SPEC_COMMIT_SCHEMA`, log it, and put it on the harness return beside `specCommit`.
  3. In the writer prompt and `gov-spec-writer.agent.md`, ask the writer to name such a unit in its summary.
  4. Render `unattended-build.js` again from its template.
- **Left-shift gate:** a case in the `unattended-build self-test` leg whose stub committer returns a `held` line, asserting that the line appears on the harness return.

### M2. Two of the tests that decide a card already routes the build can be cut unseen (id 2)

- **Where:** `tools/unattended/unattended.test.sh@4e58a75c:10490`. The code under test is `write_card_route`, `tools/unattended/unattended.sh@3e13237f:20970`.
- **What is wrong:** the function writes no route when this session's card already holds a build line and a unit line under `## route`. Two parts of that decision have no arm that can fail:
  - **The section test.** The suite's card puts `- build: tRun` under `## task` with no `- unit:` line. The function needs both lines to return early, so it appends whether or not it tracks the section.
  - **The owner test.** Every card comes from `write_fixture_card`, which hard-codes the fixture session as owner. The GH11 arms near line 20222 do dispatch over another session's card, but they assert nothing about the card line.
- **Consequence:** if either test regressed, the driver would write no route and print nothing. The write gate would then deny the dispatched builder, which is the failure unit 2 was built to remove. The code is correct today.
- **Fix (the finder's proposal was REJECTED by a skeptic; this is the skeptic's corrected fix):**
  1. For the section case, use a card that opens a route and then leaves it: `write_fixture_card "## route" "- build: tOther" "- unit: ARCH-tOther-1 · spec memory/builds/tOther/spec/u1.md" "## task" "- build: tRun" "- unit: ARCH-tRun-1 · spec memory/builds/tRun/spec/u1.md"`. Assert that the stub logs exactly one append for the dispatched unit.
  2. For the owner case, use a card whose line 2 is `card-owner — other-session · absent` over a full tRun route. Assert one append.
  3. See the first arm red with the `in=""` reset line cut, and the second red with the `n = 2` owner line cut.
  4. Restore the fixture card afterwards, and raise `FLOOR_ASSERTIONS` and `FLOOR_SHARD_4` by the added assertions.
- **Left-shift gate:** these two arms in the driver suite. No machine gate fits the class, so the review checklist asks of each condition: which fixture does only this condition decide?

### M3. Four arms for "main changed nothing" also pass when the read failed (id 3)

- **Where:** `tools/unattended/unattended.test.sh@4e58a75c:13785`, and the same form at lines 13789, 13792 and 13797. The code under test is `print_main_changes`, `tools/unattended/unattended.sh@3e13237f:13721`.
- **What is wrong:** each arm asserts only that a full `--resume` does not print `unattended: main changed`, and discards the exit status. Three failures also satisfy that:
  - A failed git read prints `what main changed under ... is unknown`.
  - A refused resume prints neither line.
  - A failed fetch prints `origin/main was not fetched, so what main changed under ... is as of the last fetch`, exits 0, and compares against the old main.
- **Consequence:** the arms can certify the comparison while it never ran, or while it ran against an old main. The `hit` at line 13795 proves the read only for the state just before it. No fault in the driver itself was shown.
- **Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**
  1. Capture the output and exit status of each of the four resumes.
  2. For each, assert exit 0, a `hit` on `unattended: resume at phase RUNNING`, `miss "$out" "$MC_UNK"`, `miss "$out" "origin/main was not fetched"`, and the existing `miss` on `MC_NONE`.
  3. See it red once with a git read of `print_main_changes` failing, and once with the origin moved away.
  4. Raise the floors by the added assertions.

  The finder's proposal asserted exit 0, the unknown line and one line a full resume always prints. It cures the cited failures alone and leaves the failed fetch passing.
- **Left-shift gate:** one suite helper for "the resume ran and named no change", holding all five assertions and used by every such arm. A lint in the driver suite could then refuse a `miss` taken straight from `$(run ...)` with nothing else asserted on that output.

### M4. No fixture reaches the paths where the added-key check compares nothing (id 4)

- **Where:** `tools/policy/check_policy.py@9bbd6c32:4864`, the `RC_ADDED` table. The unreached code is the four early returns of `read_added_keys` (from line 1071) and the line printed at 1187.
- **What is wrong:** every sub-case pushes a catalogue that parses to a main that resolves, and every one requires the `key(s) added since` line. Four cases are never staged: no base to compare against, a kit in no repository, a base with no catalogue, and a base catalogue that does not parse. No fixture asserts `reader coverage: no added key was graded:`.
- **Consequence:** on those paths an added key with no reader gets no finding and the check stays green. The printed reason is the only sign that the rule was skipped. If that line were lost, or a parse failure were reported as 0 keys added, every fixture would still pass. The behaviour reads correctly today, and the unit 4 ledger records the absent and unreadable bases as tried by hand only.
- **Fix (the finder's proposal was REJECTED by a skeptic; this is the skeptic's corrected fix):** add sub-cases with the planted unread key and its owner not landed.
  1. The remote removed with `git remote remove` and local main kept: reason `no remote to compare against`.
  2. Main's commit holds no catalogue: reason `holds no <path>`.
  3. Main's catalogue is not TOML: reason `does not parse`.
  4. Main's catalogue is not UTF-8: reason `does not parse`.

  Each asserts 0 keys graded, no finding, exactly one stdout line starting `reader coverage: no added key was graded: ` with its own reason, and no `key(s) added since` line. Give `run_reader_added` a per-case expected line in place of its fixed `added since` requirement. See the sub-cases red with the `why` branch of the print removed.
- **Left-shift gate:** the sub-cases above in the `policy fixtures` leg. They do not cover the kit in no repository, which the corrected fix leaves out.

### M5. The hand-off check's refusals on a failed read have no arm (id 6)

- **Where:** `tools/unattended/unattended.sh@3e13237f:11708`, in `check_handoff_product`. The suite's loop is at `tools/unattended/unattended.test.sh@4e58a75c:14360`.
- **What is wrong:** the loop stages only `unlanded`, `left`, `reverted` and `empty`. Four behaviours have no arm:
  - the refusal when the witness does not resolve;
  - the refusal when `rev-list HEAD ^<tip>` fails (line 11708);
  - the refusal when `diff-tree --stdin` fails (line 11714);
  - the `--root` option, which lists the paths of a commit with no parent.
- **Consequence:** these keep an unreadable range from being read as "nothing outside the build folder is left", an answer that leads to a terminal LANDED record. If a later edit lost one of the exit statuses, the path list would be empty and the test would pass with every arm green. `check_work_landed` stops at the witness, so it would not catch a later product commit. The shipped code refuses correctly today. The suite's floor comment says each test of the function was seen red when cut, which does not hold for these branches.
- **Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**
  1. Add three cases: an unresolvable witness, a failed `rev-list HEAD ^tip`, and a failed `diff-tree --stdin`.
  2. Add a fourth in which HEAD merges, with `--allow-unrelated-histories`, a parentless commit that adds a file outside the build folder. It expects check 100 naming that commit and file, with a clean tree, and is seen red with `--root` cut.
  3. Raise `FLOOR_ASSERTIONS` and `FLOOR_SHARD_6` by the assertions added.

  The finder's proposal held the first three cases only. It cures those refusals alone and leaves the `--root` read with no arm.
- **Left-shift gate:** the `harness arms (fail branches armed or pinned)` leg counts `fail <n>` call sites, so a refusal carried in `WL_WHY` is outside what it reads. Extending its population to `WL_WHY=` assignments that return 1 would catch the first three.

### M6. A HIGH ask reads as done while half of its acceptance is open (id 7)

- **Where:** `memory/builds/aPunctualDriver/spec/2026-12-23-spec-TOOL-aPunctualDriver-5.md@9bc6fdc5:3`. The ask is at `memory/builds/aCountedHours/BACKLOG.md@0250afff:15`.
- **What is wrong:** unit 5 is CLOSED and its header says `closes TOOL-aCountedHours-12`, so the range drops that row from `memory/backlog/TOOL.md`. The ask accepts on two things: a build that adds an owner-only key learns of it at that unit's pass, and its landing does not wait for the value. Unit 5 delivers the second. The first belongs to unit 4, which is INPROGRESS and names no ask. `python tools/run-gates/pass_legs.py --report` prints `unevidenced 10 - - policy check`, so the pass checks do not yet run that grade.
- **Consequence:** if unit 4 is deferred, or its timing evidence never arrives, no open ask records that such a unit hears of the problem only at the full bar. `tools/policy/README.md@db382274:739` already says the pass that adds a key hears it. This is a records error, and unit 4's open status still tracks the work inside this build.
- **Fix (judged SOUND by a skeptic):** move `closes TOOL-aCountedHours-12` from unit 5's status header to unit 4's, the unit that finishes last, and render the backlog again. The ask then stays open until `pass_legs.py --report` reads `selected` for `policy check`. Otherwise, file a new ask for the fast-leg part and name it in unit 4's spec.
- **Left-shift gate:** none reads whether an ask's acceptance is met. The review checklist carries it: when one ask is split over several units, the `closes` verb goes on the unit that finishes last.

## LOW

### L1. The pattern test in `derive_live_readers` has no fixture (id 5)

- **Where:** `tools/policy/check_policy.py@9bbd6c32:1117`.
- **What is wrong:** a spec that declares the catalogue itself must not count as the unit that will ship the reader for its own key. The `fnmatch` term applies that rule to a spec that declares the catalogue by a pattern. The sub-cases declare only the exact path, its parent directory, `consumer.py` or no path.
- **Consequence:** with the term deleted, all ten sub-cases answer the same. A unit declaring `tools/policy/*.toml` would then be announced as shipping the reader for the key it adds itself, and a finding would turn green unnoticed. The shipped code is correct today.
- **Fix (judged SOUND by a skeptic):** add a sub-case `added-under-own-glob` whose INPROGRESS carrier declares a pattern matching the catalogue, beside `consumer.py`, and expects the finding. See it red with the `fnmatch` term cut.
- **Left-shift gate:** that sub-case in the `policy fixtures` leg. The class already has a record, `memory/gotchas/filter-term-no-fixture-reaches.md`, though this run was not handed its slug. Add this instance to that file and do not write a new one over it.

### L2. Preflight calls DEFERRED specs live in one line (id 8)

- **Where:** `tools/unattended/unattended.sh@3e13237f:12488`, in `print_owner_writes`. The finding cites line 12487, the test just above the print.
- **What is wrong:** when no spec is live, the function reads the DEFERRED ones instead. If none of those declares the policy file, it still prints `none of <n> live spec(s) declares .governance/policy.toml`, where n is the DEFERRED count.
- **Consequence:** after a spec run, preflight reports live specs where there are none, and a reader cannot tell that the parked units were read. The answer itself is right and the exit status does not change. No arm covers this wording.
- **Fix (judged SOUND by a skeptic):** keep the kind in a variable set when the fallback is taken, and print `none of <n> DEFERRED spec(s), none being live, declares ...` in that case. Add the new wording to `tools/unattended/VERBS.template.md` in the same edit.
- **Left-shift gate:** one assertion in the driver suite over an all-DEFERRED build in which no spec declares the file.

review-shape kind=diff-review round=1 intensity=full at=synth raw=8 confirmed=8 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=6 low=2 agents=10 out-tokens=78955 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | tools/unattended/unattended.sh@3e13237f:20847 | medium | medium | confirmed | Observed: `check_dispatch_specs` prints the FORKED and DEFERRED lines and then returns 0. The commit prompt (tools/workflows/instructions.toml@39598f36:2818, rendered at tools/workflows/unattended-build.js@d8cb0090:209) asks for the stdout only `when it exits non-zero`. SPEC_COMMIT_SCHEMA (tools/workflows/unattended-build.js@d8cb0090:1527) has no field for the lines. The success path keeps only `sha` and `checklist` in `specCommit` (line 2017) and logs a count and the sha. The writer prompt and gov-spec-writer.agent.md speak only of refusals. The diff leaves tools/workflows and tools/roles untouched, so the unit's new lines have no route from the harness to the run. The attended roster check does skip a unit specced in the same call, before its FORKED test; that skip is pre-existing. Two parts of the claim are overstated. The writer and committer agents do see the lines on their own stdout, so `no reader` means no reader asked to pass them on. A run that re-reads `--plan` can also see FORKED before `--dispatch`. The effect is contained, because `--dispatch` still holds a FORKED unit and refuses a DEFERRED one. The fix is sound: an optional field filled at exit 0, logged and returned, carries both kinds without changing the exit or the commit decision, and the writer prompts cover the other caller. | sound | - | new:advisory-line-no-caller-relays |
| 2 | verification | tools/unattended/unattended.test.sh@4e58a75c:10490 | medium | medium | confirmed | Observed: the `## task` card at tools/unattended/unattended.test.sh@4e58a75c:10490 has a build line and no unit line, and `write_card_route` returns early only when both were seen. I replayed the read loop in scratch. With the section test disabled, the suite's card still gives `append`, while the same card with a unit line goes `silent`. With the owner test cut, another session's card routing tRun goes `silent`. So neither break reds an arm. The ledger records the similar-session-id case only as a call made by hand. One detail is wrong: the foreign-card `break` is reached. The GH11 arms near line 20222 dispatch tRun as `s-child` over the fixture session's card. They assert nothing about the card line, so the gap stands. This is missing coverage over code that is correct today, so the effect is contained. The fix's owner case works. Its section case does not do what it says. With the `in=""` line cut, a card holding only `## task` never sets `in`, so the proposed card still gives `append` in my replay and the prescribed red cannot be seen. The reset at the next heading would stay untested. A card with a `## route` for another build followed by a `## task` holding both tRun lines gives `append` on the real loop, and `silent` both with the reset cut and with the section test disabled. | unsound | liveness-negative-from-another-population | class:fixture-passes-by-finding-nothing |
| 3 | verification | tools/unattended/unattended.test.sh@4e58a75c:13785 | medium | medium | confirmed | Read tools/unattended/unattended.test.sh@4e58a75c:13782-13797. The four AC3 arms are each only `miss "$(run --resume tRun --keepalive-id k1)" "$MC_NONE"`. `miss` (line 371) passes on any text that lacks the string, the empty string included, and the exit status is discarded inside the substitution. In print_main_changes (tools/unattended/unattended.sh@3e13237f:13721), a failed git read prints `unattended: what main changed under ... is unknown`, which does not contain `unattended: main changed`, and a refused resume prints neither. MC_UNK is asserted only at line 13765. The `hit` at 13795 proves the read for that state alone; nothing proves it for the first two cases or for the state after the merge. The by-design note covers failure cases that have no arm, not success arms that a failure satisfies. The product code is not shown to be wrong, so the effect is contained to the test. The proposed fix closes the unknown and refused forms but leaves a third one standing: when the fetch fails, the driver prints `origin/main was not fetched, so what main changed under ... is as of the last fetch`, exits 0, and compares against the old main. That output matches neither MC_NONE nor MC_UNK, so the elsewhere, cherry-pick and squash arms would still pass without seeing the pushed commit. | instance | - | class:fixture-passes-by-finding-nothing |
| 4 | verification | tools/policy/check_policy.py@9bbd6c32:4864 | medium | medium | confirmed | Read tools/policy/check_policy.py@9bbd6c32:1071-1101, 1187 and RC_ADDED with run_reader_added. Every sub-case builds on build_reader_coverage_repo, which pushes a parseable catalogue to a resolvable main, and each requires the line `<n> key(s) added since <base8>`. A grep over tools/ finds `no added key was graded` only in the print itself and in the README, so no fixture asserts it. Dropping that line, or reporting a parse failure as 0 keys added, would leave every fixture green, although the spec states that a catalogue that does not parse takes the second form. The unit 4 ledger records the absent, non-TOML and non-UTF-8 bases as observed by hand only, and the by-design list does not cover this gap. The behaviour itself reads correctly today, so the effect is contained. The proposed fix has one sub-case that cannot work: check_reader_coverage calls policy.derive_landed_revision before read_added_keys. With the remote still configured and its tracking ref deleted, that call raises a Refusal, because refs/remotes/<remote>/main names no commit. The case would end as `refused` and never print the reason line. The no-base path is reached with no remote at all, where derive_landed_revision falls back to local main and resolve_compare_base answers `no remote to compare against`. The other two sub-cases are reachable as proposed. | unsound | - | class:refusal-branch-with-no-arm |
| 5 | verification | tools/policy/check_policy.py@9bbd6c32:1117 | low | low | confirmed | tools/policy/check_policy.py@9bbd6c32:1117 holds the fnmatch.fnmatchcase(catalogue, w) term, new in this diff. The RC_ADDED carriers declare only `{0}`, `{0}/../`, `consumer.py` or no path, so no sub-case reaches the glob term and cutting it changes no answer. The unit 4 ledger lists the cuts seen red (directory test, status test, no-path and others) and none is the glob term. read_spec_writes applies no shape filter, so a declared `tools/policy/*.toml` does reach this line. The shipped code is correct today, so only a later regression would go unseen. On the fix: a spec declaring a matching pattern beside consumer.py is a finding now and turns into an announcement with the term cut, so the sub-case tells the two apart. | sound | - | new:filter-term-no-fixture-reaches |
| 6 | verification | tools/unattended/unattended.sh@3e13237f:11708 | medium | medium | confirmed | The AC2 loop in tools/unattended/unattended.test.sh@4e58a75c:14360 stages only unlanded, left, reverted and empty, and the AC1 cases are alone and merged. No arm makes the witness unresolvable, fails rev-list HEAD ^tip (11708) or diff-tree --stdin (11712-11714), or puts a parentless commit in the range. The unit 5 ledger's `Reads that fail` paragraph records these as builder probes, not suite arms, and does not declare them as a known gap; the by-design list covers units 1 and 3 only. The floor comment at 27398 says each test of the function was seen red when cut, which does not hold for these branches. An ignored read failure would give an empty path list and skip the outside-the-folder test before a LANDED record is staged; check_work_landed stops at the witness and would not catch a later product commit. The shipped code refuses correctly today, so the effect is contained. On the fix: a PATH git shim has precedent in this suite, but the proposed cases leave out the --root read that the finding itself names. | instance | - | class:refusal-branch-with-no-arm |
| 7 | intent | memory/builds/aPunctualDriver/spec/2026-12-23-spec-TOOL-aPunctualDriver-5.md:3 | medium | medium | confirmed | Unit 5's header reads `CLOSED ... closes TOOL-aCountedHours-12`, and the range removes that HIGH row from memory/backlog/TOOL.md. The ask's acceptance has two clauses. The first, 'learns of it at that unit's pass', belongs to unit 4, which is INPROGRESS, and its header names no ask. I ran `pass_legs.py --report`: it prints `unevidenced 10 - - policy check`, so AC3 of unit 4 (the row reads `selected`) is unmet and the pass legs do not run the grade. tools/policy/README.md already says the pass that adds a key hears the result. The brief did assign the closure to unit 5 and call unit 4 'the first half', but that assumed unit 4 would finish first. The by-design list covers the open fast-leg part, not the early closure of the ask. The effect is contained: it is a records error, and unit 4's own open status still tracks the work inside this build. Fix: moving the verb to unit 4 ties the ask to the unit that finishes last, and a non-CLOSED closer leaves it open after a re-render. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 8 | intent | tools/unattended/unattended.sh@3e13237f:12487 | low | low | confirmed | In print_owner_writes, `_ow_live=${_ow_live:-$_ow_late}` runs before `set -- $_ow_live; _ow_n=$#`, and the empty branch always prints `none of $_ow_n live spec(s) declares`. An all-DEFERRED build with no declaration therefore reports its DEFERRED count as live specs. The function is new in this diff (absent at the base), and verb_preflight calls it at line 12175. The suite's `none of 2 live spec(s)` arm uses two SPECCED specs, and its all-DEFERRED arm has specs that do declare the file, so the wording has no arm. Deviation 7 covers the fallback, not this label. It is wording only: the substance (no spec read declares the file) is right and the exit status is unchanged. Fix: this is the only line that prints the count. The proposed wording leaves the live case and its existing assertion unchanged. The quoted form in VERBS.template.md should gain the new wording in the same edit, but nothing breaks without it. | sound | - | class:amendment-leaves-its-other-half-standing |
