**Serves:** diff-review TOOL-aStraightErrand-1 TOOL-aStraightErrand-8
**Caused-by:** TOOL-aStraightErrand-1

# Closing diff review, round 2: aStraightErrand, the fold of round 1

Tier-2 · 2026-12-26 · on `branch/exciting-shtern-a1edfc` · 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). `TOOL-aStraightErrand-8` binds the kept state of `tools/roles/close_pass.py` to one repository, build and unit. A fix pass of `TOOL-aStraightErrand-1` repairs items M1 to M10, L1 and L2 of round 1 and item G1 of its brief, the codebase map rendered before the commit. The program is a builder agent's last act: it stages named files, writes records, runs two checks and commits through the hooks. It ships to adopters on Windows and Linux. Each line ref in the items is `<path>@<blob sha8>:<line>`, the blob being the file's at the reviewed sha `6260e9dc`.

**Reviewed range:** `62acdee9b018c0d42505bef3c6bed9f939568f27...6260e9dc9a49559ec8bc9b29afdad482f95acbbe`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

Nothing blocks, and no finding is graded high.
All seven items are MEDIUM.
Three are behaviour defects of `close_pass.py` (M1 to M3), each on a narrow path.
Four are missing or weak checks over behaviour that is right today (M4 to M7).
M2 was traced in the code and not reproduced by a run.

## Review shape

Intensity **full** · raw **8** · confirmed **7** · refuted **0** · merged **1** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 1 | 0 | 1 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

The merged finding is id 2, a duplicate of id 1. The appendix shows its row with the verdict `refuted` because its skeptic folded it there. The claim itself is true.

