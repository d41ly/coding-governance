**Serves:** diff-review TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4
**Caused-by:** TOOL-dQuickFold-1

# dQuickFold — Tier-2 CLOSING DIFF review, round 1

*2026-12-14. This review covers the cumulative diff that lands units TOOL-dQuickFold-1 to -4 on main. Five finder lenses ran first, then skeptic batches told to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent came from 4 spec documents supplied as `specs`, read beside the range's commit messages. The checklist had 54 items, acquired by the harness from `--for-diff cbfe5ed878d6ae8cebf9abdd681591252f7791f4..34c33c0f0aee0f7fd8cf942f63d360ce9e5157c2`. Each item went to exactly one lens: security 11, correctness 11, seams 11, verification 11, intent 10. By design: none supplied, with no caller byDesign and a block of 0.*

**Range reviewed: `cbfe5ed878d6ae8cebf9abdd681591252f7791f4...34c33c0f0aee0f7fd8cf942f63d360ce9e5157c2`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a blocker or a high. Every confirmed finding is fixable inside the dQuickFold build.

By item: 9 items, of which 7 are medium and 2 are low.

By raw confirmed finding: 12 findings, of which 7 are medium and 5 are low.

Three merges account for the difference: ids 2 and 6 are one item, ids 9 and 10 are one item, and ids 12 and 14 are one item.

Review shape: intensity full, raw 15, confirmed 12, refuted 2, merged 1, unverified 0 (0 uncertain), precision 0.87.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| verification | yes | 5 | 4 | 0 | 1 | 0 | 0 | 1.00 |
| intent | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions: 0 contradictory verdicts were demoted to unverified, and 0 orphaned duplicate refutations were demoted to unverified.
- Duplicates: 1 duplicate refutation was counted as a merged confirmation (id 8 into id 7). 0 spurious verdicts were discarded, and there were 0 duplicates.
- Fixes on confirmed findings: 9 were judged sound, 2 were judged UNSOUND (ids 6 and 9), and 1 was judged INSTANCE-ONLY (id 10), which cures the cited instance and leaves its class standing. 0 had no fix proposed, and 0 were NOT JUDGED.
- Severity on confirmed findings: 0 were UNGRADED by the skeptic. 1 was RE-GRADED by the skeptic: id 3, high to medium.
- Unverified findings: 0 were answered UNCERTAIN, and 0 had no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Shown to the synthesis: 2 refuted findings and 2 same-address pairs.
- Dispositions: unclassed values are refused. 54 class slugs and 234 leg names (from tools/gate-legs.json) were handed in.

## Same-address pairs and twins

No refuted finding is flagged as a twin.

- Confirmed id 2 and refuted id 5 both cite `tools/workflows/unattended-unit.js@da3ce7f2:661`, but they are different defects. Id 2 is about a refusal that drops a record from the fold. Id 5 claimed that builder-written text in the refusal line becomes an instruction.
- Confirmed id 3 and refuted id 13 cite the same fold order (lines 652 and 653), but they are different defects. Id 3 is about the exit-0 commit leaving out the build README. Id 13 claimed that the order's routing phrase does not match the verb's key.

## Items

### 1. MEDIUM — `fold` rewrites the spec of whatever unit the record departs from, not the unit in its file name (id 1)

- **Where:** `tools/memory-tree/build_records.py@ec5ccb45:2133` (also :2145), and the order at `tools/workflows/unattended-unit.js@da3ce7f2:641-661`.
- **What is wrong:** `write_spec_fold` takes the unit only from the `Departs from` address, through `ADDRESS_REV`. It never compares that unit with the unit in the record's file-name stem. `read_fold_spec(root, build, unit)` then opens that unit's spec.
- **Records like this exist.** Example: `memory/builds/dBoundRoles/build/2026-11-22-build-TOOL-dBoundRoles-54-deviation-543.md` departs from `TOOL-dBoundRoles-49@rev-5`. A probe found 10 or more of these.
- **Consequence:** The order lists records named `-build-<cfg.unitId>-deviation-*` and commits only `<cfg.specPath>` on exit 0. Suppose such a record is spec-revised with an editorial or additive Risk. Then the verb bumps the rev of another unit's spec and appends a log entry to it, possibly on a frozen CLOSED spec. No agent and no review step is involved. The ordered commit then has nothing to stage, and the other spec is left modified and uncommitted in the pass's worktree.
- **Why it is medium:** No such record is spec-revised with an editorial or additive Risk today, and the failed commit is visible to the main loop.
- **Fix (judged SOUND by the skeptic):** In `write_spec_fold`, refuse with exit 2 any record whose `Departs from` unit differs from the unit in its own file-name stem; `derive_stem`'s ID group already holds that unit. Routing it with exit 1 to the spec writer is the other option. As a second line of defence, the order can read the spec path from the exit-0 line `build-records: fold · <spec> · rev-N -> rev-N+1` and refuse when it is not `cfg.specPath`. Add a plant case: a record named TOOL-tFold-1 that departs from TOOL-tFold-2@rev-4, with a TOOL-tFold-2 spec present. Assert that it exits non-zero and that neither spec changes.
- **Left-shift gate:** Add that cross-unit plant case to `check_fold_plant`, so the "memory hygiene" leg fails if the check is lost.

