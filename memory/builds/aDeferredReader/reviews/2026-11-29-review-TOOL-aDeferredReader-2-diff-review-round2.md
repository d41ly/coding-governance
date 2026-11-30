**Serves:** diff-review TOOL-aDeferredReader-2
**Caused-by:** TOOL-aDeferredReader-2

# aDeferredReader — Tier-2 diff review, round 2

*2026-11-29. This review reads the cumulative diff landing on main for unit TOOL-aDeferredReader-2. That unit fixes the round-1 items of TOOL-aDeferredReader-1: the fixture puts back the import state it moves, each carrier rule gets a sub-case that fails, and AC1 is re-observed on one HEAD. Five finder lenses ran, then skeptic batches told to refute each finding, then this synthesis. Roles: finders gov-diff-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 1 spec document was supplied as `specs`, beside the range's commit messages. The checklist had 32 items, each assigned to exactly one lens: security 7, correctness 7, seams 6, verification 6, intent 6. By design: none supplied, with no caller byDesign and no checklist block. Lens notes: none supplied, so every lens ran on the kit's generic brief.*

**Range reviewed: `a299aecfab8f0f865da76bbe8bd131121ce0cf77...5873f02580598f1c5a76906962a7082f8bcbfe3d`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

There is no blocker. There are 5 items: 1 high, 1 medium and 3 low. By raw confirmed finding the count is also 5: 1 high (id 5), 1 medium (id 4) and 3 low (ids 1, 2, 7). No two findings describe one defect, so no item merges findings. No item changes a pass or fail result of the live check. Ids 4 and 5 both come from AC5's tripped red-when. Until they are fixed, the unit's CLOSED status and the gotcha's remedy both certify a re-observation that did not hold.

Review shape: intensity full, raw 7, confirmed 5, refuted 2, merged 0, unverified 0 (0 uncertain), precision 0.71.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| intent | yes | 4 | 3 | 1 | 0 | 0 | 0 | 0.75 |

Run integrity: lenses 5/5 returned, 0 DIED. Skeptic batches 4/4 returned, 0 DIED. 0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted, 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates. Fixes on confirmed findings: 5 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED. Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED (id 4, high to medium). Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict. Refuted findings shown: 2. Same-address pairs shown: 0. Every counter is zero, so this run is complete.

Twins: none. Refuted id 3 is about the README's claim for the sort rule, and no confirmed finding touches that. Refuted id 6 is about the §6 whole-suite line of the module-state arm. Confirmed id 4 is about AC5's `arm_summaries` red-when. The two share a pattern, a unit closed beside a ledger caveat, but they concern different criteria, so they are different defects and neither is flagged.

## High

### H1 — the gotcha teaches a one-HEAD remedy that this build saw fail (id 5)

**Where:** `memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md@5873f025:161`, with the 'Where it bit' paragraph at `@5873f025:118-123`.

**What is wrong:** This diff adds a fix rule saying a base-vs-built criterion can run both checkers against one HEAD, with the base checker pointed at the built repository. It also adds a 'Where it bit' paragraph saying TOOL-aDeferredReader-2 re-observed AC1 'with both checkers reading one repository', and that paragraph does not say the re-observation failed. The unit's own ledger, added in the same diff, records that this mechanism did not give one HEAD. The `arm_summaries` lines still differed, because `arm_summaries` resolves its compare base from `kit`, not `repo` (`tools/policy/check_policy.py@24351f3a:510`). So the base checker read its own worktree's HEAD.

**Consequence:** The bug-class checklist now teaches the next spec writer a remedy this build observed to fail. A criterion written by this rule will again compare lines that resolve different HEADs, and it will again be unable to pass. The record also presents a failed re-observation as a success. This will mislead the next change.

**Fix (judged SOUND by the skeptic):** Amend the fix paragraph. Pointing the base checker at the built repository fixes only the lines derived from the repository. A line derived from the kit root, such as `arm_summaries`' compare base, still resolves the checker's own checkout. The criterion must exclude such lines by name, or run both checkers from one checkout. Amend the 'Where it bit' paragraph to record that the re-observation's `arm_summaries` red-when tripped.

**Left-shift gate:** Add a checklist entry for gotcha records: a fix paragraph that names a build as proof cites that build's ledger line showing the remedy held. Add a record check under `memory hygiene` that refuses a gotcha citing a unit whose ledger records the cited criterion's red-when as tripped.

## Medium

### M1 — TOOL-aDeferredReader-2 is CLOSED on an AC5 red-when its own ledger records as tripped (id 4)

