**Serves:** diff-review TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53
**Caused-by:** TOOL-dIndexedDesign-1

# dIndexedDesign: Tier-2 closing diff review, round 1

*2026-12-27. Adversarial pass over the cumulative diff landing on main: five finder lenses (gov-reviewer), four skeptic batches told to refute each finding (gov-skeptic), and one synthesis (gov-synthesizer). The range holds the 40 units of build dIndexedDesign. Each `<path>@<sha8>:<line>` below pins the file's blob at the reviewed tip. PINNED at that tip.*

Reviewed range: bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f...ca70ced9af1aa662e6cb16ea093094dba0c3cd2a. ROUND: 1.

## Verdict: CLEAN WITH FIXES

No blocker. One high, fourteen medium and one low item stand, each covering one confirmed finding.

- Fix the high (H1) first. A coverage review that confirmed contradictions can be handed on as a CLEAN record when its synthesis returns no report path.
- M5 stalls an unattended run once this repository restores `design.coverage refuse`. It is masked today by `coverage = "warn"`.
- M1 and M9 change the same call, `derive_tag_bundles`, so fix them together.
- M10 and M12 change the same printed tail, so settle M12's wording before M10 arms it.

## Review shape

Intensity full, raw 16, confirmed 16, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 0 blocker, 1 high, 14 medium, 1 low (16 items).

Tally by raw confirmed finding: 0 blocker, 1 high (id 3), 14 medium (ids 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16), 1 low (id 13), 16 in total.

No two findings describe one defect, so nothing is merged. Every binding grade is kept.

## Run integrity

- Lenses: 5/5 returned, 0 died. Skeptic batches: 4/4 returned, 0 died.
- 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound (ids 3, 8, 10, 12, 13, 16), 4 judged UNSOUND (ids 1, 6, 14, 15), 6 judged INSTANCE-ONLY (ids 2, 4, 5, 7, 9, 11), 0 with none proposed, 0 not judged. An unsound fix is replaced below by the skeptic's corrected one. An instance-only fix is replaced by the skeptic's class-level one.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: none. 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: supplied for security, correctness, seams, verification and intent.
- Intent: 8 spec documents supplied as `specs`.
- Checklist: 140 items, acquired by the harness from `--for-diff bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f..ca70ced9af1aa662e6cb16ea093094dba0c3cd2a`, each assigned to exactly one of 5 lenses: 28 to each.
- By design: 1 invariant from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin is flagged.
- Dispositions: unclassed `refuse`. 140 class slugs were handed, and 261 leg names were read from tools/gate-legs.json.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.

Every counter that gates completeness is zero.

## High

### H1. A coverage review with confirmed findings is handed on as CLEAN when its report path is empty (id 3)

**Where:** `tools/workflows/unattended-build.template.js@8ad4c147:3934`, the hand-out. The missing refusal belongs near line 2624, where the reading is taken. The rendered `unattended-build.js` carries the same lines.

**What is wrong:** the coverage-only branch reads an empty `coverageReading.report` as proof that the reading confirmed nothing. The callee can return an empty report beside real findings. `tier2-review.js` types the synthesis `path` as a bare string (line 4437) and returns `report: synth?.path || null` beside `exit: 'complete'` and an integer `confirmed` (line 4704). The audit branch throws on exactly this shape (line 2704). The coverage branch checks only that `exit` is a string and is not `deferred-platform`. It never reads `cov.unverified`.

**Consequence:** under `every-exit` with no spec audit declared, the hand-out tells the caller to write a record headed `## Verdict: CLEAN` that serves `coverage-lens` for every subject. `read_lens_readings` accepts that record as an unblocked reading. The Design exit then admits specs whose confirmed contradictions are lost. The path is narrow, because the synthesis must return an empty path.

**Fix (judged SOUND by the skeptic):** derive the clean case as `cleanRound` does: `Array.isArray(cov.confirmed) && cov.confirmed.length === 0 && cov.lensesDead === 0 && !cov.unverified`. Where the reading is not clean and `cov.report` is empty, throw as the audit does. Choose the CLEAN record text on that predicate, never on the missing report.

**Left-shift gate:** an arm in `unattended-build self-test` whose callee returns `{exit:'complete', confirmed:1, report:null}` and expects the throw. See it fail first. Drive the audit and coverage branches from one table of callee return shapes, so a shape added for one is graded on the other.

## Medium

### M1. The new bounded child reads bound the verdict and not the wall clock (id 1)

**Where:** `tools/memory-tree/gen_build_index.py@4624d2f5:4295` (`run_audit_read`). The same shape is new in `tools/memory-tree/design_lib.py@68fe017a:967` (`derive_tag_bundles`), in `tools/loop/witness_readers.py@79a4de26:39` (`read_decompose_witness`, 120s) and in the 120s call this diff adds to `tools/memory-tree/plan_streams.py` (line 390). (PINNED at the review.)

**What is wrong:** `subprocess.run(capture_output=True, timeout=...)` kills only the direct child on Windows, then waits for end-of-file on pipes a surviving grandchild still holds. `AUDIT_DEFAULT_SH` makes this certain: its `exec 3>&1` hands the captured stdout to every command the evaluated conf starts.

**Consequence:** with the bound set to 3s and a conf holding `sleep 12`, the refusal `its reader outlived 3s` arrived after 12.07s. A landed `.unattended.conf` that hangs therefore holds `gen_build_index.py --design-exit` for the whole hang, and the surviving process is left running. The answer is late and never wrong. (PINNED at the review.)