### 2. MEDIUM — exit-2 refusals that run before routing drop records the spec writer used to fold (ids 2, 6)

- **Where:** `tools/workflows/unattended-unit.js@da3ce7f2:661` (the order line "Where it refuses with any other line, act on that line and spawn no agent", repeated in help/deviation-close.md). The refusals are in `tools/memory-tree/build_records.py@ec5ccb45:2132` (`ADDRESS_REV.fullmatch`) and in the spec lookup in `read_fold_spec`.
- **What is wrong:** The listing selects records by file name. `write_spec_fold` refuses with exit 2 before step 7, where it decides which records go to the spec writer. The order then spawns no agent for any exit-2 line. At base cbfe5ed87 the spec writer folded every listed record. These listed records now reach no defined fold action:
  - **Id 2:** a record that departs from another build's unit, for example `dFairHearing-16-deviation-161` and `dGroundRules-25-deviation-76`, both departing from TOOL-dRetiredFork-20. It gets `0 specs under the <build> build's spec/ folder define <unit>, not one`.
  - **Id 6:** a record whose `Departs from` is a build slug (`dBoundRoles [roster]`) or a `<clause>@<hash8>` address (`cl-dClosedLoop-0175@79a1c7d0`). The `DEPARTS` grammar admits both, and the verb refuses at :2132. The same refusal-before-routing order applies to "records of two departed revisions" and "no Revision log heading". A single record like this in the listed set makes the whole call exit 2 and write nothing, which also holds up the unit's other records.
- **Consequence:** These records are never folded, and nothing reports it. `deviation_join.read_unfolded_records` (tools/memory-tree/deviation_join.py@6d1fff4c:876) reads only `<unit>@rev-<N>` spec-to-code records, so no check fails at the close.
- **Grades:** Id 2 is low (binding) and id 6 is medium (binding). The item is medium. The effect is contained because the main loop still sees the refusal line.
- **Fix:**
  - **Id 2 (judged SOUND by the skeptic):** Route a `fold` refusal of the `N specs ... define <unit>, not one` form to the spec writer, as the exit-1 key is routed, or have the order name exactly which exit-2 lines end the fold step. Add a case to unattended-build.test.sh that checks the order's text for the exit-2 branch.
  - **Id 6 (finder's fix REJECTED; this is the skeptic's corrected fix):** For a record whose address is not `<unit>@rev-<N>`:
    - Take the unit from the record's file name (the `<unit id>` in `<date>-build-<unit id>-deviation-<n>`).
    - Skip only the departed-rev checks: two revisions, and the header rev.
    - Still run the spec lookup (step 4) and the Revision log and idempotence checks (steps 5-6), then route the record with exit 1 naming FOLD_KEY.
    - Keep exit 2 for a missing Revision log only once routing is settled.
    - Never move routing ahead of the step-6 already-folded check.
    - Add two fold-plant cases: a `tFold [§4]` record exits 1 with the spec unchanged, and the same record whose stem §9 already names exits 3.
  - **Interaction with item 1:** Taking the unit from the file name is consistent with item 1's fix. Make both changes together, so that the unit in the file name is the one the verb acts on.
- **Left-shift gate:** Fold-plant cases for each address form `DEPARTS` admits (slug, clause, a foreign build's unit), each expecting exit 1 or exit 3 and never a silent exit 2. Also an unattended-build arm on the order's exit-2 sentence.

### 3. MEDIUM — the exit-0 fold commit leaves out the build README that the fold makes stale (id 3)

- **Where:** `tools/workflows/unattended-unit.js@da3ce7f2:652`, and help/deviation-close.md:63.
- **What is wrong:** On exit 0 the order commits the spec alone, with `git commit -- <specPath>`. The fold moves the spec header's rev and date, and `tools/memory-tree/gen_build_index.py@a5a8adc4:2483-2484` renders both into the build README's units table.
- **Consequence:** The pre-commit hook's self-render (.githooks/pre-commit:286-301, through `check_staged_write` at tools/memory-tree/gen_build_index.py@a5a8adc4:1318-1340) refuses the partial commit on check 9, so the ordered "one commit" fails. Under --no-verify, a stale index lands instead. Both real fold commits in the range carried `memory/builds/dQuickFold/README.md` against the order's wording: b2395a2ed, and 64f4163a5, where the README moves from rev-1 to rev-2. The help page's own fold-verb section (around line 104) tells the reader to render the index, which contradicts "commits it alone".
- **Grade:** Medium. The finder graded it high, and the skeptic re-graded it to medium because the hook refuses loudly. The "those two alone" wording of the spec-writer branch predates this diff. The exit-0 branch and the help page's "commits it alone" are new here.
- **Fix (judged SOUND by the skeptic):** In the exit-0 branch, and in the spec-writer branch that shares `foldCommit`, run `gen_build_index.py --write`. Then commit the spec together with the regenerated build README: `git commit -- <specPath> <buildDir>README.md`. Make help/deviation-close.md and tools/workflows/README.md say the same. Extend QF2 AC2 in unattended-build.test.sh to assert that the README path is named.
- **Probe:** In a scratch clone, fold an editorial spec-revised record, `git add` only the spec, and run `gen_build_index.py --check --staged`. It reports DRIFT until the README is included.
- **Left-shift gate:** That staged-check probe, as an "unattended-build self-test" case on the ordered commit's path list.

### 4. MEDIUM — the suite's `PASS fold` arm also passes when the replay was skipped (id 7)

- **Where:** `tools/memory-tree/check-memory-hygiene.test.sh@0b65d9fe:3661`, with `tools/memory-tree/build_records.py@ec5ccb45:2335` and :2373.
- **What is wrong:** When a FOLD_BLOBS blob is missing, `check_fold_plant` prints `SKIP fold replay`. `run_fixture` still prints `build-records: PASS fold — N cases: `, leaving out only the words `replay, body, retry, default, `. The arm `hit 'build-records: PASS fold'` is a grep -F substring match, so it passes and adds nothing to n_skip. The door-header and ask-door plants (:3869, :4183) count their skips in n_skip, so this arm breaks the suite's own convention of reporting skips.
- **Consequence:** In a shallow clone, a partial clone or a copied kit, the suite stays green while these go unexercised:
  - the wrap width
  - the date rule
  - the retry exit 3
  - the header-plus-one-entry body check
- **Why it is medium:** CI checks out with fetch-depth: 0, so CI always runs the replay. Id 8, a merged duplicate, describes the same arm.
- **Fix (judged SOUND by the skeptic):** Make the arm require the full case list, for example `hit 'build-records: PASS fold — 11 cases: replay, body, retry, default,'`. Alternatively, make the plant exit non-zero, or print a distinct `SKIP fold` that the suite counts in n_skip. Also add replay-independent checks of the wrap width and the record-date rule against the small synthetic spec.
- **Left-shift gate:** A rule in the memory-hygiene self-test that any plant able to print SKIP has an arm counting that SKIP in n_skip.

### 5. MEDIUM — the fold plant does not stage most of the verb's refusals and rules (ids 9, 10)

- **Where:** `tools/memory-tree/build_records.py@ec5ccb45:2164` (the digit-boundary stem match) and `@ec5ccb45:2169` (the partial-fold refusal). The plant table is near :2338.
- **What is wrong:** `check_fold_plant` runs these cases only: replay, body, retry, default, two spec-writer cases, rev, two-units, not-deviation and says. Spec 1 S6 says the plant "stages every refusal". These have no case:
  - **Id 9:** the digit-boundary rule `(?<!\d)…(?!\d)`, and the `its Revision log names X and not Y` exit-2 refusal.
  - **Id 10:** the other refusals:
    - no spec, or two specs
    - no status header
    - no Revision log heading
    - an unnumbered log with no scope token
    - two builds, or two departed revs
    - a path outside the root
    - a malformed record
    - a blank `--says`
  - **Id 10 also:** the `§<log number>` scope fallback. Every planted record carries `[§4]`, and the replay record yields `§5 §9`, so no case reaches the fallback.
- **Consequence:** Suppose the stem search regresses to a plain substring search. Then folding deviation-1 against a log that names deviation-15 returns exit 3, "already folded". Exit 3 is read as a retry, so the record is never folded and nothing fails. Any other refusal can also be deleted and fall through to a later branch that writes a wrong entry or rev, with the suite still green. The ledger's AC4 says these rules were checked only by a scratch probe outside the repository.
- **Grades:** Id 9 is medium (binding) and id 10 is low (binding: a coverage gap with no current behaviour change). The item is medium.
- **Fix:**
  - **Id 9 (finder's fix REJECTED; this is the skeptic's corrected fix):**
    - Write two records with write_deviation, numbers 7 and 17. Both are TOOL-tFold-1@rev-4, spec-revised and additive.
    - Put them on a second small spec of their own, or restore the small spec after each case, because later cases compare `held`.
    - Give that spec a Revision log line naming `2026-01-02-build-TOOL-tFold-1-deviation-17`.
    - Case (a): fold record 7 alone and expect exit 0 with `rev-4 -> rev-5`.
    - Case (b): on the restored bytes, fold records 7 and 17 together. Expect exit 2, `refused`, and the text `names 2026-01-02-build-TOOL-tFold-1-deviation-17 and not 2026-01-02-build-TOOL-tFold-1-deviation-7`, with the spec bytes unchanged.
    - Staged break: dropping the lookarounds at :2164 must turn case (a) red.
  - **Id 10 (judged INSTANCE-ONLY; this is the skeptic's class-level fix):**
    - Stage every S3 refusal in the plant's table, each asserting exit 2 and unchanged spec bytes: no spec, two specs, no header, no Revision log heading, two builds, two departed revs, outside the root, malformed, blank `--says`, an unnumbered log with no scope token, and a log naming only some stems.
    - Stage the `§<log number>` fallback as its own exit-0 case against a scratch copy of the small spec, outside `check_case`'s unchanged-bytes assertion. Restore the spec before the refusal cases run.
    - The finder's narrower list of five cases (a record with no `[…]` tail on a numbered and on an unnumbered log, a spec with no header, two departed revs, `--says ' '`) cures the cited instance alone.
- **Left-shift gate:** A cross-check, run by the "memory hygiene" leg, between the refusal reasons in `write_spec_fold` and the plant's case table, so that a refusal with no case fails the leg.

### 6. MEDIUM — the QF2 arms only check presence, so spec 2's ordering and byte-survival criteria are never tested (ids 12, 14)

- **Where:** `tools/workflows/unattended-build.test.sh@a5a9ae3e:1521-1524`, and spec 2 §7's "New arm covers AC1 AC2 AC3".
- **What is wrong:** The four QF2 arms are `has` substring tests (`case "$2" in *"$3"*`, :362). Only the last span is anchored, by the `"$f|"` suffix.
  - **Id 12 (AC2):** No arm checks that the exit-0 span comes before the spec-writer span. Swapping the two branches passes every arm.
  - **Id 14 (AC1):** No arm checks that the verb's offset comes before `--input spec=`.
  - **Id 14 (AC3):** No arm checks that the BASE spec-writer route, from "write a fold record at" to its end, and the BASE prefix through "there is nothing to fold.", survive byte for byte. The FF3 arms at :1510-1514 cover only scattered fragments. A changed "numbered `-fold-2`" or `**Serves:**` sentence would pass.
- **Consequence:** The spec and the acceptance ledger record AC1 to AC3 as covered by the suite. In fact the ordering was seen only in a pass-time probe, and AC3 only in the builder's out-of-tree probe in the scratch directory.
- **Grades:** Id 12 is low (binding) and id 14 is medium (binding). The item is medium.
- **Fix:**
  - **Id 12 (judged SOUND by the skeptic):** Add one arm that checks the spans are adjacent and in order. For example, run `has` on the joined text from `... deviation record(s)\`, ending in the trailer block \`Pass: none\` beside \`Co-Authored-By:\`. Where it refuses with a line saying the spec writer folds the records`. Alternatively, compute both offsets in the node probe and assert that the first is smaller.
  - **Id 14 (judged SOUND by the skeptic):** Choose one of three changes:
    - Add one `has` arm per contiguous BASE sentence of the spec-writer route.
    - Or add a single `has` over the whole BASE tail through "beside `Co-Authored-By:`." followed by " Where it refuses with any other line".
    - Or narrow spec 2 §7 to "covers AC1 AC2 (presence)" and record AC3 as a direct probe only.
  - **Id 14 also:** Add an ordering check that the `build_records.py fold` offset in `$f` is below the `--input spec=` offset.
  - **Staged break:** Change one byte of "numbered `-fold-2`" in unattended-unit.js and confirm that a QF2 arm turns red.