**Where:** `memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-2.md@5873f025:3` (the Status line), against the ledger's AC5 bullet in `memory/builds/aDeferredReader/build/2026-11-28-build-TOOL-aDeferredReader-2-1-acceptance-ledger.md@5873f025`.

**What is wrong:** AC5's first red-when is 'the `arm_summaries` lines differ, so the runs did not share a HEAD'. The spec asserts that both runs resolve HEAD to the built commit. The ledger records that this red-when tripped: `(origin/main tip)` against `(merge-base of HEAD and origin/main)`. It also says 'no edit of this unit can make it hold', because `arm_summaries` calls `policy.resolve_compare_base(kit)` (`tools/policy/check_policy.py@24351f3a:510`). Commit 5873f0258 still sets the spec Status and the build README to CLOSED, and drops the build from LIVE.md. The unit's goal, AC1 re-observed on one HEAD, is not met. The closure repeats the round-1 M2 pattern inside M2's own fix.

**Consequence:** A CLOSED status certifies an acceptance criterion that its own ledger says cannot pass. The ledger states the trip openly, so nothing is hidden, and the effect stays in the record.

**Grade:** medium, the skeptic's regrade of the finder's high and the binding grade. It is kept because the trip is disclosed in the ledger beside the closure, which contains the harm. The wrong remedy that will mislead the next change is H1.

**Fix (judged SOUND by the skeptic):** Do not close on a tripped red-when. Revise the spec to rev-3 so AC5 either excludes the `arm_summaries` line, stating that it is derived from the kit root and left to the kit-root-threaded follow-up, or names a run in which both checkers resolve the compare base from one repository. Re-observe, then close. Probe: `git show 24351f3aa:tools/policy/check_policy.py | sed -n 504,512p` shows `resolve_compare_base(kit)`.

**Left-shift gate:** Under `memory hygiene`, refuse a spec Status of CLOSED when its acceptance ledger records a red-when as tripped and no later spec rev removes or restates that red-when.

## Low

### L1 — `run_reader_deferred`'s docstring keeps a stale oracle that names unit 2's spec only (id 1)

**Where:** `tools/policy/check_policy.py@5873f025:4426`.

**What is wrong:** The fold added text to `run_reader_deferred`'s docstring but kept its opening clause: 'a disposed sub-case has no finding and prints the disposition naming unit 2's spec'. The same fold added `carriers-both-deferred`, a disposed sub-case whose expected line names both unit 1's and unit 2's specs. The docstring's own later sentence says a disposed sub-case is judged against 'its carriers in the order the fixture spells', which contradicts the opening clause.

**Consequence:** Comment only, with no change in behaviour. The docstring gives two oracles for a disposed sub-case. A reader who trusts the first could take `carriers-both-deferred`'s two-path expectation for a bug and narrow it back to unit 2. That would drop the only sub-case that checks the sorted `, ` join.

**Fix (judged SOUND by the skeptic):** Change the opening clause to say a disposed sub-case has no finding and prints the disposition naming the carriers its RC_DEFERRED entry lists. Or delete the clause and keep the later sentence about the order the fixture spells.

**Left-shift gate:** The `fold-text-is-unreviewed-surface` checklist entry already covers this class. Extend it so a fold that appends to a docstring re-reads the whole docstring against the table it describes, here RC_DEFERRED.

### L2 — the AC2 ledger evidence says six sub-cases read `green` where `red` is expected, but only five can (id 2)

**Where:** `memory/builds/aDeferredReader/build/2026-11-28-build-TOOL-aDeferredReader-2-1-acceptance-ledger.md@5873f025:28`.

**What is wrong:** The AC2 bullet says 'Six read `green` where `red` is expected'. Only five of the seven break sub-cases expect red. `carriers-both-deferred` has a non-empty disposed tuple in RC_DEFERRED, so it expects a disposition and `green`. Under its break it still holds no finding and prints `green`, and its WRONG comes only from the stdout line failing the equality check (`tools/policy/check_policy.py@24351f3a`, about line 4457). `carrier-malformed` reads `raised`.

**Consequence:** The code is unaffected. The record describes the ordering break's failure in a way the fixture cannot print. A reader checking that the ordering gate was seen red through the line-equality path cannot confirm it from this line.

