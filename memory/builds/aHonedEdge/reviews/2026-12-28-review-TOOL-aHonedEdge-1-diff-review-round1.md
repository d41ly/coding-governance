**Serves:** diff-review TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7
**Caused-by:** TOOL-aHonedEdge-1

# aHonedEdge: Tier-2 diff review of the improve kit, the driver's owed step and the trial record, round 1

Tier-2 · 2026-12-28 · adversarial fan, full: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds a new kit, `tools/improve/`: `prove.py` grades one commit against its parent, `measure.py` picks files, and `improve.py` opens, settles and lands one improvement step. It also holds the unattended driver's check for that step, two policy keys and the trial's record. Every line ref in the items is pinned to its blob at the reviewed sha `8f3fbd1e`. The refs in the appendix are the finders' own.

**Reviewed range:** `b27853ec2fa5e5c54cb26e0f3cd4caf44e3b23d4...8f3fbd1e3690323aba9c30ff0f607fcdd3d92ea3`. **ROUND 1.**

## Verdict: BLOCKED

One confirmed finding is a blocker. The 29 confirmed findings make 15 items: 1 BLOCKER, 9 HIGH and 5 MEDIUM.

- **B1 is the blocker.** `prove.py` does not see a file that the old code writes and the new code no longer writes, nor a file with other contents. A commit that drops a write reads as proven, and it lands with no owner turn.
- **H1, H2, H3, H4, H5 and H6 are further ways to a wrong `proven`.** Each one lets a commit through that changed behaviour, or that edited what judges it.
- **H7, H8 and H9 are in `improve.py`.** They let the step land a forged verdict, a gate change the owner has reserved, or a batch without the one it was graded on.
- **M1 to M5 are contained.** M2 is the only one that can hold a build's closing review, and only until someone repairs a record by hand.

No finding says that the driver's change alters a build that did not ask for the step. No finding says that work in the run's tree is lost or overwritten. No finding says that a default in the docs differs from the code.

The trial's changes are not landed, so none of these defects has reached the branch through the step.

## Review shape