- **Left-shift gate:** A check under the "spec tokens (the pass's own spec)" leg that each `covers ACn` claim names an arm whose staged break fails it.

### 7. MEDIUM — AC5 of TOOL-dQuickFold-4 cannot fail because of this unit (id 15)

- **Where:** `memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-4.md@aba888fc:179`, and that spec's §7 line 195.
- **What is wrong:** AC5 plants an unpinned figure in a tracked spec's Revision log and expects `writing_practice.py check` to exit 1 with a pinned-facts red. That arm already existed at BASE: `git show cbfe5ed8:tools/playbook/writing_practice.py` shows LEG_ARMS line 86 and usage line 3. The diff does not touch tools/playbook. So the probe is red both at BASE and after the change, yet §7 claims "AC4 and AC5 are direct probes, each observed red at BASE and green after".
- **Consequence:** The AC5 observation owed at the close would certify S6 with a probe that exercises nothing this diff changed. What actually changed is that scratch-guard now admits the spec writer's grant, and AC4 covers that. So the damage is a misleading claim of coverage.
- **Fix (judged SOUND by the skeptic):** Rewrite AC5 as a claim the unit's change can move. For example, the probe pipes a gov-spec-writer PreToolUse payload for `python tools/playbook/writing_practice.py check` through scratch-guard, and in the same clone the leg turns the planted fold red. Pair it with the BASE half from AC4. Alternatively, drop AC5 and state in S6 that the pinned-facts behaviour existed before this unit and was not observed by it. In either case, correct §7's "observed red at BASE" claim for AC5.
- **Left-shift gate:** For each direct-probe acceptance criterion that claims "red at BASE", the close runs the probe at BASE and after, and refuses a criterion whose result is the same both times.