**Fix (judged SOUND by the skeptic):** Restate the AC2 evidence. Five sub-cases (`carrier-untracked`, `carrier-unmatched-name`, `carrier-fenced`, `carrier-unparsed-header`, `carrier-other-build`) read `green` where `red` is expected. `carriers-both-deferred` reads `green` with a WRONG because its disposition line names the pair reversed. `carrier-malformed` reads `raised`. Quote the printed `carriers-both-deferred` line from the break run as the observation.

**Left-shift gate:** Add a checklist entry for acceptance ledgers: a seen-red count over fixture sub-cases states its denominator from the fixture's expectation table and quotes the failing line for each sub-case whose expected label is not `red`.

### L3 — AC3's red-when for `run_reader_carried` names a line the probe never prints (id 7)

**Where:** `memory/builds/aDeferredReader/build/2026-11-28-build-TOOL-aDeferredReader-2-1-acceptance-ledger.md@5873f025:29`, against the spec's AC3 red-when (spec lines 305-307 at `5873f025`).

**What is wrong:** The spec says removing the hold from `run_reader_carried` makes the probe print `import state: differs` naming `tree_lib` and `id_grammar`. The ledger records that the probe instead dies with `FileNotFoundError` in `run_reader_coverage` before it reaches that line, and counts this as seen red 'though not in the spec's words'. The diff touched the spec only to set its Status to CLOSED and add two record rows, so the red-when was not revised.

**Consequence:** AC3 as written cannot be observed for that arm. The effect stays in the record, because AC4 observes the same break in its exact words and the probe still reds.

**Fix (judged SOUND by the skeptic):** Revise AC3's red-when to name the `FileNotFoundError` from `run_reader_coverage` that the leaked `tree_lib` produces. Or drop that arm from AC3 and cite AC4 for it.

**Left-shift gate:** Under `memory hygiene`, refuse a CLOSED spec whose ledger marks a red as observed 'not in the spec's words' unless a later spec rev restates that red-when.