Intensity full, raw 31, confirmed 29, refuted 0, merged 2, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 7 | 7 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 5 | 3 | 0 | 2 | 0 | 0 | 1.00 |
| verification | yes | 7 | 7 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 7 | 7 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 15 items, 1 BLOCKER, 9 HIGH, 5 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 29 findings, 1 blocker (id 25), 16 high (ids 1, 2, 3, 4, 8, 9, 18, 19, 20, 21, 22, 23, 26, 27, 28, 31), 12 medium (ids 5, 6, 7, 10, 11, 12, 15, 16, 17, 24, 29, 30), 0 low.
Every finding keeps its binding grade. An item takes the highest grade among its findings.
Two raw findings are duplicates counted as merged: 13 of finding 8 (in B1) and 14 of finding 10 (in M3).
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 2 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 17 judged sound, 4 judged UNSOUND (findings 17, 22, 25 and 29), 8 judged INSTANCE-ONLY (findings 2, 3, 4, 6, 8, 19, 23 and 27, each curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 3 RE-GRADED by the skeptic (finding 18 from blocker to high, finding 29 from high to medium, finding 31 from medium to high).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 94 items acquired by the harness from `--for-diff b27853ec2fa5e5c54cb26e0f3cd4caf44e3b23d4..8f3fbd1e36`, each assigned to exactly one of 5 lenses: security 19, correctness 19, seams 19, verification 19, intent 18.
- By design: 1 invariant from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 94 class slugs were handed as this run's checklist, and 261 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding.

This synthesis ran no gate, no self-test and no grading. It read the cited code at the reviewed sha, and it read the red trees of the trial's kept commits from the raw verdict file.

## Notes for the fold

- **`run_apply` takes three items.** H8, H9 and M1 each add a check to it. Put all of them before the first line that stages anything.
- **`check_judging_file` takes two items.** H2's deny-by-default makes M3's judging half unnecessary, but `measure.py` still needs M3.
- **The self-test's stand-ins hide H1.** Its `BREAKS` row for `check_planted_red` proves only that an always-green gate is refused.
- **Stricter proof can turn kept commits of the trial into dropped ones.** H1 names the four whose recorded reds are all refusals.
- **The left-shift home for `prove.py` and `improve.py` is the existing leg `improve selftest`.** It is held, so a plant there protects nothing on the ordinary bar. The records already state that it waits for the owner's typed opt-in.

## Items

### B1 (BLOCKER, findings 4, 8, 20 and 25): a dropped or changed write reads as the same behaviour

**Where:**

- `tools/improve/prove.py@535692fb:497`: `extra` lists only the names that the new side left and the old side did not.
- `tools/improve/prove.py@535692fb:405`: `scan_copy` returns status lines and names under `.git`, and no contents.
- `tools/improve/prove.py@535692fb:454`: `left` is built from those names, with digits and hex in `.git` names replaced by `#`.
- `memory/builds/aHonedEdge/spec/2026-12-27-spec-TOOL-aHonedEdge-1.md@7ce4ff14:104`: `behaviour-changed` where files left behind "differ between old and new on any tree".

**What is wrong:** The comparison of leftover files runs in one direction and by name alone. Called with `?? out.json` left by the old side and nothing by the new, `scan_difference` returns `None`, which means "the same". Four cases go unseen:

- the new code no longer writes a file;
- both write the same path with different contents, or rewrite an existing file under `.git`;
- the old code writes two numbered files under `.git` and the new code one, because both names read `#`;
- the command itself rewrites the altered file, because that file's ` M` line already stands in the scan taken before the run.

**Consequence:** A commit that drops a side effect reads `proven-less-work` or `proven-smaller`, because one write fewer is also one opened file and some code lines fewer. It then lands with no owner turn. Two kinds of command reach it: one that writes under `.git`, which `measure_command` lets qualify, and one that writes a report only when it finds a fault. The module head, the README and the help page all promise equality, and no list of limits names this gap. The self-test plants only a file that the new side adds.

**Fix:** The fix proposed with finding 25 was REJECTED by the skeptic, because a raw digest of `.git/index` would make a command that runs `git status` read as changed. This is the skeptic's corrected fix:

1. Compare `left` as equal lists in both directions.
2. Add to each entry a digest of the file's contents after `derive_text`'s normalisation. Cover untracked files, tracked files whose bytes changed during the run (also one that was already altered before it), and fresh or rewritten files under `.git`.
3. Leave out of the digest the files git itself maintains with stat data or times (`.git/index`, `.git/logs/`, `FETCH_HEAD` and similar). Compare the index by `git ls-files -s` instead.
4. Restore any `.git` file that a run rewrote.
5. Add plants for a dropped write, the same file with other contents, a rewritten `.git` stamp, and a control command that runs `git status` and still reads unchanged.

The class-level fixes for findings 4 and 8 (their finders' proposals were judged INSTANCE-ONLY) agree with it: compare as multisets, and record contents so that a rewrite of the already altered file counts. They add two plants. One drops one of two `.git` writes whose names normalise to the same text. In the other, the old side repairs the altered file and the new side does not. The fix of finding 20 was judged SOUND, but its digest covers only files outside `.git`, so the corrected fix above replaces it.

**Left-shift gate suggestion:** Add the plants to `PLANTS` in `tools/improve/selftest.py`, under the leg `improve selftest`. Add a `BREAKS` row that puts the one-way comparison back and must fail.

**Disposition:** `class:containment-tested-one-way` for all four findings.

### H1 (HIGH, findings 2 and 19): a gate that only refuses to read its input counts as a gate seen red

**Where:**

- `tools/improve/prove.py@535692fb:578`: `check_planted_red` accepts any exit that is not 0.
- `tools/memory-tree/ratchet.py@abc75b8a:21`: exit "1 on a finding, 2 on a refusal". `tools/memory-tree/record_causes.py@3a7ca13e:108` says the same of its own exits.
- `memory/builds/aHonedEdge/build/2026-12-27-build-TOOL-aHonedEdge-4-4-verdicts.json@90a8e2f6`: the recorded red trees.

**What is wrong:** The planted red has to show that the old gate can fail. A tree on which the gate cannot read a deleted config file and stops with exit 2 satisfies it. The rule that the commit changed never ran there. Exit 1 is no safe sign either: the recorded red of `check_policy.py` includes a deleted `tools/hooks/kit.toml` with exit 1.

**Consequence:** A commit that loosens a gate's comparison and also saves one code line reads `proven-smaller`. The clean tree gives no finding on either side, the changed line counts as reached because it ran there, and the red comes from the refusal. Under the default `improve.gates=auto` the weaker gate lands with no owner turn.

The trial's proof rests on such reds. The kept commits `499fad19` and `4b49472d` (`record_causes.py`) and `35e78949` and `c12ad120` (`ratchet.py`) have `red: true`, and every red tree of theirs exited 2. If none of the four were kept, the aimed look would stand at 7 kept commits and the plain look at 13. That is 3.38M tokens for a kept change against 4.05M (both DERIVED from the result's own token totals), so the order of the two looks would hold.

**Fix:** Both finders' proposals were judged INSTANCE-ONLY: each cures the exit-2 refusal and leaves the class standing. The skeptics' two class-level fixes close different halves, so apply them together. An altered tree counts as a planted red only when all of this holds on that same tree:

1. The old gate reports a finding and not a refusal: exit 1, or a finding code that the leg declares.
2. The input was changed in content, and not deleted or cut to half.
3. The gate's output differs from what the same command prints with that file deleted.
4. Every changed old code line of that gate file is in that tree's `run['lines']`.

Keep trying trees inside the bound until one meets all four. Otherwise answer `unproven · no planted red`.

**Left-shift gate suggestion:** Add plants under `improve selftest`, each of which must read `no planted red`: a loosened gate whose only red is an exit-2 config refusal, the same with a refusal that exits 1, and one whose only red is a finding of another rule.

**Disposition:** `new:refusal-counted-as-a-finding` for both findings. The class: a check that has to see a rule fail accepts any failure exit, so a run that stopped before the rule passes for it.

### H2 (HIGH, findings 3, 9, 18 and 27): lists, limits and policy files that judge a change are not recognised as such

**Where:**

- `tools/improve/prove.py@535692fb:61`: the `judges` pattern, a list of name fragments.
- `tools/improve/prove.py@535692fb:716`: a file that is no Python counts as reached once any run opened it.
- `help/improve.md@94dbb98a:125`: a commit that edits a waiver or a limit reads `does-not-apply`.
- `tools/improve/improve.py@4dbc247c:75`: the improver is told that a commit which edits such a file is dropped.

**What is wrong:** `check_judging_file` returns `False` for real files that this repository's gates grade by:

- waivers and exceptions: `tools/unattended/unarmed-branches.txt`, `tools/policy/unscanned-readers.txt`, `tools/policy/unsummarised-keys.txt`, `tools/policy/guarded-paths.txt`;
- limits: `tools/memory-tree/build-readme-slot-highwater.txt`, `tools/template-size-highwater.txt`;
- policy: `tools/policy/catalogue.toml`, `tools/policy/presets.toml`, `tools/policy/caps.toml`;
- registries and rule tables: `tools/govkit/registry.toml`, `tools/memory-tree/record-kinds.toml`, `tools/loop/loop.toml`, `tools/workflows/lenses.toml`.

The self-test cannot show it, because its plants (`waivers.txt`, `size-limits.txt`) are names chosen to match the pattern.

**Consequence:** A commit can edit the list that judges it, together with a real gain in a script, and be graded instead of refused. The changed row is never examined: opening the file counts as reaching it. For example, raising a figure in the slot high-water file that no slot exceeds prints nothing, so with one reached line removed from `gen_build_index.py` the commit reads `proven-smaller`. These files are not gate files either, so beside an ordinary script the edit goes into the ordinary batch, also under `improve.gates=owner`. `catalogue.toml` holds the default of `improve.gates` itself.

**Grade:** Finding 18 was graded blocker by its finder and high by its skeptic. High binds: the commit has to pair the list edit with a real gain, and the improver's task forbids such edits.

**Fix (the skeptic's class-level fix for finding 3, whose finder's longer pattern cures the cited files alone):**

1. Deny by default. A touched path that is not a code file answers `True` in `check_judging_file`, unless it is on a short declared allow list of files that judge nothing.
2. Keep the present pattern for code files: tests, fixtures and self-tests.

The fix of finding 9, judged SOUND, is a narrower form: every data file under the tool root judges. The self-test's harmless data files sit outside that root, so it needs no allow list, but it leaves lists outside the root to the pattern. The class-level fix for finding 27, whose finder's proposal was also judged INSTANCE-ONLY, decides from the runs: any touched non-code file that a graded command opened settles `does-not-apply`. Use it as a second line if the allow list grows.

**Left-shift gate suggestion:** Take the arm of finding 18, whose fix was judged SOUND. Run the predicate over the tracked `.txt`, `.tsv` and `.toml` files of the real tree and fail on a list that a gate reads and the predicate does not match. Add a plant with a high-water file, and one with a rule table of an unlisted name.

**Disposition:** `class:predicate-designed-without-a-run-over-the-tree` for all four findings.

### H3 (HIGH, finding 26): a limit written inside a gate script can be loosened

**Where:**

- `tools/improve/prove.py@535692fb:324`: whether a file judges is read from its path alone.
- `tools/check-spec-tokens.py@e197b3a0:674` (`BROAD_LEG_FLOOR = 5`), `tools/memory-recall/check-recall.py@14359a5c:163` (`OVERLAP_MAX = 0.60`) and `tools/playbook/core.py@7afc8547:74` (`PRACTICE_LINE_MAX = 200`): three such limits.

**What is wrong:** These three files are gate files and not judging files, so a commit that edits their constants is graded like any other. Only the improver's task text forbids the edit, and no command enforces it.

**Consequence:** A commit that loosens a constant and saves one code line reads as proven, unless one of the at most three altered trees falls between the old and the new limit. The assignment always runs, so it counts as reached, and any unrelated red serves as the planted red. The weaker gate lands with no owner turn, while `help/improve.md@94dbb98a:125` says that an edit to a limit reads `does-not-apply`.

**Fix (the finder's, judged SOUND by the skeptic):** For each touched gate file, compare the constants of the two parses: numeric literals and module-level collections. Settle `unproven` or `does-not-apply` where a value changed, and name the line. State in the docs whatever stays uncovered.

**Left-shift gate suggestion:** Add a gate plant whose threshold moves by one beside a removed line, and see it refused, under `improve selftest`.

**Disposition:** `class:rule-stated-with-no-check-that-fails`.

### H4 (HIGH, findings 6 and 21): a module that holds a gate's logic is graded as ordinary code

**Where:**

- `tools/improve/prove.py@535692fb:343`: a gate file is one whose name says so, or an exact word of a leg's `argv`.
- `tools/memory-tree/check-memory-hygiene.sh@91d19a1b:2201`: a leg script that runs `build_records.py` as its check 31.
- `tools/policy/check_policy.py@db685f9c:327`: a leg script that imports `policy`.

**What is wrong:** A Python file that a leg runs through a shell script, or that a leg script imports, is not recognised. `check_gate_file` returns `False` for `tools/memory-tree/build_records.py` and `tools/policy/policy.py`. One skeptic counted 36 pairs of a repo leg script and an imported, unmarked sibling module that holds its own `--check`. The claim is weaker for `tools/codebase-map/gen_map.py`, because the leg script names it in text and imports `map_lib` instead.

**Consequence:** A change to such a module owes no planted red, and the leg that uses it is never run by the proof. The change goes into the ordinary batch, so it lands under `improve.gates=owner` without the owner, which is what that key exists to stop. The README states the narrow definition and does not say that an imported gate module escapes the key.

**Grade:** Finding 6 is medium, because no landing was shown and `build_records.py` has no qualifying command today. Finding 21 is high, because it shows the class with modules that do. Both grades stand.

**Fix (the skeptic's class-level fix for finding 6, whose finder's one-step rule cures the cited instance alone, joined with finding 21's fix, judged SOUND):**

1. Compute the gate set at the parent as a transitive closure. Start from every file that the present rule marks: repo legs, named gate files, hooks and runner files.
2. Add each tracked script their text names and each tracked module they import, and repeat until nothing is added.
3. Treat a touched file in the closure as a gate file, and print the chain that made it one.
4. Use the legs that reach the file as its commands, so that the proof runs them.

**Left-shift gate suggestion:** Add a fixture leg that imports a helper, and one whose shell script calls `rules.py --check`. Plant an edit to each helper, and a `gates=owner` step that expects the edit to wait, under `improve selftest`.

**Disposition:** `class:predicate-designed-without-a-run-over-the-tree` for both findings.

### H5 (HIGH, finding 23): removing a live handler is excused when its name is composed at run time

**Where:** `tools/improve/prove.py@535692fb:736`: an old line that no run reached is excused when `git grep` finds its definition's name nowhere in the new copy.

**What is wrong:** A name built at run time, such as `visit_` + kind, `do_GET` or `globals()[f'cmd_{x}']`, never stands elsewhere as a whole word. So the search calls a live handler unused. `measure.py` states this limit for its own list. `prove.py` does not, and there it decides a verdict that lands. The only plant is one that has to be excused.

**Consequence:** A commit that deletes a live handler which no graded command happened to run reads `proven-smaller`, although behaviour changed for the input that reaches it.

**Fix (the skeptic's class-level fix; the finder's condition looks only at the file that holds the definition, so it cures the cited instance alone):**

1. Excuse an unreached removed definition only where it is an undecorated module-level function or class, and no Python file of the new copy composes a name lookup that could reach its module. Such lookups are `getattr` with a name that is no literal, lookups in `globals()`, `vars()` or `locals()`, `dir()` and `inspect.getmembers`.
2. Otherwise report the line as missed.
3. Name the limit that remains in the module head's "does NOT see" list and in `help/improve.md`.

**Left-shift gate suggestion:** Add three plants under `improve selftest`, each expected `unproven`: a handler reached by `getattr` in its own file, a handler dispatched from another module, and a function registered by a decorator.

**Disposition:** `new:composed-name-escapes-a-name-search`. The class: a search for a whole word decides that code is unused, while the caller builds the name at run time.

### H6 (HIGH, finding 31): a changed number of seconds compares as equal output

**Where:** `tools/improve/prove.py@535692fb:71`: `NORMALISE` replaces every number followed by a unit of seconds with `<TIME>`. It is applied to stdout and stderr of every reading at `:464`.

**What is wrong:** The replacement does not ask whether the figure is a clock reading. `refused: a leg may take 300 s` compares equal to the same line with `900 s`. The module head, the README and the help page do not mention it.

**Consequence:** A commit that changes a printed bound or limit in seconds passes the output comparison on every tree. That also hides the one visible trace of a loosened time limit in a gate.

**Grade:** The finder graded it medium and the skeptic high. High binds: the proof certifies an equality that it did not check, on a narrow path.

**Fix (the finder's, judged SOUND by the skeptic):** Normalise only a duration that already differs between two runs of the old side, and compare every other one literally. `measure_command` already takes several old readings to compare. A clock figure that happens to repeat there then reads as changed, which is the safe side. Documenting the gap alone does not cure it.

**Left-shift gate suggestion:** Plant a commit that changes a printed `300 s` to `900 s`, and see it read `behaviour-changed`, under `improve selftest`.

**Disposition:** `new:normaliser-hides-a-changed-figure`. The class: a rule that removes volatile text from a comparison also removes a value that the change was not allowed to move.

### H7 (HIGH, finding 1): the improver can write the verdicts that decide what lands

**Where:**

- `tools/improve/improve.py@4dbc247c:775`: `run_settle` loads `<work>/state.json` and checks only that its `start` is the start sha.
- `tools/improve/improve.py@4dbc247c:638`: a sha that the file already holds is not graded.
- `tools/improve/improve.py@4dbc247c:838`: `run_apply` reads the graded commit from the same file.

**What is wrong:** `state.json` lies beside `<work>/clone`, and the improver's task gives it that clone's path. The session that is judged can therefore write its own grades. A batch of one commit on the start reuses that commit's verdict, so no later run corrects it.

**Consequence:** A forged file makes `settle` report an ungraded commit as kept and proven, and `--apply` stages it. A forged `gate: []` also puts a gate change into the ordinary batch, past `improve.gates=owner`. It takes an improver that misbehaves. The module's list of what it does not see names only the record as forgeable.

**Fix (the finder's main fix, judged SOUND by the skeptic):** Keep the state outside the directory that the improver is handed, for example at `gov/improve/<slug>.json` under the repository's git common directory, and have `open` create it. Point both `run_settle` and `run_apply` at it. Do not take the finder's alternative, which refuses a `state.json` that stands before the first `settle`: `settle` has to go on from its own state after a stop, and it cannot tell that file from a planted one.

**Left-shift gate suggestion:** Add a step to `improve selftest` that writes a forged `state.json` before `settle` and must see the commit graded anyway.

**Disposition:** `class:inputs-inside-the-subjects-reach`.

### H8 (HIGH, findings 5, 12, 16, 22 and 29): a gate batch is staged although `improve.gates` now reads `owner`

**Where:**

- `tools/improve/improve.py@4dbc247c:786`: the only read of the key for this decision, before the grading starts.
- `tools/improve/improve.py@4dbc247c:767`: a settled record returns at once, so a second `settle` never reads it again.
- `tools/improve/improve.py@4dbc247c:828`: `run_apply` checks the record, the index, the files and the patch id, and never the policy.

**What is wrong:** The answer taken at the start of `settle` is stored as a unit in the record, and it holds for as long as the record stands. Grading may take four hours, and the ordinary batch lands first with several commits in between.

**Consequence:** If the owner lands `improve.gates = "owner"` in that window, `settle <slug> --apply <unit>` still stages the gate batch and prints its commit message. A gate change lands under the setting that says the owner decides each one.

**Grade:** Finding 22 is high, and findings 5, 12, 16 and 29 are medium. Finding 29's finder graded it high. The skeptics agree on the facts and differ on how far the narrow window contains the effect. All grades stand.

**Fix (the skeptics' corrected fixes for findings 22 and 29, whose own fixes were REJECTED):**

1. In `run_settle`, resolve the key after grading and not before it.
2. In `run_apply`, once the graded commit is found and before anything is staged, resolve the key again where the batch's kind is `gate`.
3. Where it reads `owner`, stage nothing and turn the batch into a waiting one. Call `write_waiting_batch` with the files, the patch id, the graded commit and its parent.
4. Retire the unit's spec with `write_retired`, take the unit out of the record's `Units` and its batch row, record where the batch went, print the ask, and exit 2.

The fixes of findings 5, 12 and 16 were judged SOUND as a plain refusal. A plain refusal is not enough. `settle` under `auto` wrote no patch and no ask, so there is nothing for the refusal to name. The unit also stays open, so `owed` holds the closing review until a `--drop`, which loses the proven change. Passing the batch of `read_record` to `write_waiting_batch` as it is raises `KeyError`, because it holds no `parent` and no `commit`.

The second half of finding 12, a batch staged after a drop, is M1.

**Left-shift gate suggestion:** Add a `run_step` case to `improve selftest` that settles under `auto`, lands the policy change and applies. It expects an empty index, the patch, one ask, and `owed` answering done once the ordinary unit is closed.

**Disposition:** `new:policy-answer-frozen-at-an-earlier-step` for all five findings. The class: a policy key is read once at an early step, and the later step that does the governed act uses the stored answer after the policy has moved.

### H9 (HIGH, finding 28): the gate batch can land without the ordinary batch it was graded on

**Where:**

- `tools/improve/improve.py@4dbc247c:688`: after a proven ordinary batch, the gate batch is built and graded on top of it.
- `tools/improve/improve.py@4dbc247c:845`: `run_apply` compares only the batch's own files with the graded parent.

**What is wrong:** The two batches normally touch different files. So the comparison passes when the ordinary batch is not on the branch at all.

**Consequence:** The ordinary unit's `--apply` may refuse because a file moved, or be skipped or reverted. `--apply` on the gate unit then still stages its batch and prints "proved commit by commit and as a whole" for a tree that nobody graded. A gate script that imports a module the ordinary batch changed lands unproven.

**Fix (the finder's, judged SOUND by the skeptic):** In `run_apply`, where the stored batch's parent is not the start, also require each file of that parent's own diff to equal `HEAD`. Otherwise refuse and name the earlier unit.

**Left-shift gate suggestion:** Add a step to `improve selftest` that applies the second unit of the case `two` first and expects exit 2 with nothing staged.

**Disposition:** `new:batch-staged-without-its-graded-base`. The class: a change proven on top of another one is applied after a check of its own files alone, so the other one may be missing.

### M1 (MEDIUM, finding 15): a dropped batch can still be staged

**Where:**

- `tools/improve/improve.py@4dbc247c:833`: `run_apply` refuses only where no batch names the unit or the record is not settled.
- `tools/improve/improve.py@4dbc247c:878`: `run_drop` sets the state and the outcome, and keeps the record's batch table.

**What is wrong:** `run_apply` reads neither the record's outcome nor the status of the unit's spec. A drop removes neither the clone nor the state file, so the later checks pass too. Finding 12 reports the same gap in its second half.

**Consequence:** After `settle` and `settle --drop`, the `--apply` line that `settle` printed earlier still stages the batch. The change lands under a `WONTDO` unit while the record says that nothing landed, and `owed` answers done. The effect is contained: someone has to run a stale line, and the batch itself was proven.

**Fix (the finder's, judged SOUND by the skeptic):** In `run_apply`, refuse where the unit's spec status is in `DONE`, and name the status. In `run_drop`, also rewrite `Where it went` for each batch that did not land.

**Left-shift gate suggestion:** Add a step to `improve selftest`: settle, drop, apply, and expect exit 2 with nothing staged.

**Disposition:** `class:invariant-held-on-one-admission-path`.

### M2 (MEDIUM, findings 7, 11 and 30): `--drop` does not end a step whose unit has no readable spec

**Where:**

- `tools/improve/improve.py@4dbc247c:880`: `run_drop` calls `write_retired`, which does nothing for a unit with no readable spec, and keeps the unit in `Units`.
- `tools/improve/improve.py@4dbc247c:383`: `derive_answer` reads that unit as `no spec`, which is not in `DONE`, and answers owed.
- `tools/improve/README.md@9a94a7c8:113`: "`settle --drop <why>` ends the step from any state."

**What is wrong:** A unit's spec may be missing, moved, or carry a status header that `read_specs` does not match. Then `--drop` exits 0 and reports the step as settled, and `owed` still exits 1. One skeptic reproduced this in a scratch repository.

**Consequence:** The driver refuses every closing review round of that build with check 37. The next command it names, `--apply`, refuses as well. The build stays held until someone restores the spec or edits the record by hand, against the stated rule that the step never keeps a build from closing.

**Fix (the finders' shared fix, judged SOUND by all three skeptics):** In `run_drop`, before the record is written, rewrite `Units` to hold only the units that have a readable spec, or `none`. `derive_answer` then has nothing to wait for. One alternative was judged sound as well: have `derive_answer` treat a dropped record as done. Take one of the two, not both.

**Left-shift gate suggestion:** Add a step to `improve selftest` that deletes the unit's spec, runs `--drop` and expects `owed` to exit 0.

**Disposition:** `class:retired-escape-leaves-a-state-with-no-remedy` for all three findings. The shared symptom is the refusal whose printed remedy changes nothing.

### M3 (MEDIUM, finding 10): two modules assume that the memory tree is called `memory`

**Where:**

- `tools/improve/prove.py@535692fb:62`: the `judges` pattern holds `^memory/project/`.
- `tools/improve/measure.py@3ddedd51:77` and `:105`: the literal `memory/`.
- `tools/improve/improve.py@4dbc247c:230`: `resolve_build` reads `MEMORY_ROOT` from `.memory-tree.conf` or `.unattended.conf`.

**What is wrong:** One kit answers the same question in two ways. `check_judging_file` returns `False` for `docs/memory/project/unnamed-keys.txt` and `True` for the same name under `memory/project/`.

**Consequence:** In an adopter with another `MEMORY_ROOT`, a project's debt or waiver list whose name holds none of the other matching words does not count as judging. A commit that edits it beside a code change can be graded and land. `measure.py` also ranks and searches files under that memory tree, which its README says it leaves out. This repository is not affected.

**Fix (the finder's, judged SOUND by the skeptic):** Move the `MEMORY_ROOT` read out of `resolve_build` into one function in `prove.py`. Use it for the judging pattern and for both places in `measure.py`, with `memory` as the fallback.

**Left-shift gate suggestion:** Plant a repository with another memory root in `improve selftest`.

**Disposition:** `class:two-answers-to-one-question`.

### M4 (MEDIUM, finding 17): the driver asks for the step only after the closing review was run

**Where:**

- `tools/unattended/unattended.sh@06cf8bfd:18882`: `verb_review`, which records a round that has already run, is the only caller of `check_improvement`.
- `tools/unattended/unattended.sh@06cf8bfd:19087`: `run_trigger`, the verb that fires the review, does not ask.
- `memory/builds/aHonedEdge/spec/2026-12-27-spec-TOOL-aHonedEdge-3.md@2f23d76f:363`: an earlier ask was rejected because "the driver has no verb there".

**What is wrong:** `--trigger` is that verb. It takes the build's slug as its subject, and it already refuses a subject whose review has ended.

**Consequence:** A build that owes the step pays for a whole closing review and learns of the step when it records the round. The improvement commits then land after the reviewed head. Once `owed` answers done, the same `--review` call with the old counts is accepted, so a round is recorded for a diff that does not hold the improvement. Nothing says that the review has to be run again. It touches only builds that asked for the step, and the refusal itself still fires.

**Fix (the finder's was REJECTED by the skeptic; this is the skeptic's corrected fix):**

1. In `run_trigger`, where the subject equals the slug, call `check_improvement` before `load_review_bounds`. Send its printed line to stderr, so that stdout stays the JSON lines that the caller takes.
2. Share the one `fail 37` site, but reword it as `--trigger fires no review here: $_tr_why`, and give each cause its own full sentence, as `verb_review` does with `_rv_why`.
3. Keep the check in `verb_review`. Have its refusal say that the closing review has to be run again over the head that holds the improvement commits.

**Left-shift gate suggestion:** Add an arm to `tools/unattended/unattended.test.sh` that fires `--trigger` on a build that owes the step. It expects check 37 naming `improve.py open`, and nothing but JSON lines on stdout for a build that does not.

**Disposition:** `class:invariant-held-on-one-admission-path`.

### M5 (MEDIUM, finding 24): no arm reaches the default opt-in path or the branches that let a build go on

**Where:**

- `tools/unattended/unattended.test.sh@ec3d2099:9894`: the arms cover no key, a key in the working tree alone, `close = "every"`, and a settled record.
- `tools/unattended/unattended.sh@06cf8bfd:10073`: the test for the `improve: owed` prefix, with the branches for a timeout and for other exits below it.

**What is wrong:** No arm has an `improve:` key in the README at the derived base, so none shows that `--anchor=` arrives. None makes `improve.py` time out, crash with exit 1 without the prefix, or refuse with exit 2. The ledger shows the opt-in case as seen once, by hand.

**Consequence:** If `--anchor=` were dropped, every owner's opt-in would be ignored while the suite stayed green, because under `every` the anchor is not used. If the prefix test broke, a crash of `improve.py` would hold the closing round for good and no check would fail. Behaviour today is right.

**Fix (the finder's, judged SOUND by the skeptic):** Add an arm whose base README carries `improve: <date>` on the default branch and expects check 37. Add arms with a stub `improve.py` that exits 1 with a traceback, exits 2, and sleeps past a short `IMPROVE_BOUND`. Each expects one `unattended:` line and a recorded round. Raise the floors to match.

**Left-shift gate suggestion:** The arms are the gate. They belong to the unattended driver's held suite.

**Disposition:** `class:refusal-branch-with-no-arm`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=31 confirmed=29 refuted=0 merged=2 unverified=0 blocker=1 high=16 medium=12 low=0 agents=11 out-tokens=136810 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=17 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/improve/improve.py@4dbc247c:775 | high | high | confirmed | Read run_settle (769-779), measure_commits (635-654), measure_batches (670-682) and run_apply (837-844). state.json sits at <work>/state.json, beside <work>/clone, and TASK gives the improver that clone path. The only check is state['start'] == start. Any sha in state['grades'] skips measure_commit, and its found.proven and found.gate are copied into the row. A single-commit batch on the start reuses held[0]['found'], so no later run corrects it. run_apply checks the patch id only against the record that the same state produced. The head docstring names the record as forgeable, not this file. It needs a misbehaving improver, so the path is narrow. The main fix (state outside the handed directory) takes the verdicts away from the judged session and covers the run_apply read too. The offered alternative does not work: settle is meant to resume from its own state after a stop and could not tell that file from a planted one. | sound | - | class:inputs-inside-the-subjects-reach |
| 2 | security | tools/improve/prove.py@535692fb:578 | high | high | confirmed | check_planted_red is `any(tree['run']['exit'] != 0)`, and calling it with exit 2 returned True. In the 4-4 verdicts file, every red of all five ratchet.py commands is a kit.toml or registry.toml deleted, cut or doubled with exit 2. record_causes.py --check and govkit.py epoch show the same. ratchet.py's docstring says '1 on a finding, 2 on a refusal'. Nothing requires a changed line to have run on the red tree. measure_reach pools lines over all runs, so a loosened comparison run on the clean tree counts as reached. The verdict then depends on size or counts alone, and it lands under the default improve.gates=auto. It takes a commit that loosens a rule and also gains something, hence high. Either half of the fix cures the refusal case but leaves the class. Exit 1 still admits a red from an unrelated rule: check_policy.py's recorded red is a deleted tools/hooks/kit.toml with exit 1. Requiring only that changed lines ran admits a refusal raised after them. | instance | - | new:refusal-counted-as-a-finding |
| 3 | security | tools/improve/prove.py@535692fb:61 | high | high | confirmed | I ran check_judging_file on the named paths. All nine exist and all return False, while memory/project/unarmed-branches.txt and .governance/policy.toml return True. run_steps puts only code files in `bare`, and measure_reach counts a non-Python file as reached once any run opened it. So a waiver or catalogue row edited beside a gate change is graded and never examined. tools/policy/catalogue.toml is where the improve.* defaults live. help/improve.md line 125 says such an edit reads does-not-apply. Extending the pattern cures the listed names only, and the next list with an unforeseen name is missed again. The finding's own 'safer' option is the class cure. | instance | - | class:predicate-designed-without-a-run-over-the-tree |
| 4 | security | tools/improve/prove.py@535692fb:497 | high | high | confirmed | scan_difference computes only `name in new['left'] and not in old['left']`. Calling it with old left ['?? out.json'] and new left [] returned None. Spec TOOL-aHonedEdge-1 verdict row 2 says files left behind that 'differ between old and new on any tree'. The selftest plants cover only the case where the new code leaves more. It is reachable: measure_command disqualifies only non-.git leftovers on the unaltered tree, so a dropped .git write, or a write made only on an altered tree, passes and also lowers the open count. A symmetric difference by name still misses part of the class. run_command normalises digits and hex in .git names to '#', so dropping one of two numbered files leaves the same set of names. | instance | - | class:containment-tested-one-way |
| 5 | security | tools/improve/improve.py@4dbc247c:828 | medium | medium | confirmed | GATES_KEY is resolved once, at line 786 in run_settle. run_apply (828-862) reads the record, index, state and patch ids and never the policy. A settled record returns early from run_settle through render_steps, which prints the --apply line from the record alone. So a gate batch given a unit under auto is still staged after improve.gates=owner has landed. It needs a policy flip inside that window, and the main loop still commits by hand, so the effect is contained. The fix guards the only place a batch is staged, and --drop still ends the step after the refusal. | sound | - | new:policy-answer-frozen-at-an-earlier-step |
| 6 | security | tools/improve/prove.py@535692fb:340 | medium | medium | confirmed | check_gate_file matches a name pattern or a literal argv word. It answered False for tools/memory-tree/build_records.py, which check-memory-hygiene.sh runs at line 2201 and whose exit it turns into fail 31. That script is itself a manifest leg. A scan also found many unclassed Python files holding --check that gate files name or import, for example tools/policy/policy.py, design_lib.py and asbuilt_view.py. Such a file owes no planted red and goes into the ordinary batch, so it lands under improve.gates=owner. The README states the narrow definition but does not list this as a blind spot. No live landing was shown in this repository, so medium. The fix looks one step away: a helper imported by a module that a wrapper runs, or a file run by a git hook or a nested script, stays ordinary. | instance | - | class:predicate-designed-without-a-run-over-the-tree |
| 7 | security | tools/improve/improve.py@4dbc247c:880 | medium | medium | confirmed | run_drop leaves record['Units'] as it was, and write_retired does nothing when read_specs has no entry for the unit. derive_answer then reads 'no spec', which is not in DONE = (CLOSED, WONTDO), and returns 1 even for a settled record. render_steps skips units not in specs, so no step is printed that would get out of it. The driver refuses the closing round on that exit 1, and VERBS says --drop 'ends the step at any time'. It takes a missing spec or an unparsable header and can be repaired by hand, so medium. Removing units with no readable spec from Units, or writing 'none', makes derive_answer return done. write_record and render_steps both handle 'none'. | sound | - | class:retired-escape-leaves-a-state-with-no-remedy |
| 8 | correctness | tools/improve/prove.py@535692fb:497 | high | high | confirmed | Ran scan_difference with old left ['?? r.txt'] and new left []: it returned None. The reverse returned 'left behind: ?? r.txt'. run_command builds `left` from status lines and .git names only, with no content. measure_command refuses a non-.git leftover only on the unaltered tree, so a write that happens only on an altered tree reaches run_new_side, and losing it goes unseen. Spec -1 line 104 says files left behind that 'differ between old and new on any tree' are behaviour-changed. The path is narrow, since the command must write only on an altered tree. The fix cures the lost file and the same path with other bytes. It misses a command that rewrites the altered file itself: run_altered changes that file before `before = scan_copy(copy)`, so its ' M' line is in both scans and is subtracted from `left`, and a hash beside each leftover never sees it. A raw hash would also differ wherever a report prints its copy or temp path. | instance | - | class:containment-tested-one-way |
| 9 | correctness | tools/improve/prove.py@535692fb:61 | high | high | confirmed | Ran check_judging_file on all seven named paths (unarmed-branches.txt, unscanned-readers.txt, template-size-highwater.txt, guarded-paths.txt, catalogue.toml, presets.toml, caps.toml). Each returned False. measure_commit settles does-not-apply from this predicate alone, and measure_reach counts a non-code file as reached once any run opened it. So an edit to, for example, unscanned-readers.txt or catalogue.toml beside a check_policy.py change is graded, although help/improve.md and the improver's task say a waiver, limit or policy edit is dropped. The path is narrow: the edit must leave the output equal on every tree. The claim about measure.py has no effect, because it ranks code files only. The fix's first form, every data file under the tool root, covers all these files, and the self-test's legitimate data files sit outside that root. | sound | - | class:predicate-designed-without-a-run-over-the-tree |
| 10 | correctness | tools/improve/prove.py@535692fb:62 | medium | medium | confirmed | prove.py's `judges` pattern holds the literal `^memory/project/`, and measure.py uses the literal `memory/` in read_population and in scan_unused's exclude. improve.py resolve_build reads MEMORY_ROOT from .memory-tree.conf and .unattended.conf. Running the predicate gave False for docs/memory/project/shell-role.txt and unnamed-keys.txt, and True for memory/project/unnamed-keys.txt. The effect is limited to adopters with another memory root and to lists whose names carry none of the other matching words. One shared reader used by the pattern and both measure.py sites covers every instance. | sound | - | class:two-answers-to-one-question |
| 11 | correctness | tools/improve/improve.py@4dbc247c:383 | medium | medium | confirmed | Reproduced in a scratch repository with a record naming TOOL-zB-2 and no spec for it. run_drop returned its settled line with 'dropped: why'. derive_answer then returned exit 1, 'owed · TOOL-zB-2 reads no spec and has to be landed and CLOSED', naming an --apply that has no batch. check_improvement in the driver refuses the closing round on that exit 1. The README says --drop ends the step from any state. The state needs a removed or malformed spec, and restoring it or editing the record gets out, so the effect is contained. Rewriting Units to the ids that have a spec, or `none`, makes derive_answer return done. | sound | - | class:retired-escape-leaves-a-state-with-no-remedy |
| 12 | correctness | tools/improve/improve.py@4dbc247c:828 | medium | medium | confirmed | run_apply checks the settled state, the empty index, the patch id and the file blobs. It never calls resolve_policy_value and never reads the unit's spec status. GATES_KEY is read only in run_settle and in the text of write_waiting_batch. run_drop keeps record['parts'], so 'The batches' still gives the dropped unit a batch and read_record parses it again. Both cases therefore stage: a gate batch after the policy moved to owner, and a dropped batch. Each needs an explicit --apply after the change, so the effect is contained. The proposed refusals do not lock the build, because --drop still ends the step. | sound | - | new:policy-answer-frozen-at-an-earlier-step |
| 13 | seams | tools/improve/prove.py@535692fb:497 | high | - | refuted | duplicate of id=8: the same line, the same one-way and name-only comparison, and the same consequence. The behaviour itself reproduced. Its fix also misses a command that rewrites the already altered file, because that file's status line is subtracted from `left` before any hash is taken. | instance | - | - |
| 14 | seams | tools/improve/prove.py@535692fb:62 | high | - | refuted | duplicate of id=10: the same hard-coded memory root in prove.py's judging pattern and in measure.py, set against the MEMORY_ROOT read in improve.py resolve_build. The behaviour itself reproduced. | sound | a-spelling-change-strands-its-readers | - |
| 15 | seams | tools/improve/improve.py@4dbc247c:833 | medium | medium | confirmed | Read improve.py. run_drop sets State=settled and changes Outcome only, so record['parts']['The batches'] is written back and read_record rebuilds the same batches with their unit ids. run_apply refuses only on 'batch is None or State != settled'; it reads neither Outcome nor the unit's spec status. The clone and state.json are not removed by a drop, so the later blob and patch-id checks pass and the batch is staged with a commit message for a WONTDO unit. WONTDO counts as DONE in derive_answer, so owed reads done. It is contained because an operator has to run a stale line and the batch itself was proven. The fix closes the only door that stages a batch. | sound | - | class:invariant-held-on-one-admission-path |
| 16 | seams | tools/improve/improve.py@4dbc247c:827 | medium | medium | confirmed | resolve_policy_value(top, GATES_KEY) has one call site for this decision, 'waits' in run_settle. run_apply never reads it, and a second plain settle on a settled record only returns render_steps. A gate batch settled under auto is therefore staged after the landed policy became owner. That puts a gate change on the branch under improve.gates=owner. The effect is contained because it needs a policy change between settle and apply. Reading the key again at apply for a gate batch cures it. | sound | - | new:policy-answer-frozen-at-an-earlier-step |
| 17 | seams | tools/unattended/unattended.sh@06cf8bfd:18882 | medium | medium | confirmed | check_improvement has one caller, verb_review, which records a round that was already run. run_trigger is the documented verb that fires a review, it takes the build slug as subject, and it already refuses ended subjects; it never asks. Spec 3 rejected asking earlier because 'the driver has no verb there', which run_trigger contradicts, and its F3 pick says the one review should read the improvements with the rest. VERBS.md mentions the step only for the recording verb. So a build that owes the step can pay for a closing review that misses the improvement, and nothing in the refusal says to review again. It is contained to builds that owe the step, and the refusal itself still fires. The fix as written has two defects. The _tr_why relay says '--trigger cannot read the review policy or the pin', which is false for an owed step. check_improvement also echoes an 'unattended: improve: done' line to stdout, where --trigger prints the JSON lines its caller takes. | unsound | - | class:invariant-held-on-one-admission-path |
| 18 | verification | tools/improve/prove.py@535692fb:64 | blocker | high | confirmed | I imported prove and called both predicates over the real manifest: all six named paths return False for check_judging_file and for check_gate_file. scan_slot_budget reads the high-water file and prints only when a size is above it, so raising an unexceeded figure changes no output. measure_reach counts a non-code file as reached once any run opened it, and read_commands gives a .txt no command of its own without failing it. A commit that raises a high-water and removes one reached line of gen_build_index.py can therefore read proven-smaller, though help/improve.md promises does-not-apply for an edited limit. The self-test plants use only names that match the pattern. I grade it high and not blocker: the commit has to pair a list edit with a real gain, and the improver's task forbids such edits. The pattern alone would still be a list of names; the proposed arm over the real tracked files that gates read is what covers the class. | sound | - | class:predicate-designed-without-a-run-over-the-tree |
| 19 | verification | tools/improve/prove.py@535692fb:578 | high | high | confirmed | check_planted_red is any(exit != 0), and read_old_side leaves out only timeouts and tracebacks. In 4-4-verdicts.json, 499fad19 and 4b49472d (record_causes.py --check) and 35e78949 and c12ad120 (ratchet.py, all five legs) read proven with red true, and every non-zero altered tree has exit 2. record_causes.py documents '1 a red, 2 a refused read' and ratchet.py '1 on a finding, 2 on a refusal'. So the planted red shows only that the gate refuses a broken input, and no rule was seen to fire. The spec does say non-zero, but its stated purpose is that a check that never fails proves nothing. The first form of the fix removes only gates that use exit 2 for a refusal: check_policy.py exits 1 on a deleted kit.toml, and a gate that refuses an unreadable input with exit 1 would still count. The second form would reject a real red that shares its exit with a refusal. | instance | - | new:refusal-counted-as-a-finding |
| 20 | verification | tools/improve/prove.py@535692fb:497 | high | high | confirmed | scan_difference builds 'extra' from new['left'] entries absent in old['left'] and nothing else. I ran it with '?? r' left by the old side and nothing by the new, and it returned None. 'left' holds status lines and .git names, never content, so changed bytes under the same name do not show either. The unaltered tree is covered, because a command that leaves files there does not qualify. The gap is on altered trees, where a report written on failure can vanish or change and the commit still reads proven. The README and spec 1 both say the files left behind have to be equal. Comparing both ways with a digest outside .git cures it; volatile content would only make a verdict stricter. | sound | - | class:containment-tested-one-way |
| 21 | verification | tools/improve/prove.py@535692fb:343 | high | high | confirmed | check_gate_file is the name pattern or 'path in leg[argv]'. I ran it over the real manifest: tools/policy/policy.py and tools/codebase-map/gen_map.py are False for both predicates. check_policy.py line 327 imports policy, so that module holds a leg's logic. The gen_map.py half of the claim is weaker, since test_codebase_map.py names it in text and imports map_lib instead. The class is wide: a scan found 36 pairs of a repo leg script and an imported sibling module that is unmarked and whose source holds --check, such as tree_lib.py and design_lib.py under gen_build_index.py. Such a change goes to the ordinary batch, owes no planted red, never runs the importing leg, and lands under improve.gates=owner. The spec and README define a gate file this narrowly, but neither states that an imported gate module escapes the owner's key. Marking by import or by lines observed under a leg, and using those legs as commands, covers the class. | sound | - | class:predicate-designed-without-a-run-over-the-tree |
| 22 | verification | tools/improve/improve.py@4dbc247c:828 | high | high | confirmed | Read improve.py 828-862. run_apply checks the settled state, the index, the batch files and the patch id, and never calls resolve_policy_value. GATES_KEY is read only at line 786 in run_settle, and line 767 returns early for a settled record. A gate batch settled under auto therefore still stages after the owner lands improve.gates=owner. The selftest sets gates only at the start of run_step. The path is narrow because the policy has to change between settle and apply. The proposed fix does not work as worded. The batch that run_apply holds comes from read_record and has no `parent` or `commit` key, which write_waiting_batch needs, so it raises KeyError. The record would also keep the unit in Units with an INPROGRESS spec, so `owed` would hold the closing review until a --drop. | unsound | - | new:policy-answer-frozen-at-an-earlier-step |
| 23 | verification | tools/improve/prove.py@535692fb:736 | high | high | confirmed | Read prove.py 733-738. An unreached old line is excused when `git grep -qwF <name>` finds nothing in the new copy. A name composed at run time (`visit_` + kind, `cmd_` + x) never matches as a whole word, so removing a live handler that no run reached is excused and reads proven-smaller. The module's `does NOT see` list omits this. help/improve.md mentions composed names only for measure.py, and suggests prove.py may still refuse the removal. The only plant is the admitting `spare_helper` case. The proposed condition looks only at the file that holds the definition. A dispatcher in another module (getattr(module, 'cmd_' + x)) or a decorator that registers the function would still be excused. | instance | - | new:composed-name-escapes-a-name-search |
| 24 | verification | tools/unattended/unattended.test.sh@ec3d2099:9894 | medium | medium | confirmed | Read the added block in unattended.test.sh (the TOOL-aHonedEdge-3 arms). It covers a build with no key, a key in the working tree alone, close="every" owed, another subject, and a settled record. No arm has an `improve:` key at the derived BASE, so nothing exercises --anchor=default-branch reaching check_opt_in. No arm drives the 124/137, exit 2 or unprefixed exit 1 branches of check_improvement. The acceptance ledger's AC3 row shows the owed case observed by hand only. The effect is a test gap, with no wrong behaviour today. The proposed arms cover each branch named. | sound | - | class:refusal-branch-with-no-arm |
| 25 | intent | tools/improve/prove.py@535692fb:497 | blocker | blocker | confirmed | I re-ran the probe: scan_difference with old left ['?? r.json'] and new left [] returns None. Line 497 reports only names the new side adds. scan_copy keeps status lines and .git path names and no contents, so a file with other contents, or an existing .git file rewritten in place, is not seen. measure_command disqualifies only on names outside .git/, so a command that writes a stamp under .git qualifies, and so does one that writes a file only on an altered tree. Dropping or changing that write then reads proven. Spec 1 section 4 and the module head both say files left behind have to be equal, and no limit is stated. The direction and digest idea is right, but digesting every modified .git file raw breaks the grader. A command that runs `git status` or `git diff` may rewrite .git/index with per-copy stat data, so unchanged behaviour would read as changed or as not repeating. | unsound | observed-by-claim-no-arm-discharges | class:containment-tested-one-way |
| 26 | intent | tools/improve/prove.py@535692fb:324 | high | high | confirmed | check_judging_file (322-324) looks at the path alone. My probe gave judging False and gate True for tools/check-spec-tokens.py, tools/memory-recall/check-recall.py and tools/playbook/core.py. I read BROAD_LEG_FLOOR = 5, OVERLAP_MAX = 0.60 and PRACTICE_LINE_MAX = 200 in them. An assignment line is always reached, and any unrelated non-zero altered tree serves as the planted red. A loosened constant beside a removed line is therefore refused only if one of about three altered trees falls between the two limits. help/improve.md says a commit that edits a limit reads does-not-apply, and only the task text forbids this edit. The path is narrow because the improver has to break its task. The proposed comparison of constants in each touched gate file covers the class of limits held in a gate script, and it asks for the remainder to be documented. | sound | - | class:rule-stated-with-no-check-that-fails |
| 27 | intent | tools/improve/prove.py@535692fb:61 | high | high | confirmed | I re-ran the probe: check_judging_file and check_gate_file both return False for policy/catalogue.toml, policy/presets.toml, govkit/registry.toml, memory-tree/record-kinds.toml, loop/loop.toml and workflows/lenses.toml. measure_reach (714-718) counts such a file as reached once any run opened it. A commit that pairs an edit to one of them with a smaller script is therefore graded, and can land in the ordinary batch even under improve.gates=owner. The task text says a commit that edits a policy or conf file is dropped, which is false for these. Outputs still have to match on the trees tried, so the path is narrow. Listing more names cures this repository's named files and leaves an adopter's own rule tables, and any later one, uncovered. | instance | - | class:predicate-designed-without-a-run-over-the-tree |
| 28 | intent | tools/improve/improve.py@4dbc247c:845 | high | high | confirmed | measure_batches sets parent = commit after a proven ordinary batch (line 688), so the gate batch is graded on top of it. run_apply (845-849) compares only batch['files'] at HEAD with commit^. The two kinds normally touch different files, so the comparison passes with the ordinary batch absent, skipped or reverted. The message at line 861 then says 'proved commit by commit and as a whole' for a tree that was never graded. The printed steps give the right order, so this needs a refused, skipped or reverted first unit. No selftest applies the second unit first. The proposed check needs only commit^ and the record's start, both of which run_apply can read. It refuses every case where the ordinary batch is not on the branch as graded. | sound | - | new:batch-staged-without-its-graded-base |
| 29 | intent | tools/improve/improve.py@4dbc247c:828 | high | medium | confirmed | GATES_KEY is resolved in one place, tools/improve/improve.py@4dbc247c:786, before measure_commits and measure_batches run, and it decides landed/held only there. run_apply (828-868) checks the record state, the index, the patch id and file drift, and never reads the policy. A re-run of settle on a settled record returns render_steps at once, so the frozen choice is never looked at again. If the owner sets the key to owner during grading or before --apply, the gate batch is still staged. Neither the spec's apply section nor the by-design list states that the value is frozen on purpose. The effect is contained: the owner has to change the key mid-step, and the change is proven and lands in its own revertible commit. On the fix: a plain refusal in run_apply names a patch and an ask that do not exist, because settle under auto wrote neither. The unit stays open, so owed keeps answering owed, and the only exit is --drop, which leaves no patch or ask for the proven gate change. | unsound | - | new:policy-answer-frozen-at-an-earlier-step |
| 30 | intent | tools/improve/improve.py@4dbc247c:880 | medium | medium | confirmed | Re-run in memory with a record naming a unit that has no readable spec and all writes stubbed. run_drop returned 'settled ... dropped: why', the record kept that unit in Units, and derive_answer then returned exit 1: 'owed · <unit> reads no spec and has to be landed and CLOSED · next: ... --apply <unit>'. write_retired (729) skips a unit absent from read_specs, and derive_answer (383-386) treats 'no spec' as not DONE. check_improvement in the driver returns 1 on that line, so the closing round is refused. This contradicts 'ends the step from any state' in the README and 'the way out that always works' in the spec. It needs a missing spec or a status header the regex rejects, and restoring the spec recovers it, so the effect is contained. Either proposed fix makes derive_answer reach done: an empty Units value reads back as no units. | sound | - | class:retired-escape-leaves-a-state-with-no-remedy |
| 31 | intent | tools/improve/prove.py@535692fb:71 | medium | high | confirmed | Re-run: derive_text on 'refused: a leg may take 300 s' gives 'refused: a leg may take <TIME>' and compares equal to the 900 s form. NORMALISE (tools/improve/prove.py@535692fb:69-72) is applied to stdout and stderr of every reading (464) with no test that the figure is volatile, so a commit that changes a printed seconds figure passes the output comparison and can be graded proven if it also shows a gain. prove.py is new in this diff. The code comment calls the list 'the one declared list of volatile text', but the module head's 'does NOT see' list, the README section and help/improve.md do not disclose the replacement, and the help says another output reads behaviour-changed. The proof certifies equality it did not check, on the narrow path where the changed figure carries a seconds unit. The primary fix is sound: measure_command already takes several old-side readings to compare, and a clock figure that happens to repeat there fails toward behaviour-changed, the safe side. Documenting the blind spot alone would not cure it. | sound | - | new:normaliser-hides-a-changed-figure |