**Fix (the skeptic's correction; the finder's proposal was REJECTED):**
- Send each child's stdout and stderr to temporary files, never pipes, and feed stdin from a file.
- Start it with `Popen`, with `start_new_session` on POSIX, and call `proc.wait(timeout=bound)`.
- On expiry call `run_tree_kill` and raise without waiting for end-of-file. Otherwise read the files back. This is the shape of `run_bounded` in gotchas.py, extended to return the output.
- Apply it to all four calls named above.

The tree kill alone does not cure it. The skeptic ran it over pipes with a 2s bound: the kill returned at 2.2s and end-of-file came at 13.0s, because `taskkill /T` misses the MSYS `sleep`. (PINNED at the review.)

**Left-shift gate:** an arm in `build-index selftest` that evaluates a conf holding `sleep 15` under a bound of about 2s and asserts both the elapsed time and the refusal text. For the class, a source scan that reds a `subprocess.run` call carrying both `capture_output` and `timeout` in a shipped kit, with a ratchet over the existing sites. (PINNED at the review.)

### M2. A failed git read of the project's audit default is answered as "no default declared" (id 2)

**Where:** `tools/memory-tree/gen_build_index.py@4624d2f5:4316` (`read_audit_default`). The same predicate's next source has the same defect at line 4335 (`check_placed_audit`).

**What is wrong:** every non-zero exit of `git show <landed>:.unattended.conf` returns `(rev, "")`, the answer for a project with no default. A missing or corrupt object, or a promisor fetch that fails, reads the same way. The docstring of `check_spec_audit_declared` promises the opposite: a read that did not finish is a Problem, and only a missing key reads absent. `check_placed_audit` reads `text or ""`, so a blob that could not be read counts as a record that declares nothing.

**Consequence:** this is a fail-open. Under `design.coverage.semantic with-spec-audit` with `review.design` at `opt-in`, a project whose landed conf dates `SPEC_AUDIT_DEFAULT` is read as declaring no audit. `--design-exit` then owes no coverage reading and admits the unit. Git must fail on that one blob, so the path is narrow.