review-shape kind=diff-review round=2 intensity=full at=synth raw=7 confirmed=5 refuted=2 merged=0 unverified=0 blocker=0 high=1 medium=1 low=3 agents=10 out-tokens=49706 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=0 count=1 state=NON-CONVERGENT

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/policy/check_policy.py@7eb0451e:4426 | low | low | confirmed | At 5873f025, run_reader_deferred's docstring (around :4425) still opens with 'a disposed sub-case has no finding and prints the disposition naming unit 2's spec'. The clause was already there at a299aecf (:4377). This diff added `carriers-both-deferred` to RC_DEFERRED (:4290), and its disposed tuple is (unit-1 spec, unit-2 spec). The fold also added the sentence 'the disposition naming its carriers in the order the fixture spells', which contradicts the opening clause. So the fold made the clause stale. It is a comment only and the code is unaffected. | sound | fold-text-is-unreviewed-surface | class:fold-text-is-unreviewed-surface |
| 2 | seams | memory/builds/aDeferredReader/build/2026-11-28-build-TOOL-aDeferredReader-2-1-acceptance-ledger.md:28 | low | low | confirmed | The ledger was added in this diff. Its AC2 bullet says 'Six read `green` where `red` is expected'. In RC_DEFERRED at 5873f025, `carriers-both-deferred` has a non-empty disposed tuple (U1, U2), so `red` is never expected for it. Under its break (unsorted plus reversed walk), the sub-case still holds no finding, so the label prints `green`, and the WRONG comes only from the stdout line failing the equality check. Of the seven breaks in the spec's table, only five sub-cases expect red, and `carrier-malformed` reads `raised`. The record misstates how the ordering break was seen red. The code is unaffected. | sound | criterion-asserts-what-its-own-command-cannot-show | class:criterion-asserts-what-its-own-command-cannot-show |
| 3 | verification | tools/policy/README.md:668 | medium | - | refuted | The observation is accurate, but it shows no defect. At 5873f0258:738, read_key_carriers takes its paths from `git ls-files -z`, which lists the index in byte order. Python's sorted() over str sorts by code point, and for UTF-8 paths that is the same order. So removing `sorted(held)` alone changes no output on any input: the documented rule (paths printed sorted, joined by `, `) still holds, and a sub-case cannot be expected to red on an edit that changes no behaviour. The real way to break the rule is an unsorted carrier source. The spec's AC2 table (spec line 300) stages that as the break, `sorted`->`held` plus `reversed(paths.split("\0"))`, and the ledger records carriers-both-deferred WRONG under it. So the case the finding says the sub-case cannot catch (a changed carrier source with no sort) is the one it was seen red on. The README's 'reds when its rule is dropped' holds for the rule, not for one redundant token. No reachable miss; graded medium, so refuted. | unsound | - | - |
| 4 | intent | memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-2.md:3 | high | medium | confirmed | Spec 2026-11-28-spec-TOOL-aDeferredReader-2.md line 338 makes AC5's first condition 'Red when: the `arm_summaries` lines differ, so the runs did not share a HEAD'. Lines 321-325 assert that both runs resolve HEAD to the built commit. The ledger's AC5 bullet records that this red-when tripped: `(origin/main tip)` against `(merge-base of HEAD and origin/main)`. It also says 'no edit of this unit can make it hold'. `git show 24351f3aa:tools/policy/check_policy.py` lines 509-510 confirm `compare = policy.resolve_compare_base(kit)`, so the base checker resolves the compare base from its own worktree whatever `--repo` says. Even so, commit 5873f0258 sets the spec Status to CLOSED and the build README to CLOSED, and drops the build from LIVE.md. The unit's own goal, 'AC1 is re-observed on one HEAD', is not met, and the closure repeats M2's pattern inside M2's own fix. That makes it a defect of the fix, not a duplicate. The ledger states the trip openly, so nothing is hidden. The harm is a closed status certifying an unmet criterion, which will mislead the next change and matches the prior M2's grade. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 5 | intent | memory/gotchas/criterion-asserts-what-its-own-command-cannot-show.md:161 | high | high | confirmed | This diff adds both paragraphs. The base copy of the gotcha has no 'two HEADs' text. The new fix paragraph at :160-162 gives 'runs both checkers against one HEAD, the base checker pointed at the built repository' as a valid route to one HEAD. The 'Where it bit' paragraph at :118-123 ends by saying TOOL-aDeferredReader-2 re-observed AC1 'with both checkers reading one repository', and it does not say that this failed. The unit's own ledger, also added in this diff (AC5 bullet), tried exactly that mechanism. It records that AC5's first red-when tripped. The two arm_summaries lines still differed, because arm_summaries resolves its compare base at `kit`, not `repo` (tools/policy/check_policy.py@24351f3a:510), so the base checker read its own worktree's HEAD. The ledger concludes that 'no edit of this unit can make it hold'. The class record therefore teaches a remedy its own build saw fail, and the next spec written by it will again be unable to pass. That fits 'will mislead the next change' (high). | sound | - | new:class-record-remedy-its-own-build-saw-fail |
| 6 | intent | memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-2.md:398 | medium | - | refuted | The cited §6 line is unchanged from the base: it is line 396 of `git show a299aecfa:<spec>`, with the same text. This diff only flips the Status line to CLOSED. Read against the brief, the line is not falsified either. It says the module-state ARM is green 'as the whole policy fixtures suite in one process'. The brief (prompt-TOOL-aDeferredReader-2-brief.md:27,33) asks only that the whole suite be run and observed on demand, never that it exit 0. The ledger records that very observation: the arm reads '186 case(s) fingerprinted, 0 left a kit module outside <lib>' in the whole run. It also lists the 24 inherited WRONGs (budgets-cap-*, fixtures-guard-census, presets-core-only, guard-trace), present unchanged at dbb85e5e7, and states that no module-state or reader-coverage line is among them. The ledger's 'holds for this unit's arm only' agrees with the §6 line; it does not narrow it. So the claimed unobserved whole-suite-green criterion is not what the spec states. Even read the finder's way, the cost is a record wording issue that the ledger already corrects. | unsound | observed-by-claim-no-arm-discharges | - |
| 7 | intent | memory/builds/aDeferredReader/build/2026-11-28-build-TOOL-aDeferredReader-2-1-acceptance-ledger.md:29 | low | low | confirmed | The spec's AC3 red-when, at spec lines 305-307, still says that removing the hold from run_reader_carried makes the probe print `import state: differs` naming tree_lib and id_grammar. The diff touched this spec only to set Status to CLOSED and add two record rows. The ledger this diff adds says the opposite at lines 10-14 and 29: the probe dies with FileNotFoundError in run_reader_coverage before it reaches the import-state line, and the ledger counts that as seen red 'though not in the spec's words'. So the unit was closed in this diff with an AC3 red-when that cannot be observed as written. That makes it in scope: the closure and the ledger are both new. It is not a duplicate of M2, which was about AC1 being recorded met after its red-when tripped. The effect is limited to the record, because AC4 observes the same break in its exact words and the probe still reds. That makes it low. | sound | - | class:criterion-asserts-what-its-own-command-cannot-show |