### 8. LOW — a single CRLF line makes `fold` rewrite every line ending in a mixed-ending spec (id 4)

- **Where:** `tools/memory-tree/build_records.py@ec5ccb45:2151`.
- **What is wrong:** `crlf = "\r\n" in raw` treats the whole file as CRLF if any one line is CRLF. The write then runs `out.replace("\n", "\r\n")`. This breaks the S1 and docstring promise that the verb "writes no other byte, in the file's own line ending".
- **Consequence:** For a spec with mixed endings, the verb rewrites the line ending of every line in the worktree, not just the header and one appended entry. In this repository `* text=auto` normalises the index, so the committed blob barely shows the change. An adopter repository without that attribute would see the full rewrite. The plant's body case uses pure-LF blobs and misses it.
- **Fix (judged SOUND by the skeptic):** Keep line endings line by line. Split with `raw.split('\n')`, keep each line's own trailing `\r`, and give the inserted entry lines and the rewritten header the ending of the neighbouring line. Alternatively, refuse with exit 2 when both `\r\n` and a bare `\n` are present. Add a plant case with a mixed-ending spec that asserts only the header and the entry lines change.
- **Left-shift gate:** That mixed-ending plant case, with a byte-level diff assertion.

### 9. LOW — arm 24 does not stage the hand-back precedence and blank-fallback rules (id 11)