Adjudicated, by item: **0 BLOCKER · 0 HIGH · 7 MEDIUM · 0 LOW** (7 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 0 HIGH · 7 MEDIUM · 0 LOW** (7 findings).

Every finding keeps its binding grade.
No refuted finding and no same-address pair was shown, so no twin flag is raised.

## Run integrity

- Lenses **5/5** returned, **0 DIED**. Skeptic batches **4/4** returned, **0 DIED**.
- **0** contradictory verdicts demoted to unverified, **0** orphaned duplicate refutations demoted to unverified, **1** duplicate refutation counted as a merged confirmation, **0** spurious verdicts discarded, **0** duplicates.
- Fixes on confirmed findings: **6** judged sound, **1** judged UNSOUND, **0** judged INSTANCE-ONLY, **0** none proposed, **0** NOT JUDGED.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **0** RE-GRADED by the skeptic.
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents supplied as `specs`.
- Checklist: 64 items, acquired by the harness from `--for-diff 62acdee9b018c0d42505bef3c6bed9f939568f27..6260e9dc9a49559ec8bc9b29afdad482f95acbbe`, each assigned to exactly one of 5 lenses: security 13, correctness 13, seams 13, verification 13, intent 12.
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed refuse. 64 class slugs handed, and 260 leg names read from `tools/gate-legs.json`.

## Items

### M1 — MEDIUM — the map step rewrites the map's README and leaves it out of the commit (id 1)

**Where:** `tools/roles/close_pass.py@f5527025:420`, the step at lines 404 to 420.

**What is wrong:** Before the commit the program runs `gen_map.py --write`, then records and stages only `<MAP_ROOT>/generated`.
That command also rewrites `<MAP_ROOT>/README.md`, unless the README was authored by hand.
The commit hook's own render, `write_commit_render` in `.githooks/pre-commit`, stages everything it moved under `memory/`, so the two renders of one map disagree on what they stage.

**Consequence:** When the README's render has moved, the commit holds a stale map README, the tree keeps a modified tracked file, and the answer is `committed <sha>` with no note.
It is reached when a unit changes the `_README` template, the kit's prefix or `.codebase-map.conf`, or on the first pass after an adopter upgrades the map kit.
`gen_map.py --check` then reports the README STALE at that commit.
The commit-time leg cannot see it, because its tests read only `generated/`.

**Grade:** medium, the binding grade.

**Fix (the finder's was REJECTED; this is the skeptic's corrected fix):** After a successful render, stage `<MAP_ROOT>/README.md` with `<MAP_ROOT>/generated` whenever the renderer wrote it, and record both paths in `records["staged"]`.
The renderer prints `wrote <path>` for each file it writes, and `README.md is authored — not rendered` for a hand-authored README, which must stay unstaged.
Do not decide by whether the README's bytes changed in this run. After a refused commit the rerun unstages the README and finds it already rendered on disk, so it would see no change and commit without it.

**Left-shift gate:** Three cases in `check_close_kits_arm` (`roles render selftest`). First, change the `_README` template and assert that the commit holds the README and the tree is clean. Second, the same with a first run whose commit the hook refuses, followed by a rerun. Third, an authored README with an uncommitted edit is not staged. **Disposition:** `new:derived-file-written-but-not-staged`.

### M2 — MEDIUM — after a mixed reset the same line commits a grown shell file without its row or widen record (id 8)

**Where:** `tools/roles/close_pass.py@f5527025:436`, with the take-back loop at lines 334 to 340 and the tolerated refusal at line 349.

**What is wrong:** Round 1's M5 fix makes the same line start anew once HEAD no longer holds the kept commit.
Line 436 has already cleared `records["widened"]` by then, so the new run does not know which rows it raised.
The raised row still stands in the work tree, so `ratchet.py widen` answers `at or below its row's`, which the program tolerates.
Nothing then stages the ledger row or the widen record.

**Consequence:** A pass that lists a grown `.sh` commits, someone runs `git reset HEAD~1`, and the same line is run again.
The answer is `committed <sha>`, but the shell file is at HEAD without its row and record, and both are left uncommitted in the tree.
No fault or note says so, and the role text tells the builder to look no further.
The effect is contained: it needs a manual mixed reset, and the row and record are still on disk.
The arm's only reset case uses `--soft` and lists no shell file, so it cannot see this.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Do not clear `widened` on success: use `records.update(deviations=[], staged=[])` at line 436.
The loop at lines 334 to 340 already drops an entry whose record HEAD holds. Otherwise it restores the row, removes the record and widens anew.

**Left-shift gate:** A case in `check_close_kits_arm` (`roles render selftest`): commit a grown shell file, run `git reset -q HEAD~1`, run the same line again, and assert that the new commit holds the raised row and one widen record. See it red with `widened=[]` put back. **Disposition:** `new:rerun-state-cleared-on-success`.

### M3 — MEDIUM — the map step has its own default for MAP_ROOT, and it differs from the map kit's (id 3)

**Where:** `tools/roles/close_pass.py@f5527025:406`.

**What is wrong:** When `.codebase-map.conf` names no `MAP_ROOT`, the program falls back to `<MEMORY_ROOT>/map`.
The renderer it runs falls back to the literal `memory/map`, and so do the map kit's `kit.toml` and its adopter script.
The two differ wherever `MEMORY_ROOT` is not `memory`.

**Consequence:** An adopter with `MEMORY_ROOT=docs/memory` and no `MAP_ROOT` line has its map at `memory/map`.
The program looks under `docs/memory/map`, prints the false note `no codebase map is installed here, so none was rendered`, and skips the render.
The commit then meets the stale-map refusal that item G1 was meant to remove, or carries a stale map where no hook grades it.
The path is narrow, because the shipped example conf sets `MAP_ROOT`.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Use the map kit's own default, `"memory/map"`, in place of `memory_root + "/map"`. This is the only `MAP_ROOT` fallback in `tools/roles`.

**Left-shift gate:** A fixture case in arm 31 (`roles render selftest`) with a `MEMORY_ROOT` other than `memory` and a `.codebase-map.conf` that has no `MAP_ROOT` line, asserting that `symbols.json` is in the commit. See it red first. **Disposition:** `class:two-readers-of-one-config-one-re-derived`.

### M4 — MEDIUM — no check covers the repository root or the build in the key that repaired round 1's blocker (id 5)

**Where:** `tools/roles/render_agents.py@c90492e9:2242`. The key is `owner`, at `tools/roles/close_pass.py@f5527025:472`.

**What is wrong:** Spec 8 S1 says a call whose root, build or unit differs starts from an empty state.
Every call in arm 31 passes the same build, and every call on one state file runs in the same fixture root. Only the unit changes.
Deleting `root` and `build` from `owner` therefore leaves every case green.
Spec 8's AC1 names only the build and the unit in its red condition, so the records do not show that the root is untested.

**Consequence:** The shipped key is right today, and two of its three parts can be lost unseen.
If `root` were lost, one pass file path used from two worktrees could replay the other tree's `committed <sha>` wherever that commit is an ancestor of HEAD.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Add two cases to arm 31 on the shared pass file path.
In the first, a faulted run leaves an uncommitted deviation record and the next call uses a second build slug.
In the second, the next call runs in a second fixture root, such as a `git worktree add` of the first.
Each must start from an empty state, leave the first run's record on disk and print no kept answer.

The skeptic adds a caution on what turns red. A printed fault is never replayed, and `check_state_record` already protects another build's record. So the build case shows its red as a stray `note:` line. The root case shows it as a kept `committed` answer, after a committed run with an unchanged pass file.

**Left-shift gate:** Those two cases, in `roles render selftest`, each seen red with its key removed from `owner`. **Disposition:** `class:filter-term-no-fixture-reaches`.

### M5 — MEDIUM — the map step is tested only where it succeeds (id 7)

**Where:** `tools/roles/close_pass.py@f5527025:418`, and the fault branch at lines 415 and 416.

**What is wrong:** One case in the kits arm reaches the renderer, and it commits at once.
No case covers a render that exits non-zero, or a commit refused after a render.
The second is the only reason `records["staged"].append(made)` exists.
Deleting that append, or the fault branch, leaves both arms green.

**Consequence:** Suppose a hook refuses after the render, and the corrected pass file lists only memory files.
The rerun does not render again, so the append is the only thing that unstages the generated map.
Without it the pass would commit a map naming a function the commit does not contain, which is round 1's M4 on a new path.
Without the fault branch the pass would commit a stale map, or the builder would get only a late hook refusal.
The shipped code is right today.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Add two cases to `check_close_kits_arm`.

1. Stage a new function under a refusing pre-commit hook. Then remove the hook, rewrite the pass file to list only a memory file, and assert that the commit holds nothing under `memory/map/generated`. See it red with the append cut.
2. Break `map_extractors.py` so the render exits non-zero. Assert exit 1 with a fault starting `gen_map.py --write exited`, and HEAD unmoved. See it red with the `if rc` branch cut.

**Left-shift gate:** Those two cases, in `roles render selftest`. **Disposition:** `class:refusal-branch-with-no-arm`.

### M6 — MEDIUM — the edited-state case tests only half of the path guard (id 6)

**Where:** `tools/roles/render_agents.py@c90492e9:2271`. The guard is `check_state_record`, with its folder comparison at `tools/roles/close_pass.py@f5527025:200`.

**What is wrong:** Both paths the case plants sit in the right folder and carry another unit's id, so the file-name pattern alone rejects them.
Removing the folder comparison keeps the case green.
No case plants a stray `widened` entry either, though the same guard filters those at lines 507 to 510.

**Evidence:** A skeptic ran the predicate beside a copy without the folder comparison. Both planted paths return False in each. A path in another folder, and one with `..` in it, each carrying the call's own unit, return False with the comparison and True without it.

**Consequence:** The folder comparison is what stops the program from writing or unlinking a path outside the build's `build/` folder when the state file names one.
A later edit can drop it with the self-test green.
The shipped predicate is correct. The builder's probe of `..` paths was run once and is not repeatable.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** In the same case, add to the edited state a ledger path in another folder and a deviation path with `..` in it, both named with the call's own unit, plus one `widened` entry.
Assert that each file is byte-identical and has its own `note:` line.
The state holds one ledger value, so the new ledger path replaces the current one or needs a second edited run. The existing deviation path still covers the unit half.

**Left-shift gate:** The widened case, in `roles render selftest`. See it red with the folder comparison cut, then with `widened` left out of `strays`. **Disposition:** `class:filter-term-no-fixture-reaches`.

### M7 — MEDIUM — the check on the hook's wording is satisfied by a comment (id 4)

**Where:** `tools/roles/render_agents.py@c90492e9:2363`.

**What is wrong:** Arm 31 checks that gov's pre-commit hook still prints the literals `derive_refusal` reads, by looking for each one anywhere in the hook file.
`REFUSED` also stands in a comment, at `.githooks/pre-commit@6ef9b8ef:23`.
Rewording the real list head at line 574 therefore leaves the check green.

**Evidence:** The finder and the skeptic each replaced `pre-commit: REFUSED —` with `pre-commit: rejected —` in the hook's text and evaluated the arm's expression. Nothing was reported missing.

**Consequence:** The check was added for round 1's M7 to catch exactly this rewording.
With the head reworded, `derive_refusal` finds no list and cuts after the last `pre-commit: ` line, so the builder's answer loses the underlying fault lines.
It takes a later hook edit to matter.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Look for each literal only in the hook's printing code: drop lines whose stripped text starts with `#`, and require `HOOK_PREFIX + LIST_HEAD` as one string, `pre-commit: REFUSED`.

**Left-shift gate:** The corrected check, in `roles render selftest`. See it red with line 574 of the hook reworded and line 23 left as it is. **Disposition:** `class:a-grep-for-a-word-is-a-presence-probe`.

## Fold order

M1, M3 and M5 all touch the map step at lines 404 to 420, so fold them together.
The refusing hook of M1's second case also serves M5's first case.
M2, M4, M6 and M7 are independent of these and of each other.

review-shape kind=diff-review round=2 intensity=full at=synth raw=8 confirmed=7 refuted=0 merged=1 unverified=0 blocker=0 high=0 medium=7 low=0 agents=10 out-tokens=78050 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=3 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/roles/close_pass.py@f5527025:420 | medium | medium | confirmed | Read at 6260e9dc. close_pass.py runs `gen_map.py --write`, then records and stages only `<MAP_ROOT>/generated`. gen_map.py `_artifacts()` includes `<MAP_ROOT>/README.md`, and `main` rewrites it under `--write` whenever the held bytes are today's render or a past committed render of `_README`. So a changed template, kit prefix or MAP_DIFF_CMD, or a kit upgrade, moves a tracked file that is neither staged nor named. Nothing downstream catches it: `test_generated_artifacts_are_fresh` and `derive_unstaged_artifacts` in test_codebase_map.py read only `generated/`, so the hook passes and the answer is `committed <sha>`. `gen_map.py --check` compares the README and is stale at that commit. The hook's `write_commit_render` stages everything moved under memory/, so the two render paths differ. The base file has no map step, so this diff introduced it. Brief G1 names only the generated folder, but neither it nor the docstring states the README as an accepted omission. The effect is contained: one stale doc and a dirty tree. The fix is unsound because it stages the README only where its bytes changed during this render. After a refused commit, the rerun resets every recorded path not in `files`, which unstages the README but leaves the fresh bytes on disk. The next render then sees equal bytes before and after, does not stage it, and commits without it. A rerun after a refusal is this command's ordinary path. | unsound | - | new:derived-file-written-but-not-staged |
| 2 | seams | tools/roles/close_pass.py@f5527025:420 | medium | - | refuted | duplicate of id=1: same line, same cause (the README that `gen_map.py --write` rewrites is not staged by tools/roles/close_pass.py@f5527025:420) and same consequence. The claim itself holds on the code. Its fix has the same flaw: it stages the README only where bytes differ before and after the render, so a rerun after a refused commit, which first unstages the README and finds it already rendered on disk, commits without it. | unsound | - | - |
| 3 | seams | tools/roles/close_pass.py@f5527025:406 | medium | medium | confirmed | At 6260e9dc9a, tools/roles/close_pass.py@f5527025:406 falls back to `memory_root + "/map"` when the conf has no MAP_ROOT, because read_conf_key returns None for an absent key. The renderer it then runs uses map_lib.load_conf, which starts from {"MAP_ROOT": "memory/map"}. tools/codebase-map/kit.toml@b139f8ae:57 declares the same literal default, and adopt-codebase-map.sh uses ${MAP_ROOT:-memory/map}. So a conf without MAP_ROOT is a supported install, and with MEMORY_ROOT other than `memory` the two paths differ. Line 409 then finds no `generated` folder, adds the false note `no codebase map is installed here`, and skips the render. The base revision has no MAP_ROOT line in close_pass.py, so this diff introduced it. The path is narrow because the shipped example conf sets MAP_ROOT, and the effect is a skipped render or a refused commit. The fix uses the kit's own default. This is the only MAP_ROOT fallback in tools/roles, so no other instance is left. | sound | - | class:two-readers-of-one-config-one-re-derived |
| 4 | verification | tools/roles/render_agents.py@c90492e9:2363 | medium | medium | confirmed | The arm at tools/roles/render_agents.py@c90492e9:2363 tests each literal with `w not in text` over the whole hook file. I grepped the hook at 6260e9dc9a: `REFUSED` appears at line 23, a comment, and at line 574, the real list head. I replaced `pre-commit: REFUSED —` with `pre-commit: rejected —` and evaluated the arm's expression: the text changed and `missed` was []. derive_refusal finds its list only through LIST_HEAD, so a reworded head would send it to the no-list branch, which cuts after the last `pre-commit: ` line, and the arm would stay green. ABOVE_ENTRY appears only in code at line 102, so that literal is checked properly. The defect is in a self-test and needs a later hook edit to matter, so its effect is contained. With comment lines dropped and `pre-commit: REFUSED` required as one string, only line 574 satisfies the check, so rewording it turns the arm red. | sound | a-grep-for-a-word-is-a-presence-probe | class:a-grep-for-a-word-is-a-presence-probe |
| 5 | verification | tools/roles/render_agents.py@c90492e9:2242 | medium | medium | confirmed | Read from source; the arm was not run. `run_close` (tools/roles/render_agents.py@c90492e9:2142-2147) hardcodes `--build slug` and `contextlib.chdir(root)` and only takes `of` for the unit. The two subprocess callers use the same `--build slug` and cwd=root. The GIT_DIR/GIT_INDEX_FILE cases still run in `root`, and `check_close_kits_arm` has its own temporary directory and pass file. So `root` and `build` in `owner` (tools/roles/close_pass.py@f5527025:472) are constant for every state file, the comparison at :482 is decided only by `form` and `unit`, and dropping either key changes no case. Spec 8 S1 promises all three keys, while its AC1 'Red when' names only build and unit. This diff introduced both the key and the cases. If the key were lost, `derive_kept_answer` could replay `committed <sha>` in a second worktree whose HEAD descends from that commit. Medium because the shipped code is correct today and only the regression guard is missing. Fix: it covers both unguarded keys and requires each case to be seen red. One caution for the builder: a printed fault is never replayed, and `check_state_record` already protects another build's record on disk. The visible red is therefore the stray `note:` line in the build case. In the root case it is a kept `committed` answer after a committed run with an unchanged pass file. | sound | - | class:filter-term-no-fixture-reaches |
| 6 | verification | tools/roles/render_agents.py@c90492e9:2271 | medium | medium | confirmed | The edited-state case plants only `mem/builds/tBFix/build/` paths carrying unit 1's id, while the call is for unit 2. I ran `check_state_record` beside a copy without the folder comparison. Both planted paths return False in each version. `memory/other/2026-01-01-build-TOOL-tBFix-2-x.md` and a `..` path carrying unit 2's id return False with the folder half and True without it. No other case edits a state file, so dropping the comparison at tools/roles/close_pass.py@f5527025:200 stays green. No case plants a `widened` stray either, so that part of `strays` (:507-510) is also unguarded. The builder's `..` probe exists only as a ledger line for AC3. The guard matters because `write_ledger` and `remove_record` write or unlink the path taken from the state. Medium because the shipped predicate is correct and only its regression check is partial. Fix: with the folder half cut, the ledger in another folder would be overwritten and the `..` deviation unlinked, so both go red. With `widened` left out of `strays`, its `note:` line disappears, which is also red. The state holds one ledger value, so the new ledger path replaces the current one or needs a second edited run; the unit half stays covered by the existing deviation path. | sound | - | class:filter-term-no-fixture-reaches |
| 7 | verification | tools/roles/close_pass.py@f5527025:418 | medium | medium | confirmed | I read both arms at 6260e9dc. The map step (tools/roles/close_pass.py@f5527025:404-420) is new in this diff. In check_close_kits_arm only the 'a function' case reaches the renderer with a non-memory file added for it, and it asserts exit 0 and the map in the commit. No case reads 'gen_map.py --write exited', and none refuses a commit after a render. The 'many reds' run faults before line 404, so it renders nothing. The refused-commit cases sit in check_close_pass_arm, whose fixture holds no codebase map (it asserts the 'no codebase map' note, tools/roles/render_agents.py@c90492e9:2214). The append at :418 matters: a corrected pass file listing only memory files skips the render at :404, and the reset at :302-304 unstages only paths kept in records['staged']. Without the append the staged map would be committed. Neither removal would turn an arm red. The shipped code is right today, so this is a contained test gap. Both proposed cases reach the named branches and would go red under the stated cuts: gen_map.py imports map_extractors at module level, so a broken one exits non-zero. | sound | - | class:refusal-branch-with-no-arm |
| 8 | intent | tools/roles/close_pass.py@f5527025:436 | medium | medium | confirmed | Traced in the code, not run. Line 436 clears records['widened'] on success. After a mixed reset the kept sha is no ancestor of HEAD, so derive_kept_answer returns None and the run starts anew. The take-back loop at :334 is empty. The work tree still holds the raised row, so measure_widened_rows (tools/memory-tree/ratchet.py@3caf8e04:966) raises 'at or below its row's', which :349 tolerates. `raised` stays empty and :380 stages neither shell-role.txt nor the widen record. The shell file is therefore committed without its row and record, with no fault or note. Deviations survive because 'exists' is put in `kept`, and the ledger path is kept. The diff made this reachable: at the base derive_kept_answer had no ancestor test, so the same line replayed the old answer and did not commit again. The arm's only case uses reset --soft with no shell file. The effect is contained: it needs a manual mixed reset, and the row and record stay in the work tree. The fix works: with `widened` kept, the loop finds the record absent from HEAD, restores the row, removes the record and widens anew. Where HEAD holds the record, the loop only drops the entry, so a later pass is unaffected. | sound | - | new:rerun-state-cleared-on-success |