**Fix (the skeptic's class-level fix):** in `read_audit_default`, run `git ls-tree -z <rev> -- .unattended.conf` first. Exit 0 with empty output means no conf. A non-zero exit is a Problem. A non-zero `git show` on a listed entry is a Problem carrying git's stderr. In `check_placed_audit`, treat a None text for a path that `read_tree_paths` listed as a Problem naming the path and revision. The finder's proposal, the `ls-tree` split alone, cures the cited instance alone.

**Left-shift gate:** one arm per source in `build-index selftest` that removes the loose blob from the scratch repository and expects the refusal.

### M3. The Python section readers end a section at a fenced `## ` line, and the shell twins do not (id 4)

**Where:** `tools/memory-tree/design_lib.py@68fe017a:716` (`read_spec_edges`) and line 1100 (`read_rev_log`). `extract_gates` at line 1006 and its inline copy in `tools/memory-tree/seen_red.py` (line 88) have the same defect.

**What is wrong:** this diff made the shell readers skip fenced headings, and left these Python readers ending the section at any `## ` line. The Python side also now demands the exact title `Non-goals (OUT)`, while `read_consumes_from` and the Edges arm of check-memory-hygiene.sh still accept the numbered `Non-goals` prefix. The docstring says the two readers must agree on every id-shaped consumes-from target. At the base they did.

**Consequence:** a spec with a fenced `## Example heading` above `### Edges`, or with the title `## 3. Non-goals`, yields its edge in shell and `[]` in Python. The build-order region, the hands-off and Interfaces joins and the `**overlaps**` acknowledgements lose edges that `--dispatch` still enforces. `read_rev_log` drops every revision after a fenced `## `, so an approver citation there reads as absent.

**Fix (the skeptic's class-level fix):**
- End a section only on a `## ` line outside a fence, in `read_spec_edges`, `read_rev_log`, `extract_gates` and the byte-identical `arm_walk` copy in seen_red.py.
- Keep the section's other lines, fenced ones included, visible to the bullet and entry matchers, as the shell twins do. Walking `unfenced_lines` over the whole body would drop fenced edge bullets the shell reader still prints.
- Settle one title rule for the numbered Non-goals form across `SPEC_HEADING`, `read_consumes_from` and the Edges arm of check-memory-hygiene.sh.

The finder's proposal covers the two cited functions, so it cures the cited instance alone.

**Left-shift gate:** add the fenced-heading spec and the bare `Non-goals` title to the `edges-agreement` case and to contract 4 of the `marker contracts` leg, plus a fenced-heading case for the Revision log and Gates readers.

### M4. `check_symbol_defined` denies ordinary definitions, so a correct MUST fails hygiene (id 5)

**Where:** `tools/memory-tree/tree_lib.py@026bd373:1410` (`DEFINITION_SHAPES`).

**What is wrong:** the shape table has gaps. The `.sh` row has no assignment, the `.py` assignment admits no leading whitespace, and the `.js` row has no method. Code extensions with no row, such as `.mjs` and `.ts`, fall back to key shapes that match no function or class. The function returns False for `CAP=3` in a shell file, for a class attribute or a dataclass field in Python, and for `export function foo` in `.mjs`.

**Consequence:** a scout record with a MUST on one of these gets `names X and defines it nowhere`, which fails hygiene check 32. The only way to clear it is to downgrade a correct MUST.

**Fix (the skeptic's class-level fix):**
- Apply the finder's shapes. Add a `.sh` assignment, `[ \t]*(?:(?:export|readonly|local|declare|typeset)[ \t]+(?:-\w+[ \t]+)*)?%s\+?=`, allow leading whitespace on the `.py` assignment, and add a method or property shape to `.js`.
- Map `.mjs`, `.cjs`, `.ts`, `.tsx` and `.jsx` to the `.js` row.
- Accept a bare annotated Python name, `[ \t]*%s[ \t]*:[ \t]*\S`. Preferably resolve Python definitions with `ast` at any scope, which also keeps a call's keyword argument from reading as one.
- Use whole-token matching on non-comment lines for any code extension with no row.

The finder's proposal keeps `=` mandatory, so a dataclass field stays refused. It cures the cited instances alone.

**Left-shift gate:** one arm per shape in `memory-hygiene self-test`, each with a comment-only twin that must stay False. Before arming, run the predicate over the symbols the codebase map already resolves and print the count it denies.

### M5. After an audited run, the harness orders a dispatch the Design exit refuses (id 6)

**Where:** `tools/workflows/unattended-build.template.js@8ad4c147:3809`, with the two disagreeing readers at `tools/memory-tree/gen_build_index.py@4624d2f5:4381` (`read_lens_readings`, read by `cmd_design_exit`) and `cmd_audit_pins`.

**What is wrong:** two guards answer "is this unit's audit still current" differently. `--audit-pins` goes through `derive_past_pin_ids`, so a unit moved only by its audit's own fold reads `current`. `read_lens_readings` has no such exemption and prints `past <M>`. It also prints `blocked` for every unit a BLOCKED audit pinned, whichever unit the blocker was about. In the harness, `coverageReads` and `coverageHeld` both require `!specAudit`, so the audited hand-out says nothing of a coverage reading.

**Consequence:** the catalogue defaults are `design.coverage refuse` and `every-exit`. Under them, an audited chain build that folds a finding is told to dispatch its roster, and the driver's `check_design_exit` refuses it. The unattended run stalls on an instruction its own driver refuses. The refusal is loud, so no result is wrong. This repository's `coverage = "warn"` masks it, and the owner is due to restore the default.

**Fix (the skeptic's correction; the finder's proposal was REJECTED):**
- Have the audited hand-out name the folded and promoted ids whose header revision is past the audit's pin. Have it order a committed `coverage: only` review over them before the first `--dispatch`.
- Make `blocked` in `read_lens_readings` unit-scoped. For a `spec-audit` record, count BLOCKED only against the units its confirmed blockers name on their `**Specs:**` lines, so an unaffected unit at an unchanged revision reads as covered. A unit a blocker does name clears by its fold's revision bump and that new reading.

**Left-shift gate:** arms for a folded unit and for an unaffected unit in a BLOCKED audit in `build-index selftest`, and one for the hand-out text in `unattended-build self-test`.

### M6. The review resume key does not move when a lens brief, the emit text or the coverage brief changes (id 7)

**Where:** `tools/workflows/tier2-review.template.js@3869cf05:3109` (`REVIEW_SHAPE`).

**What is wrong:** the diff rewords all five unit-spec lens briefs and the `emit-spec` prompt, and adds a coverage brief. `REVIEW_SHAPE` stays `lenses5-r5`. The comment above it says a change to a prompt, a schema or the lens set moves the literal. `inputPrint` hashes the literal, the probe rules and the walk rules, and none of those prompt texts.

**Consequence:** keys from before this landing miss today, because the probe-policy text also changed and does join the print. The exposure is the next prompt edit. After it, a `workerType: 'none'` re-run over the same blobs reuses `find-coverage.json` written under the old brief, and `--design-exit` accepts it as a reading.

**Fix (the skeptic's class-level fix):** join to `inputPrint` the text of every prompt a keyed file is written under. That is the selected lenses' briefs, the finder, emit and skeptic sections of PROMPTS for the run's kind, and the coverage section when `coverageRuns`. Move the literal to `lenses5-r6` once for this landing. The finder's proposal joins only the coverage text, so it cures the cited instance alone.

**Left-shift gate:** an arm in `tier2-review self-test` that changes each such text in turn and expects a different review key.

### M7. The strict set check reds an attended set record over the right pieces (id 8)

**Where:** `tools/unattended/check-playbook.sh@1ff2b5c6:256` as the finder cited it. In that blob the comparison sits in `check_set_records`, lines 485 to 498. The writer that does not match is the records-root branch of `verb_record_set`, near `tools/unattended/unattended.sh@5b7ce848:20093`.

**What is wrong:** `check_set_records` fails a record as `superseded` unless its `set:` line equals `derive_set_identity`, the piece hashes sorted under `LC_ALL=C` and comma-joined. Only the slug path writes that value. The attended path stores the caller's `--set` string verbatim, empty included. VERBS.template.md asks for an "ordered hash list" and never states the sort.

**Consequence:** correct hashes in another order, a space after a comma, or an omitted `--set` all red the new `playbook set check` leg. Its message, that the verdicts were taken over another set, is then false. The leg has `guard = []`, so every later bar reds until the record is rewritten.

**Fix (judged SOUND by the skeptic):** on the records-root path, derive the identity with `derive_set_identity "$RP_ROOT" "${RP_RUN:-$slug}"` when the run has piece records there. Then refuse a `--set` naming a different set of hashes, or normalise it by splitting on commas, trimming and C-sorting before the write. At the least, state the sort order in VERBS.

**Left-shift gate:** an arm that records two pieces attended, passes their hashes in reverse order, and expects `check-playbook.sh --sets` to exit 0. Write the pair through the driver's own verb, so the leg is graded on what a writer produces.

### M8. The carries tally cache is keyed on too few of the files that decide its counts (id 9)

**Where:** `tools/memory-tree/design_lib.py@68fe017a:2387` (`read_carried_tallies`).

**What is wrong:** the `carried-clauses` store is keyed on design_lib.py and tree_lib.py. This diff moved the counting to `read_clause_bindings`, which parses `**Edges:**` lines through the playbook kit's edge_grammar.py and the id grammar. Under `strict=False`, any refusal, an unresolvable playbook kit included, silently returns the bindings without the edges. That short count is stored too.

**Consequence:** installing the kit or fixing the grammar moves no key, so later runs extend the short count. The carries join's `stopped` arm then stays silent on a clause an earlier revision carried and this one drops. The clause passes `design.coverage refuse`, and a cold read in another clone answers differently for the same commit. It takes a clause bound by an edge plus a kit or grammar change between runs.

**Fix (the skeptic's class-level fix):**
- Key the store on every module that decides a binding: design_lib.py, tree_lib.py, the memory-tree kit's id_grammar.py and backlog.py, and the resolved playbook kit's edge_grammar.py and tag_index.py.
- Put a fixed marker in the item's fields when the playbook kit does not resolve.
- Hold the list in one named function that the test calls too, and update the docstring.

The finder's proposal leaves out tag_index.py, which supplies the edge grammar's tag forms, so it cures the cited instance alone.

**Left-shift gate:** an arm in `spec-tokens self-test` that stores a tally with the playbook kit hidden, restores the kit, and compares the counts with `derive_whole_tallies`.

### M9. `--bundle` refuses on a cold tag index, and no arm reads a bundle (id 10)

**Where:** `tools/memory-tree/design_lib.py@68fe017a:968` (`derive_tag_bundles`).

**What is wrong:** the call borrows the ask-probe's 30s bound. In a fresh clone with a cold tag index, `--bundle feature.playbook-mode` was refused at the bound twice in a row. `gov_tag.py bundle` run directly then took 5m25s, and `--bundle` answered in 18.9s after it. Retrying does not warm the index. The only test use asserts the refusal for a missing playbook kit. (PINNED at the review.)

**Consequence:** the house index (`tools/codebase-map/house_index.py`, lines 117 to 119) sends every reuse scout here for a tag-named anchor. On a cold tree the scout falls back to the bare path, so the `design.seams` bundle read does not happen. No suite can go red on it.

**Fix (judged SOUND by the skeptic):** give this call its own bound sized to a cold index build, or build the index before the bounded read. Make the change together with M1's, which replaces how the same call is bounded.

**Left-shift gate:** an arm in `spec-tokens self-test` that runs `--bundle` over a small committed fixture with the playbook kit present and compares its lines with `gov_tag.py bundle`. Stage it red with `derive_tag_bundles` returning `{}`.

### M10. No arm asserts the `design.coverage.semantic` tail of the spec-audit line (id 11)

**Where:** `tools/unattended/unattended.sh@5b7ce848:12873` (`read_coverage_semantic`), and the six `print_spec_audit_line` outputs that append its value.

**What is wrong:** every assertion on a `unattended: spec-audit — ...` line is a prefix match that stops before the tail. The only mention of the key in the suites writes a fixture policy file and asserts nothing.

**Consequence:** the tail is the documented source of the `coverageSemantic` value the main loop passes to the build harness (memory/guides/UNATTENDED-VERBS.md, lines 1305 and 1618). The harness reads an absent value as `off`. A dropped, misspelled or stuck tail leaves every suite green and silently runs no coverage reading the policy owes.

**Fix (the skeptic's class-level fix):**
- Assert the whole tail on each of the six branches: policy opted in, project default, placement, README, policy not owed, and not owed opt-in. Extend the existing hits on those lines or add a sliced-function table.
- Assert the three value cases as well: an unset key gives `every-exit`, a committed `with-spec-audit` gives itself, and no policy kit gives `unread (no policy kit resolves beside this kit)`.
- Raise the floors.

The finder's proposal varies the value and not the output branch, so it cures the cited instance alone.

**Left-shift gate:** those arms in the driver suite, staged red once with `cov=""` and once with `$cov` removed from one branch.

### M11. The two real Design witness readers are run by no test (id 12)

**Where:** `tools/loop/witness_readers.py@79a4de26:65` (`WITNESS_READERS`).

**What is wrong:** `read_decompose_witness`, `read_reentry_witness` and their helper `read_record_commits` appear only in that file. The position plants replace the table with a stub lambda for the unrelated item `item.build.resolve`.

**Consequence:** this diff deletes the `[[stand-in]]` rows of `item.design.decompose` and `item.design.reentry`, so these two functions alone decide whether `position.py` reads those items as witnessed. A reader that always answers held, or never does, passes every selftest. The shipped code reads correctly, so this is a missing check and no live wrong answer.

**Fix (judged SOUND by the skeptic):** add position plants, or a small arm beside them, that call the real `WITNESS_READERS` over `design_lib.py --decompose-fixture`. Expect `feature` held with its commit and `unknown-unit` not held. For re-entry, use one repository with a committed `diff` record (held) and one without (not held).

**Left-shift gate:** those plants in `loop position fixtures`, staged red with `read_decompose_witness` ignoring the exit code and with `read_reentry_witness` returning True. Add a check that every key of `WITNESS_READERS` is named by at least one plant that runs the real table.

### M12. A build that owes no coverage reading is told `every-exit` and gets one (id 14)

**Where:** `tools/unattended/unattended.sh@5b7ce848:12883` (`print_spec_audit_line`), with the consumer at `tools/workflows/unattended-build.template.js@8ad4c147:2164` (`coverageOwed`).

**What is wrong:** unit 16 says a blank `SPEC_CARRIES_CUTOFF` turns everything below it off, and that nothing reads policy then. The preflight line always prints `design.coverage.semantic`, whose catalogue default is `every-exit`. It checks neither the cutoff nor whether the build is a chain build of the design view. The Design exit checks both.

**Consequence:** in an adopter tree with the key blank, or for any build the design view does not name, each harnessed build without a spec audit spawns a coverage finder over specs that carry no clause. It is then ordered to commit a `coverage-lens` record nobody owes. A deferred coverage agent also stops the hand-out. The cost is wasted work, not a wrong result.

**Fix (the skeptic's correction; the finder's proposal was REJECTED):** make the preflight line end in the bare token `off` when `SPEC_CARRIES_CUTOFF` is blank or the build is no chain build of the design view. Print the reason earlier on the line, before `design.coverage.semantic`. The caller passes on the value the line ends with, and the harness admits only `every-exit`, `with-spec-audit` or `off`, so a reason after the token would be refused.

**Left-shift gate:** driver arms for a blank cutoff and for a non-chain build, each requiring the line to end exactly in `design.coverage.semantic off`.

### M13. A declared root file that does not exist yet escapes the boundary check (id 15)

**Where:** `tools/memory-tree/design_lib.py@68fe017a:1825` (`check_feature_designs`).

**What is wrong:** unit 8 S5(f) makes a unit's declared write path outside every `Boundary` a finding. The code adds `and ("/" in w or pathlib.Path(root, w).is_file())`, so a root file the unit plans to create is dropped before the boundary test. The docstring, the CLI population line and the spec do not mention the exemption.

**Consequence:** with `Boundary: tools/fix/`, a unit whose Files touched lists an absent `NEWFILE.md` passes `design_lib.py --decompose` with exit 0, and `read_decompose_witness` reports the item held. The finding prints only once the file has landed and the boundary is already crossed.

**Fix (the skeptic's correction; the finder's proposal was REJECTED):** grade a slashless word as a boundary finding when it exists in the tree or ends in a known file extension. An absent `NEWFILE.md` is then reported and a policy key such as `design.forks` is not. Print every other dotted slashless word on the population line as ungraded, and state that limit in the docstring and in S5(f). Reporting every slashless word would make a policy key in backticks a false finding.

**Left-shift gate:** two decompose plants, one unit declaring an absent root file, which must be found, and one naming a policy key, which must not.

### M14. Grown suites keep the budgets measured before they grew (id 16)

**Where:** `tools/run-gates/selftest-budgets.txt@f0f40040:55` (`build-index selftest`).

**What is wrong:** the diff adds `test_seams_records`, `test_reentry_joins` and the serial `plan_streams.PLANTS` loop to that selftest. Its row stays at 140, "worst of 10 readings 88s, x1.5". The skeptic timed the loop's 19 cases at 24.2s. That moves the worst reading to about 112s, which is about 168s at the file's own factor. The finder also names the rows of `spec-tokens self-test`, `tier2-review self-test`, `unattended-build self-test`, `memory-hygiene self-test`, `unattended playbook selftest` and the driver shards. The skeptic did not time those. The diff moved only four loop rows. (PINNED at the review.)

**Consequence:** the next self-test run can breach its budget for a cause that is neither a regression nor load, and the row's evidence describes a smaller suite. A cut at the leg's 350 ceiling looks unlikely from this figure.

**Fix (judged SOUND by the skeptic):** time each grown suite once at the close and re-declare its row, or scale it as a PINNED proxy the way the loop rows were, naming the units that added the arms. Start with `build-index selftest`, and re-derive its ceiling in tools/gate-legs.json from the same reading.

**Left-shift gate:** extend `every held leg is budgeted, every budget row resolves` to print each budget row whose suite file gained arms since the row last moved.

## Low

### L1. Two driver section readers gained the tagged heading form with no arm (id 13)

**Where:** `tools/unattended/unattended.sh@5b7ce848:20196` (`check_chain_fold`, Revision log) and line 12846 (`print_owner_writes`, Scope).

**What is wrong:** both patterns gained the `[section...]` alternative and a fence rule. No driver fixture holds a tagged heading, and the fold and owner-write arms hold no fence. Contract 4 of marker-contract.test.sh runs only `plan_state` and `read_consumes_from` from this kit.

**Consequence:** none today. Both patterns read correctly, and `SPEC_TAGS_CUTOFF` is blank. Once it is armed, a broken Revision log match would refuse every chain round, and a broken Scope match would print `names no key` for owner-only writes, with every suite green.

**Fix (judged SOUND by the skeptic):** add both to contract 4's shell readers by slicing their awk as `plan_state` is sliced. Alternatively, add one tagged and one fenced Revision log spec under the FA11 arms, and one tagged Scope spec under the PD4 arms, in unattended.test.sh.

**Left-shift gate:** the `marker contracts` leg, with both readers in contract 4. Stage each red by dropping the `\[section...\]` alternative from the pattern.

review-shape kind=diff-review round=1 intensity=full at=synth raw=16 confirmed=16 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=14 low=1 agents=10 out-tokens=172114 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/memory-tree/gen_build_index.py@4624d2f5:4295 | medium | medium | confirmed | Reproduced on this node. With PROBE_TIMEOUT_SECONDS=3 and a conf blob holding `sleep 12`, run_audit_read raised 'its reader outlived 3s' only after 12.07s, so the bound limits the verdict and not the wall clock. The code is new in this diff. The two siblings it names, tools/memory-tree/design_lib.py@68fe017a:968 and tools/loop/witness_readers.py@79a4de26:40, have the same capture_output plus timeout shape and are also new. The effect is contained: a late refusal and a surviving process, never a wrong answer. The fix as written does not cure it. I ran the canonical run_tree_kill block on the same child over pipes with a 2s bound: the kill returned at 2.2s, but EOF arrived only at 13.0s, because taskkill /T misses the MSYS `sleep`. The canonical file's own docstring says a caller must bound itself by sending output to a file, never by this kill alone. The fix also omits plan_streams.py, where this diff adds another capture_output call with timeout=120. | unsound | bounded-through-a-pipe-is-unbounded | class:bounded-through-a-pipe-is-unbounded (PINNED at the review.) |
| 2 | security | tools/memory-tree/gen_build_index.py@4624d2f5:4316 | medium | medium | confirmed | tools/memory-tree/gen_build_index.py@4624d2f5:4316 returns (rev, '') on any non-zero `git show`. I stubbed run_git to exit 128 with a fatal read error, and read_audit_default returned the sha and '' with no Problem. That contradicts check_spec_audit_declared's docstring, which makes a read that did not finish a Problem and lets only a missing key read absent. Spec 52's table allows 'absent' only for no conf or a blank key. The result is a fail-open, reachable only when git fails on that one blob, so medium. The proposed ls-tree split cures this line. The next source in the same predicate has the same defect: check_placed_audit reads `text or ""` over read_blobs_at_rev, which returns None for a missing or undecodable object although the path came from ls-tree, so a failed read of the owner's placed audit record also reads as not declared. | instance | - | class:swallowed-delegate-reads-as-clean |
| 3 | correctness | tools/workflows/unattended-build.template.js@20f7d6bf:3934 | high | high | confirmed | Read in both files. tools/workflows/tier2-review.js@18516ddb:4437 types the synthesis `path` as a bare string, and line 4704 returns `report: synth?.path \|\| null` beside `exit: 'complete'` and an integer `confirmed`. The coverage branch at unattended-build.template.js 2624-2630 checks only that `exit` is a string and is not deferred-platform. The hand-out at 3934 then branches on the empty report alone and tells the caller to WRITE a record saying the reading 'confirmed nothing', with `## Verdict: CLEAN` and serving coverage-lens for every subject. The audit path throws on exactly this shape at 2704. read_lens_readings takes a CLEAN verdict as an unblocked reading, so a review with confirmed findings is certified clean. The path is narrow because the synthesis must return an empty path, so high. The proposed predicate matches both genuine clean returns (confirmed [], lensesDead 0, unverified absent or 0), and throwing otherwise mirrors the audit branch. | sound | - | class:invariant-held-on-one-admission-path |
| 4 | correctness | tools/memory-tree/design_lib.py@68fe017a:716 | medium | medium | confirmed | Probed directly. read_spec_edges returns the edge for a plain `Non-goals (OUT)` section, [] when a fenced `## Example heading` precedes `### Edges`, and [] when the title is `## 3. Non-goals`. read_rev_log with a fenced `## x` between rev-1 and rev-2 returns only rev-1. The shell read_consumes_from now guards the section end with fence == "" and still accepts the bare numbered `Non-goals` prefix, as tools/memory-tree/check-memory-hygiene.sh@d4ea88dd:2576 does. At the base both readers were fence-blind and both matched the prefix, so this diff introduced the disagreement the docstring forbids. The effect is contained: the generated columns and joins lose edges, while --dispatch still reads them. The fix covers the two cited functions only. extract_gates (tools/memory-tree/design_lib.py@68fe017a:1006) and its inline copy at tools/memory-tree/seen_red.py@be396180:88 still end the section at any `^## `, fenced or not, although this diff made their heading match fence-aware. The fix's first option, walking unfenced_lines in read_spec_edges, would also drop fenced edge bullets that the shell reader still prints. | instance | - | class:two-answers-to-one-question |
| 5 | correctness | tools/memory-tree/tree_lib.py@026bd373:1410 | medium | medium | confirmed | I ran check_symbol_defined at HEAD. It returns False for `CAP=3` and `readonly CAP=3` in .sh, an indented class attribute in .py, a class method in .js, and `export function foo` in .mjs or `export const foo = 1` in .ts. The table at tools/memory-tree/tree_lib.py@026bd373:1410 has no shape for any of these, and an unknown extension falls to KEY_SHAPES. check_reuse_scout (tools/memory-tree/tree_lib.py@026bd373:1524) turns that False into 'names X and defines it nowhere', a hygiene finding on a correct MUST. Spec 38 S27 asks only for 'a definition shape', so these omissions are not by design. The effect is a false red on scout records. The proposed fix cures the cited shapes, but the class is ordinary definitions with no shape, and I also probed `class A:\n    rev: int`, a dataclass field, which returns False. The fix keeps `=` mandatory, so that one stays refused. | instance | - | class:predicate-designed-without-a-run-over-the-tree |
| 6 | seams | tools/workflows/unattended-build.template.js@20f7d6bf:3809 | medium | medium | confirmed | read_lens_readings and cmd_design_exit compare the pin with the header revision and have no audit-fold exemption, so a unit folded after its audit prints `past <M>`. cmd_audit_pins goes through derive_past_pin_ids, which exempts that fold and reads `current`. In the harness, coverageReads and coverageHeld both derive from `!specAudit`, and the audited routes (renderChainAction, or 'dispatch the roster below') say nothing of a coverage reading. Under the catalogue defaults `refuse` and `every-exit`, check_design_exit then refuses BUILDING and `--dispatch`. This repo's `coverage = "warn"` masks it. The refusal is loud, so the effect is a stall and not a wrong result. The fix fails on both branches for a blocked unit. The exemption does not touch `blocked` for an unfolded unit. In the second branch, a `coverage: only` re-read at the same revision cannot clear it, because `at[rev] = at.get(rev) or BLOCKED` keeps any BLOCKED record standing until the revision moves. | unsound | two-guards-one-question-two-answers | class:two-guards-one-question-two-answers |
| 7 | seams | tools/workflows/tier2-review.template.js@10160bdd:3109 | medium | medium | confirmed | REVIEW_SHAPE is `lenses5-r5` at the base and at HEAD, while the diff rewords the unit-spec lens briefs and the emit-spec text and adds the coverage brief. The comment above the literal says a prompt, schema or lens-set change moves it. inputPrint holds the literal, probeRules and walkRules, but no lens brief, emit text, COVERAGE_BRIEF or `coverage` value. The coverage file is reused on `file.key === reviewKey` alone, so a later rewording of that brief reuses the old `find-coverage.json` over the same blobs. The probe-policy text also changed and joins the print, so pre-landing keys miss today. The harm is limited to a `workerType: 'none'` re-run after a later prompt edit. The proposed fix makes only the coverage text move the key. The lens briefs and the emit text, the other instances the claim names, still depend on someone remembering to bump the literal. | instance | - | class:content-key-omits-a-supplied-input |
| 8 | seams | tools/unattended/check-playbook.sh@1ff2b5c6:256 | medium | medium | confirmed | verb_record_set's records-root branch passes `${RP_SET:-}` verbatim to record_set, which writes it as `set:`. Only the slug branch calls derive_set_identity. check_set_records under strict fails 11 `superseded` whenever that line differs from derive_set_identity's C-sorted, comma-joined list, so reversed order, a space after a comma or an omitted `--set` all red over the right pieces. VERBS says `--set <hash,hash>`, 'take the hashes from the piece records just written', and an 'ordered hash list', and never states the sort. The base check-playbook.sh had no superseded comparison, and the `playbook set check` leg is new with `guard = []`, so this diff made it reachable. It is a false red on the attended path and clears by re-recording. The fix's main form derives the identity on that path and refuses a differing `--set`. That uses the same function the check uses and covers order, spacing and omission. | sound | invariant-held-on-one-admission-path | class:invariant-held-on-one-admission-path |
| 9 | seams | tools/memory-tree/design_lib.py@68fe017a:2387 | medium | medium | confirmed | read_carried_tallies (tools/memory-tree/design_lib.py@68fe017a:2386) keys the store on design_lib.py and tree_lib.py only, while add_revision_tallies now counts through read_clause_bindings -> read_spec_edge_lines -> the playbook kit's edge_grammar.py and the id grammar. The base used parse_binding_lines, local to this file. Probe: a text with `**Edges:** implements=cl-dTrueNorth-0001@1a2b3c4d` under strict=False gives one carries binding, and gives [] with no exception once resolve_playbook_file refuses. That short count is then stored and extended on later runs. The `stopped` arm at tools/check-spec-tokens.py@a7b6c910:1513 reads those counts. The effect needs a clause bound by edge plus a kit or grammar change between runs, so it is contained. The proposed key is still incomplete: edge_grammar's tag FORMS and its loader come from tag_index.py (tools/playbook/edge_grammar.py@49959802:135-137, 321), which the fix does not name. | instance | - | class:content-key-omits-a-supplied-input |
| 10 | verification | tools/memory-tree/design_lib.py@68fe017a:968 | medium | medium | confirmed | Re-run in a fresh scratch clone at HEAD with a cold tag index: `design_lib.py --bundle feature.playbook-mode` was refused as killed at the 30s bound twice in a row (30.4s and 31.2s). `gov_tag.py bundle` run directly then took 5m25s, and after it the same --bundle call answered in 18.9s. In the real worktree, warm, it answers in about 20s. So a cold index refuses and retrying does not warm it. The only test use is tools/check-spec-tokens.test.sh@b3b6c75e:2973, which asserts the no-playbook-kit refusal. The scout text at tools/codebase-map/house_index.py@5c0a3062:117-119 does send readers here, with a stated fallback to the bare path, so the effect is contained. A bound sized to a cold build, or a build before the bounded read, plus a positive arm cures it. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails (PINNED at the review.) |
| 11 | verification | tools/unattended/unattended.sh@047a3c17:12873 | medium | medium | confirmed | Grep over tools finds `design.coverage.semantic` in the unattended suites only at tools/unattended/unattended.test.sh@0e73d4f1:9091, which writes a fixture policy file. Every hit on a `unattended: spec-audit — ...` line (6000, 6013, 6044, 6076, 13433 and others) and the case patterns at 9078-9079 stop before the tail. No assertion reads read_coverage_semantic's value or the `$cov` tail, while UNATTENDED-VERBS.md:1305 and 1618 make it the source of `coverageSemantic`, which tools/workflows/unattended-build.js@c94a3f13:2158 reads as off when absent. The three proposed cases vary the value, not the output branch: print_spec_audit_line has six separate echo sites that each append `$cov`, so a tail dropped from an unexercised branch, such as either policy one or placement, would stay green. | instance | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 12 | verification | tools/loop/witness_readers.py@79a4de26:65 | medium | medium | confirmed | git grep finds read_decompose_witness, read_reentry_witness and read_record_commits only in witness_readers.py. tools/loop/position.py@b970b9f1:2180 gives the witness-armed plants a stub lambda for another item, and no plant in position.py names item.design.decompose or item.design.reentry. The other test uses of those tags (budget, composition, gen_build_index) exercise moves and routes, not the readers. The diff removes both [[stand-in]] rows from loop.toml, and read_witness falls through to read_item_witness for these tags, so an always-true or always-false reader is caught by no check. The code itself reads correctly, so this is a missing check, not a live wrong answer. The fix runs the real table in held and not-held cases for both readers and stages each red, and --decompose-fixture exists to build the first. | sound | rule-stated-with-no-check-that-fails | class:consumer-armed-against-a-stub-of-its-producer |
| 13 | verification | tools/unattended/unattended.sh@047a3c17:20196 | low | low | confirmed | At the base both readers used the plain ordinal pattern (base lines 12613 and 19929). The diff added the tagged alternative and the fence rule at lines 12846 and 20196. A grep for `[section` over tools/unattended/*.test.sh finds only two comment lines and no tagged heading fixture. The fold arms (around 3294-3320) and the PD4 arms (around 11755-11790) use untagged headings and no fence. Contract 4 slices only `plan_state` and `read_consumes_from` from this kit. Its header does admit it cannot see 'a reader nobody added here'. SPEC_TAGS_CUTOFF is blank and both shipped patterns read correctly, so this is a latent gap in test coverage with no wrong behaviour today. The fix fits: every contract 4 row carries an ordinal, a tag or a none-form, so the bare heading these two readers deliberately admit does not clash with the table. | sound | rule-stated-with-no-check-that-fails | gate:marker contracts |
| 14 | intent | tools/unattended/unattended.sh@047a3c17:12883 | medium | medium | confirmed | `read_coverage_semantic` calls `policy.py get design.coverage.semantic` with no cutoff test, and `print_spec_audit_line` appends the value to every spec-audit line. The catalogue default is `every-exit`. VERBS.template.md:1618 tells the caller to pass that value, and `coverageOwed` in tools/workflows/unattended-build.template.js@8ad4c147:2164 tests only `!specAudit`, `every-exit` and a non-terminal unit. By contrast `read_design_exit` returns off on a blank SPEC_CARRIES_CUTOFF, and `cmd_design_exit` reads nothing for a build that is no chain build. Unit 16's section 2 preamble says blank turns 'everything below' off, and its Migration says nothing reads policy then. So such a build gets a coverage review and a record nobody owes. The effect is wasted work and a possible deferral, not a wrong result. The proposed fix is unsound as spelled: the caller passes the value the line ends on, and the harness admits only `every-exit`, `with-spec-audit` or `off` (tools/workflows/unattended-build.template.js@8ad4c147:926), so `off (SPEC_CARRIES_CUTOFF is blank)` passed on verbatim is refused. | unsound | - | class:off-switch-leaves-new-output-standing |
| 15 | intent | tools/memory-tree/design_lib.py@68fe017a:1825 | medium | medium | confirmed | Reproduced in a scratch repository built from the `boundary` plant. With the unit's write set to `tools/other/use.py` the boundary finding prints. With it changed to an absent `NEWFILE.md`, `check_feature_designs` returns []. Once NEWFILE.md exists in the tree, the finding prints. The clause `("/" in w or Path(root, w).is_file())` drops the word silently. The docstring defers to the CLI population line, which does not name the exemption, and spec S5(f) states none. The primary fix is unsound: `check_meet_path` documents that a policy key such as `design.forks` reads as a root file, so reporting every such word would make a backticked key under Files touched a false finding and turn the exit to 1. | unsound | - | class:parser-drops-rows-it-cannot-place |
| 16 | intent | tools/run-gates/selftest-budgets.txt:55 | medium | medium | confirmed | The budgets file changed in only the four loop rows, by commits 1914f744, 77fdd6fb, 4587a930 and 1a36ce44. `build-index selftest` still reads 140, 'worst of 10 readings 88s, x1.5'. The diff adds `test_seams_records`, `test_reentry_joins` and the serial `plan_streams.PLANTS` loop to that selftest. I ran that fixture's 19 cases directly and they took 24.2s in total. That one addition moves an 88s worst reading to about 112s, which at the file's x1.5 rule is about 168s, over the declared 140. Other rows of the same file record PINNED proxy scalings for additions of a second or two, so leaving this one unscaled departs from its convention. I did not time the other named suites. The effect is contained: a possible false cost breach and stale evidence, with no wrong product result. A cut at the 350 ceiling looks unlikely from this figure. | sound | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