- **Where:** `tools/roles/render_agents.py@223ff142:947` (arm 24), and `derive_record_return` in handoff.py@32b0e54d:1976.
- **What is wrong:** Spec 3 S1 says that a later text wins over an earlier hand-back (AC1 to AC3). S2 says that a blank hand-back falls back to the record's text (AC3). Arm 24 stages only three transcripts: pw6 (a hand-back alone), pw7 (text, then a hand-back) and pw8 (a non-string message).
- **Consequence:** Two regressions would leave the self-test green, and in both cases `--framed-by` and `agent-return` would read the wrong return or none:
  - A hand-back stays in force over a later text record.
  - `.strip()` is dropped from `and said.strip()`, so a blank hand-back returns '' and the record's own text is lost.
- **Fix (judged SOUND by the skeptic):** Add two transcripts to arm 24.
  - **pw9:** a hand-back with the invalid return, then a later text record with the valid fenced return. Expect `--framed-by pw9` to exit 0 and frame.
  - **pw10:** one assistant record holding a text block with the valid return and a SubagentHandback whose message is `'  '`. Expect exit 0 and framing from the text.
  - **Staged break:** deleting `and said.strip()` must turn pw10 red.
- **Left-shift gate:** The pw10 staged break, recorded in the roles render self-test.

review-shape kind=diff-review round=1 intensity=full at=synth raw=15 confirmed=12 refuted=2 merged=1 unverified=0 blocker=0 high=0 medium=7 low=5 agents=11 out-tokens=87849 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/memory-tree/build_records.py@ec5ccb45:2133 | medium | medium | confirmed | In build_records.py write_spec_fold (2128-2148), the unit comes only from ADDRESS_REV on the record's `Departs from` address. It is never compared with the unit in the file name. read_fold_spec(root, build, unit) then picks that unit's spec. Records like this exist: a probe found dBoundRoles-54-deviation-543, which departs from TOOL-dBoundRoles-49, plus 90->5, 95->23, 96->95 and others. None of these is currently spec-revised with an editorial or additive Risk, so the rewrite path is narrow, but nothing prevents a record that is. The new order in unattended-unit.js (641-661) lists records by the `-build-<cfg.unitId>-deviation-*` name. On exit 0 it commits only `git commit -- cfg.specPath`. In this case that commit has nothing to stage, and another unit's spec, possibly a frozen CLOSED one, is left with its rev bumped and uncommitted. The effect is contained because the failed commit is visible to the main loop. | sound | - | new:record-address-trusted-over-its-file-name |
| 2 | security | tools/workflows/unattended-unit.js@da3ce7f2:661 | low | low | confirmed | read_fold_spec is keyed on the record's own build folder. A record that departs from another build's unit, such as dFairHearing-16-deviation-161 or dGroundRules-25-deviation-76 (both depart from TOOL-dRetiredFork-20), therefore gets the `0 specs under the <build> build's spec/ folder define <unit>, not one` refusal. That check runs before the routing check, so it exits 2 and not 1. The new order line 661 says 'Where it refuses with any other line, act on that line and spawn no agent', and help/deviation-close.md says the same. At base cbfe5ed87 the order sent every listed record to the spec writer. Now such a record has no defined fold action and is left unfolded. The effect is contained: the main loop sees the line. | sound | - | class:guard-above-a-fold-makes-its-fallback-dead |
| 3 | correctness | tools/workflows/unattended-unit.js@da3ce7f2:652 | high | medium | confirmed | tools/memory-tree/gen_build_index.py@a5a8adc4:2484 renders each unit's `rev-{u['rev']} \| {u['date']}` into the build README. The fold verb bumps the header rev, so after an exit-0 fold the README region is stale. The order says to commit with `git commit -- <specPath>` alone, and help/deviation-close.md:63 says the same. That is a partial commit. The pre-commit hook's self-render (.githooks/pre-commit:286-301) calls --write-staged, whose check_staged_write (tools/memory-tree/gen_build_index.py@a5a8adc4:1318-1340) declines a partial commit's next-index. So the hook refuses on check 9 and the ordered single commit fails. Both real fold commits in the range, b2395a2ed and 64f4163a5, carried memory/builds/dQuickFold/README.md (rev-1 -> rev-2 in 64f4163a5) even though the order said 'alone'. The spec-writer branch's 'those two alone' wording predates this diff. The exit-0 branch and the help page's 'commits it alone' are new here, and help line 104 tells the reader to render the index, which contradicts that. I grade it medium, not high: the hook refuses the commit loudly and a stale index lands only under --no-verify. | sound | - | class:two-answers-to-one-question |
| 4 | correctness | tools/memory-tree/build_records.py@ec5ccb45:2151 | low | low | confirmed | At 34c33c0f0, write_spec_fold in tools/memory-tree/build_records.py sets `crlf = "\r\n" in raw`, normalises the whole file to LF, and on write runs `out.replace("\n", "\r\n") if crlf`. A spec with mixed endings therefore has every LF-only line rewritten as CRLF. That breaks S1's 'writes no other byte'. Spec §'The verb' step 9 only says 'its own line ending, LF or CRLF', so the mixed case was never handled. The function is new in this diff. The effect is small: this repository's `* text=auto` normalises .md files to LF in the index, so the committed blob barely shows the change. Only the worktree bytes, and an adopter repo without that attribute, see the rewrite. | sound | - | new:one-crlf-line-sets-the-whole-file-ending |
| 5 | seams | tools/workflows/unattended-unit.js@da3ce7f2:661 | high | - | refuted | The quoted text is real. The order at tools/workflows/unattended-unit.js@da3ce7f2:661 ends 'act on that line and spawn no agent', and the exit-2 line echoes `rec['departs']`. But the diff opens no new channel and raises no privilege. The main loop already reads builder-written free text, unfiltered, on many paths: the builder's returned `why` and `summary` fields, its commit messages, and the deviation records themselves. At the base, the BASE route had the main loop name each listed record in a fold record. The refusal line is framed data, `build-records: fold · <rel> · refused · ...`. 'Act on that line' tells the main loop to deal with a refusal. It does not make the record's text an instruction. Builder-authored text reaching the main loop's context is pre-existing and unchanged by this diff, and no new privilege crossing comes from the verb. | none | agent-output-interpolated-into-an-instruction | - |
| 6 | seams | tools/memory-tree/build_records.py@ec5ccb45:2132 | medium | medium | confirmed | Confirmed in the code. The listing selects records by file name (`*-build-<unitId>-deviation-*.md`). DEPARTS admits `<clause>@<hash8>` and `d<Slug> [..]`. write_spec_fold exits 2 at the ADDRESS_REV.fullmatch check, before step 7's routing, and the whole call writes nothing. The new order then spawns no agent, while at the base the spec writer folded every listed record. Such records exist in the tree: grepping memory/builds/*/build/*deviation* finds `Departs from: cl-dClosedLoop-0175@79a1c7d0` and `dBoundRoles [roster]`. read_unfolded_records (tools/memory-tree/deviation_join.py@6d1fff4c:876) skips any record whose address is not `<unit>@rev-<N>`, so a dropped slug or clause record raises no red at the close. Spec 2's 'Why any other refusal spawns no agent' covers rev mismatch, retry, two units and a non-deviation file, and never considers this case. The effect is contained: the main loop still sees the refusal line. | unsound | - | class:guard-above-a-fold-makes-its-fallback-dead |
| 7 | seams | tools/memory-tree/check-memory-hygiene.test.sh@0b65d9fe:3661 | medium | medium | confirmed | At HEAD, tools/memory-tree/build_records.py@ec5ccb45:2335 prints 'SKIP fold replay' when any FOLD_BLOBS blob is missing from KIT. run_fixture at :2373 then still prints 'build-records: PASS fold — N cases: ' and only leaves out the 'replay, body, retry, default, ' words. The suite arm at tools/memory-tree/check-memory-hygiene.test.sh@0b65d9fe:3661 is `hit 'build-records: PASS fold'`, a grep -F substring match (:1311), so it passes on that path and adds nothing to n_skip. That breaks the suite's own skip-aloud convention: the door-header and ask-door plants at :3869 and :4183 grep their SKIP line and count it in n_skip. Reachability is narrow. In this repository daea43fe is present and 103e3e831 is an ancestor of HEAD, and remote-ci.yml checks out with fetch-depth: 0, so CI always runs the replay. Only a shallow or partial clone, or a copied kit, would reach the skip. The plant's own refusal cases still run there, so the effect is contained: medium. | sound | vacuous-selector-empty-population | class:degradation-known-but-unreported |
| 8 | verification | tools/memory-tree/check-memory-hygiene.test.sh@0b65d9fe:3661 | medium | - | refuted | duplicate of id=7. This is the same arm at tools/memory-tree/check-memory-hygiene.test.sh@0b65d9fe:3661 matching the same SKIP path that prints 'PASS fold' (tools/memory-tree/build_records.py@ec5ccb45:2335 and :2373), with the same missing-blob trigger and the same consequence. I observed it exactly as described under id=7. | sound | criterion-asserts-what-its-own-command-cannot-show | - |
| 9 | verification | tools/memory-tree/build_records.py@ec5ccb45:2164 | medium | medium | confirmed | check_fold_plant (tools/memory-tree/build_records.py@ec5ccb45:2210-2365) runs these cases: replay, body, retry, default, two spec-writer cases, rev, two-units, not-deviation and says. The small tFold spec's Revision log names no deviation stem, so neither the digit-boundary lookarounds at :2164 nor the partial-named refusal at :2168-2170 is reached. The retry case folds into a log that names deviation-15 by its full stem, so a plain substring search would still pass it. If either rule regressed, the change would ship green. The effect is a wrong exit 3 or a missing refusal, contained to the fold verb: medium. | unsound | - | class:rule-stated-with-no-check-that-fails |
| 10 | verification | tools/memory-tree/build_records.py@ec5ccb45:2169 | low | low | confirmed | Spec 1 S6 says the plant `fold` "stages every refusal", and S3 lists the refusals. check_fold_plant (build_records.py, the table near :2338) stages only spec-writer x2, rev, two-units, not-deviation and a multi-line says. No case stages any of these: no spec, two specs, no status header, no Revision log heading, records of two builds, two departed revs, a path outside the root, a malformed record, a blank --says, an unnumbered log with no scope token, or a log that names only some of the stems. write_deviation hardcodes `[§4]` in every planted record, and the replay record yields `§5 §9` (FOLD_DEFAULT_ENTRY), so nothing reaches the `scope = [f"§{number}"]` fallback in write_spec_fold. All of this code is new in the diff. The effect is a coverage gap against S6 and does not change behaviour, so it is low. | instance | - | class:rule-stated-with-no-check-that-fails |
| 11 | verification | tools/roles/render_agents.py@223ff142:947 | low | low | confirmed | Spec 3 S1 says a later text wins over an earlier hand-back, observed by AC1 to AC3. S2 says a blank hand-back falls back to the record's text, observed by AC3. The new arm 24 code in render_agents.py stages only pw6 (a hand-back alone), pw7 (text, then a hand-back) and pw8 (a non-string message). No transcript puts text after a hand-back, and none has a blank string hand-back beside text blocks. In derive_record_return (handoff.py), dropping `and said.strip()` would return the blank message. The caller's `text.strip()` guard would then leave `last` unmoved, so the record's own text would be lost, and the self-test would stay green. This is a real coverage gap with no effect on behaviour now, so it is low. | sound | criterion-asserts-what-its-own-command-cannot-show | class:observed-by-claim-no-arm-discharges |
| 12 | verification | tools/workflows/unattended-build.test.sh@a5a9ae3e:1522 | low | low | confirmed | Spec 2 AC2 requires the three spans "in this order". `has` (tools/workflows/unattended-build.test.sh@a5a9ae3e:362) is a plain substring test, `case "$2" in *"$3"*`. The four QF2 arms check that each span is present, and the `"$f\|"`/`...agent.\|` suffix anchors only the last span to the end. If the exit-0 branch and the spec-writer branch traded places in unattended-unit.js, all four arms would still pass. The ordering AC2 states would then go unchecked. This is a test gap with no effect on behaviour now, so it is low. | sound | criterion-asserts-what-its-own-command-cannot-show | class:a-grep-for-a-word-is-a-presence-probe |
| 13 | intent | tools/workflows/unattended-unit.js@da3ce7f2:653 | medium | - | refuted | tools/workflows/unattended-unit.js@da3ce7f2:653 says 'Where it refuses with a line saying the spec writer folds the records'. This is unquoted prose that describes what the line says. It does not present a literal key: there are no backticks around it, while every other literal in that order is backticked. The verb's exit-1 line, built at tools/memory-tree/build_records.py@ec5ccb45:2173 as '<record> · the spec writer folds it · Hand-off ..., Risk ...: the fold rewrites a section', does say that the spec writer folds the record. So a reader of the order matches it, and it does not fall into 'any other line'. The risk in spec 2 §5 ('Unit 1's refusal line must say the spec writer folds the records') is met by the line as it is. The help page backticks the exact key and the order paraphrases it. That is a wording difference with no reachable misroute I could establish, and the finding is medium-graded, so it is refuted. | sound | - | - |
| 14 | intent | tools/workflows/unattended-build.test.sh@a5a9ae3e:1521 | medium | medium | confirmed | Spec 2 §7 says its New arm 'covers AC1 AC2 AC3'. The QF2 arms at tools/workflows/unattended-build.test.sh@a5a9ae3e:1521-1524 are four `has` presence checks. AC3 needs the BASE spec-writer route from 'write a fold record at' to its end, and the BASE prefix through 'there is nothing to fold.', to survive byte for byte, including the passBase/writes pair of runs. No arm checks that. The FF3 arms at 1510-1514 cover only scattered fragments, so they would miss, for example, a changed 'numbered `-fold-2`' or `**Serves:**` sentence. AC1's ordering (the verb before `--input spec=`) is not checked by any arm either. The ledger and the spec record suite coverage that the suite does not provide. The effect is contained to test coverage of one order text, so severity is medium. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 15 | intent | memory/builds/dQuickFold/spec/2026-12-14-spec-TOOL-dQuickFold-4.md:179 | medium | medium | confirmed | `git show cbfe5ed8:tools/playbook/writing_practice.py` already carries the pinned-facts arm in `check` (LEG_ARMS line 86, usage line 3). The diff leaves tools/playbook untouched: no file under it appears in the diffstat. So AC5's probe, a planted '8660 bytes' line graded by `writing_practice.py check`, exits 1 at BASE and after alike, and it cannot red because of this unit. Even so, spec 4 §7 says 'AC4 and AC5 are direct probes, each observed red at BASE and green after'. The acceptance ledger lists AC5 as owed to the main loop at the close, so the close would record S6 as evidenced by a probe that exercises nothing the diff changed. The behaviour that actually changed, the grant admitted by scratch-guard, is covered by AC4, so the damage is a misleading coverage claim rather than an unverified change. Severity is medium. | sound | - | class:criterion-asserts-what-its-own-command-cannot-show |
