**Serves:** diff-review TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2
**Caused-by:** TOOL-aSingleRefusal-1

# Closing diff review, round 1: aSingleRefusal, one refusal per commit and the red-fix limits at every push

Tier-2 · 2026-12-24 · on `branch/fix-commits-78021e` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`).

The subject is the build's cumulative diff. Unit 1 makes the pre-commit hook refuse once, with every fault in one last list, and renders a stale codebase map and build index into the commit. Unit 2 grades the red-fix limits at the commit, at every push and by an in-place close. Every line ref in the items is pinned to its blob at `073584a427a8b0d610ae2425a5a3c399fd23907e`.

**Reviewed range:** `2199c446a025c1c1743a60dfb45e5780cb695556...073584a427a8b0d610ae2425a5a3c399fd23907e`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. The 14 confirmed findings describe 11 defects: one HIGH, five MEDIUM and five LOW. The HIGH one is that the build-index generator drops the index the hook hands it, so check 9 can pass, or render, an index that names a record the commit does not hold. M1 is a crash of the limits check being read as a limit breach, which refuses the push. M2 to M5 are missing or untied test arms over hook behaviour that is correct today.

## Review shape

Intensity **full** · raw **14** · confirmed **14** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

- Adjudicated tally by item: 11 items, 0 BLOCKER, 1 HIGH, 5 MEDIUM, 5 LOW.
- Adjudicated tally by raw confirmed finding: 14 findings, 0 blocker, 1 high (id 12), 8 medium (ids 2, 3, 4, 6, 7, 8, 9, 13), 5 low (ids 1, 5, 10, 11, 14).
- The tallies differ because H1 holds ids 2, 4 and 12, and M1 holds ids 3 and 13.
- Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound (ids 1, 5, 6, 8, 11), 1 judged UNSOUND (id 7), 8 judged INSTANCE-ONLY (ids 2, 3, 4, 9, 10, 12, 13, 14), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 4, high to medium).
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 2 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 70 items from `--for-diff 2199c446a025c1c1743a60dfb45e5780cb695556..073584a427a8b0d610ae2425a5a3c399fd23907e`, split security 14, correctness 14, seams 14, verification 14, intent 14.
- By design: 1 invariant from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin flags.
- Dispositions: unclassed is refuse; 70 class slugs and 258 leg names were handed.

No lens or batch died and no verdict was demoted, so this run is complete.

Two findings were confirmed with less than an end-to-end reproduction. For H1 the generator was run against a substitute index, and no whole `git commit` was replayed. L1 was confirmed by reading alone.

## HIGH

### H1 · Check 9 and the index render list the repository's index, not the commit's (ids 2, 4, 12)

**Where:** `.githooks/pre-commit@16f2b4c4:445` (the hygiene leg), `:451` (`--write` for a commit given paths), `:453` (`--write-staged`) and `:481` (the red-fix join). The cause is `tools/memory-tree/gen_build_index.py@e4d9ed8c:457`, where `run()` spawns git with `_build_git_env()` (`:442`).

**What is wrong:** For `git commit -a` and `git commit -- <paths>`, git hands the hook a separate index in `GIT_INDEX_FILE`, and the hook passes it on through `with_hook_index`. The generator's `_build_git_env()` removes that variable. Every listing made through `run()`, including the one in `collect()` (`:1685`), therefore reads the repository's real index. Only the staged-set trigger and the final `git add` read the handed one. The red-fix join at `:481` also runs outside `with_hook_index`.

**Consequence:** Two reachable cases put a wrong index into a commit.

- A record is removed with plain `rm` and committed by `-a`, or by path, beside another memory change. The real index still lists it, so the build README keeps naming the deleted record, and the second grading agrees.
- A record is staged but not named in `git commit -- <paths>`. The generator still counts it, so an index that names a record HEAD does not hold can pass. In reverse, a correct commit given paths can be refused as stale because of an unrelated staged record.

A skeptic reproduced the first case at the generator. With an index lacking one record, `--write` exited 0 and the README's `briefs` row still named that record. This contradicts spec 1's S5, the line "Every check reads what the commit holds" in `help/commit-checks.md@3d595917:24`, and `help/commit-render.md@eb7bdd95:34`. The new arms miss it because their stand-in generator never lists the index through the generator's own git environment.

**Grades:** id 12 high, ids 2 and 4 medium, all binding. The path is narrow, and the full check at the push would still red.

**Fix (all three proposals judged INSTANCE-ONLY; this joins the skeptics' class-level fixes):**

1. Have the hook set one explicit opt-in beside `GIT_INDEX_FILE`, and have `_build_git_env()` keep the variable when the opt-in is set. Callers without the opt-in keep dropping it.
2. Honour the same opt-in in the other git readers on the render path: `read_render_state` (`:1543`), which feeds the render key; `tree_lib.read_git_output` (`tools/memory-tree/tree_lib.py@8ab7c7ad:679`); `design_lib.run_git` (`tools/memory-tree/design_lib.py@bd57908b:171`); and the `run_git` helpers `library_views` and `research_returns` use.
3. Cover every mode the hook or its staged leg calls: `--check --staged`, `--check-coverage --staged` (check 29), `--check-asbuilt --staged` (check 30), `--write-staged`, and the hook's `--write`. `--print-bindings` (check 21) follows from the same function, though that check runs only outside the staged leg.
4. Run `build_records.py join red-fix --staged` under the handed index too, both as check 31 and at `:481`.
5. Revise spec 1's section 3, which bars an edit of `gen_build_index.py`.

If the generator must stay untouched, correct S5 and both help pages instead, naming every check that reads the repository's own index. The finders' proposals cure only the cited instance: they carry the index through check 9's and the renderer's modes and leave the other readers dropping it.

**Left-shift gate:** add arms with the real generator to `.githooks/pre-commit.test.sh`, run by the `branch-guard self-test` leg.

- Remove a `prompts/` record with plain `rm`, edit another memory file, and commit with `-a` and with paths. HEAD's build README must not name the record, and a full `--check` must be clean.
- Stage a new record, render, and commit only the rendered files by path. Expect a refusal.

Disposition `class:decision-re-derived-by-a-second-process` for all three ids.

## MEDIUM

### M1 · A crash of the limits check refuses the push as a limit breach (ids 3, 13)

**Where:** `.githooks/pre-push@98894d38:1065`, refusing at `:1075`. The same reading stands at `.githooks/commit-msg@c04ab07a:186`. Id 13 cites `.githooks/pre-push:58`, and its skeptic placed the code at `:1052-1077`.

**What is wrong:** The hook treats every exit 1 of `routed_commits.py --red-fix-limits` as "over the limits". An uncaught Python exception also exits 1. The script imports `tree_lib`, `commit_trailers` and `history_store` before `main` runs (`tools/memory-tree/routed_commits.py@fa3d365d:166-171`), and `main` catches only `Refusal`. Kit resolution tests only that `routed_commits.py` exists.

**Consequence:** With a partly installed or mismatched memory-tree kit, the push of any unpublished `Red-fix:` commit is refused. The message says the commit is over the inline lane's limits, and the journal records `red-fix-limits`, although nothing was graded. The script copied alone to an empty directory printed `ModuleNotFoundError` and exited 1. Spec 2's S6 promises one printed line and no refusal here. The effect is contained: the check fails closed and the traceback is printed.

**Fix (both proposals judged INSTANCE-ONLY; this is the skeptics' class-level fix):** in both hooks, refuse only when exit 1 comes with the script's own finding line.

- In `.githooks/pre-push`, require a line opening `routed-commits FAILED`; otherwise print the existing NOT checked line. The skeptic of id 13 matched on `outside the inline lane`, which the same finding line carries.
- In `.githooks/commit-msg`, capture and print the output of `--red-fix-message`, and refuse only on the same opening; otherwise print the existing `could not run` line.
- Do not rely on a catch-all inside `main`, because the sibling imports fail before it runs.

The finders' proposals cure `.githooks/pre-push` alone.

**Left-shift gate:** one arm per hook with a stand-in script that is `raise ImportError('x')`, expecting the push or the commit to go through with one line. The push arm belongs in `.githooks/pre-push.test.sh`, beside the exit-2 arm. Disposition `new:crash-exit-read-as-a-finding` for both ids.

### M2 · No arm fails when already published fixes stop being excluded (id 6)

**Where:** `.githooks/pre-push.test.sh@4f62208a:3804`, over the listing at `.githooks/pre-push@98894d38:1055`.

**What is wrong:** Spec 2's S5 grades only commits a push publishes for the first time, which the hook gets from `--not --remotes`. The fixture's landed main is one commit with no `Red-fix:` line, so no arm has a published fix in its history.

**Consequence:** Remove `--not --remotes` and every arm still gets its expected answer. In this repository the same break would refuse pushes over published history. 547 `Red-fix:` commits are reachable from HEAD, and one of them, the published and waived `e5b59e23`, exits 1 under a check that reads no waiver. The shipped line is correct, so this is a missing check.

**Fix (judged SOUND by the skeptic):** land an over-limit `Red-fix:` commit on the fixture's main, pushed with `--no-verify` before the arms, and build the `clean` commit on it. The existing assertion, exit 0 and no `routed_commits.py` start, then covers the exclusion. The landed fix must leave file contents that the over-limit arm's edits still change.

**Left-shift gate:** that arm, in the suite the `pre-push self-test` leg runs, seen red with `--not --remotes` removed. Disposition `class:observed-by-claim-no-arm-discharges`.

### M3 · The map render hangs on a test name that nothing ties to its source (id 7)

**Where:** `.githooks/pre-commit.test.sh@d572b37e:536` and `:616`, over `.githooks/pre-commit@16f2b4c4:421` and `:102`. The line is really printed at `tools/codebase-map/test_codebase_map.py@64c9f798:364`.

**What is wrong:** The hook renders the map only when it reads the literal `FAIL test_generated_artifacts_are_fresh`. The suite types the same literal into its stand-in. No check joins either copy to the function name the map kit prints.

**Consequence:** If that function is renamed, or its FAIL line changes, commits are still refused but the map is never rendered again and the reason drops out of the list. Every arm stays green.

**Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):** derive the stand-in's line and `map_entry` from the tracked `test_codebase_map.py`. Read its `print(f"FAIL {fn.__name__}` format, require `def test_generated_artifacts_are_fresh`, and exit 2 when either is absent. Also add `{prefix}/codebase-map/test_codebase_map.py` to the `guard` of the `branch-guard self-test` row (`tools/gate-legs.json@b3a57800:2826`). Without that guard entry the bar skips the arm on the very change it should catch.

**Left-shift gate:** the derived arm plus the guard entry. See it red with the function renamed in a scratch copy, and see the leg selected by a change to that file alone. Disposition `class:two-answers-to-one-question`.

### M4 · The dirty-tree decline is tested only for a commit given paths (id 8)

**Where:** `.githooks/pre-commit.test.sh@d572b37e:617`, over the check at `.githooks/pre-commit@16f2b4c4:333-335`.

**What is wrong:** The hook declines to render the map when the work tree holds changes the commit does not. The AC4 loop runs every map state with `form=paths`. Spec 1's AC4 table asks for the changed-file state "under the map's entry in every form".

**Consequence:** Limit the check to commits given paths and the suite stays green. A plain or `-a` commit would then stage a map rendered from edits or untracked files it does not hold. The hook is correct today.

**Fix (judged SOUND by the skeptic):** run the `changed` state in the plain form too, with `src/app.txt` staged and `other.txt` modified but not staged, and assert `other.txt` under the map's entry. Add a plain case with an untracked file.

**Left-shift gate:** those two arms, in the suite the `branch-guard self-test` leg runs, seen red with the check skipped when `partial` is empty. Disposition `class:observed-by-claim-no-arm-discharges`.

### M5 · A failing leg with no refusal line can drop off the list unseen (id 9)

**Where:** `.githooks/pre-commit.test.sh@d572b37e:585`, over `add_refused_gate` at `.githooks/pre-commit@16f2b4c4:93`.

**What is wrong:** A derived leg that prints no `FAIL` or `check N FAILED` line is listed by its `pre-commit: <leg> FAILED` line. In the new fixture that line always follows a FAIL line, so the branch never adds an entry. The older AC3 arm matches the runner's raw output, not the numbered list. The 300-character cut and the three-line join limit have no arm either.

**Consequence:** Drop the branch and two legs failing together can end in `REFUSED — 1 fault(s)` with the second leg missing. The fallback fires only when the whole runner produced no entry. The build's one-list promise would break with the suite green.

**Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):**

- Make the stand-in runner also print `pre-commit: other FAILED (rc 1)` for a second leg with no refusal line, and assert the list counts it and shows it.
- Test the join limit with a short FAIL line followed by four detail lines. The third must be in the entry and the fourth must not.
- Test the cut with a separate FAIL line longer than 300 characters, asserting the entry is cut at 300.

The finder's proposal cures the second-leg case alone. Its one combined long line cannot test the join limit, because the cut removes every joined line whether or not the limit exists.

**Left-shift gate:** those arms, in the suite the `branch-guard self-test` leg runs, each seen red with its own branch removed. Disposition `class:refusal-branch-with-no-arm`.

## LOW

### L1 · Signature output can enter the red-fix listing as false shas (id 1)

**Where:** `.githooks/pre-push@98894d38:1055`, split into words at `:1061`.

**What is wrong:** The hook runs `git log --format=%H` without pinning `log.showSignature=false`, then treats each word of the output as a sha. With that setting on, git adds the signature check's text to the output. The kit's own reader pins the setting (`tools/memory-tree/routed_commits.py@fa3d365d:214`).

**Consequence:** For a user with `log.showSignature=true` who pushes a signed `Red-fix:` commit, each stray word starts a python process and prints a false "NOT checked" line. The real sha is still graded, so the push's verdict does not change. This is confirmed by reading, not reproduced: the skeptic's probe was blocked by the role guard, and the clone holds no signed commit among its 300 newest.

**Fix (judged SOUND by the skeptic):** write the listing as `git -c log.showSignature=false log --stdin ...`, or use `git rev-list` with the same filters. In the loop, skip any word that is not 40 or 64 lowercase hex characters.

**Left-shift gate:** an arm in `.githooks/pre-push.test.sh`: in a scratch clone with `log.showSignature=true`, push a commit carrying a gpgsig header and a `Red-fix:` trailer, and assert no `NOT checked for` line. Disposition `new:parsed-git-output-under-ambient-config`.

### L2 · Passing tests are joined into a numbered fault (id 5)

**Where:** `.githooks/pre-commit@16f2b4c4:95`, in `add_refused_gate`.

**What is wrong:** After a refusal line, the hook joins up to three following lines into that entry. The map kit prints `ok   <test name>` for each passing test in the same loop as its FAIL blocks, and those lines are not skipped.

**Consequence:** When a middle test fails with a short message, its entry ends with the names of tests that passed. Only the list's wording changes. The suite misses it because its stand-in prints `ok` after the last FAIL block.

**Fix (judged SOUND by the skeptic):** add the case arm `"ok   "*) open=0 ;;` ahead of the catch-all.

**Left-shift gate:** put an `ok   test_x` line between two FAIL blocks in the AC1 arm and compare the entries exactly. Disposition `gate:branch-guard self-test`.

### L3 · Several decline reasons have no arm (id 10)

**Where:** `.githooks/pre-commit.test.sh@d572b37e:553`, over `.githooks/pre-commit@16f2b4c4:347`, `:349`, `:422`, `:423`, `:449` and `:450`.

**What is wrong:** No arm reaches these branches: the renderer moved nothing, `gen_map.py` does not resolve, `gen_build_index.py` does not resolve, no python launcher resolves (two places), and a refused `git add`. Spec 1's section 4 states each as a decline with its reason in the list.

**Consequence:** Any of these branches can be collapsed or lose its reason with the suite green. No wrong behaviour was shown.

**Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** add one AC4-style state for every decline literal in the hook: a renderer that moves nothing, each generator absent, no usable launcher at the map block and again at the index block, and a refused `git add`. The last uses a pre-existing `.git/index.lock.lock` under a commit given paths, which the arm removes afterwards. Each asserts the reason under the stale check's entry and an unchanged `git status --short`. The finder's proposal leaves the missing index generator and both missing-launcher lines without an arm.

**Left-shift gate:** those states, in the suite the `branch-guard self-test` leg runs, each seen red with its branch collapsed. Disposition `class:refusal-branch-with-no-arm`.

### L4 · Nothing checks that a clean commit runs each leg once (id 11)

**Where:** `.githooks/pre-commit.test.sh@d572b37e:600`.

**What is wrong:** Spec 1's S9 says a clean commit runs the same legs as before, once each. Only AC7, a one-off timing, observes it. The suite's one run counter is read on commits whose first grading fails.

**Consequence:** A later change that makes a second grading unconditional doubles the cost of every commit with the suite green. The spec puts the hygiene leg's work at about 35 s (PINNED 2026-12-23, node a). The code is right today.

**Fix (judged SOUND by the skeptic):** have both stand-ins append a line to a counter file. Assert one run of each after a commit that is not stale, and two of the derived runner after a map render. The file must be git-ignored, because the render declines over untracked files.

**Left-shift gate:** that arm, in the suite the `branch-guard self-test` leg runs, seen red with the regrade made unconditional. Disposition `class:rule-stated-with-no-check-that-fails`.

### L5 · The policy texts still say the render switch covers the build index alone (id 14)

**Where:** `tools/policy/catalogue.toml@faf632bd:852` and `:1983`, and `help/policy.md@6c384066:27`. The finding cites `help/commit-render.md@eb7bdd95:12`, which is itself correct.

**What is wrong:** `memory.staged-render` now also governs the codebase map's render and the render of a commit given paths, and the hook reads the key itself. The catalogue still names the build index alone, and `help/policy.md` still names only the generator's `--write-staged` as its reader.

**Consequence:** A reader who looks the key up is not told that turning it on also lets the hook write and stage the codebase map. No behaviour is wrong.

**Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** name the codebase map beside the build index in the key's summary (`:852`) and in the memory group's purpose (`:1983`). Change `help/policy.md:27` to say that the pre-commit hook and the generator's `--write-staged` both read the key. Then re-render what derives from the catalogue, and refresh the `usage: policy:memory.staged-render` fingerprint in `help/commit-render.md` if it moved. The finder's proposal leaves the group purpose stale.

**Left-shift gate:** no handed leg can tell that a summary's prose is incomplete, so this goes to the bug-class checklist. When a change gives a policy key a new reader or effect, search the catalogue and `help/` for the key's name. Disposition `class:amendment-leaves-its-other-half-standing`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=14 confirmed=14 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=8 low=5 agents=11 out-tokens=119455 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | .githooks/pre-push:1055 | low | low | confirmed | True by reading, not reproduced: my scratch-repository probe was blocked by the role guard. .githooks/pre-push:1055 runs a bare `git log --stdin ... --format=%H`, sends only stderr to /dev/null, and word-splits stdout into the loop, which starts one python per word. git prints the signature check into the log's stdout when log.showSignature is on. The repo already treats that as a hazard: tools/memory-tree/routed_commits.py run_git pins `-c log.showSignature=false`, and the comment at tools/codebase-map/map_diff.py@9606e45b:185 says the setting prints gpg text into parsed stdout. No pin exists in .githooks. The base hook has no red-fix-limits block, so this diff introduced it. A gpg word names no commit, so the verb raises Refusal, exits 2, and the hook prints a false NOT checked line. The real sha is still listed and graded, so the verdict on the push does not change. The effect is noise and some extra python starts for signed Red-fix commits under a non-default setting. The fix is sound: either listing form yields shas alone. It is the only parsed `git log` the diff adds to the hooks; the pre-existing one near line 2240 is outside this diff. | sound | - | new:parsed-git-output-under-ambient-config |
| 2 | correctness | .githooks/pre-commit:451 | medium | medium | confirmed | gen_build_index.py run() passes env=_build_git_env(), which drops GIT_ENV_LEAKS, and that list holds GIT_INDEX_FILE. collect() and plan() list tracked files only through run(), so the render and check 9's compare read the real index although the hook wraps them in with_hook_index. I ran collect() plus render_routes() in memory with one listed but absent prompts path for aSingleRefusal. Nothing raised, and the briefs row changed from '...2-3-builder.md, ...2-2-builder.md and 6 more' to naming the absent file first with 'and 7 more'. So a record deleted by plain rm and committed by -a or by paths is still named in the README, and the regrade agrees with it. Check 21, which could notice an unreadable record, runs only when STAGED=0. I did not run a real commit end to end. For -a the base also missed this, because its hygiene trigger read the real index. The `--write` render for a commit given paths is new here, and so is the claim that both checks read what the commit holds (S5, spec section 4 step 4, help/commit-render.md). Spec section 4 names this exact deletion as the reason for running the renderer under the handed index. The result is a stale README that the bar reds later, so the effect is contained. On the fix: passing the variable through run() cures collect and plan, but other readers on the render path strip it separately. These are read_render_state, which feeds the render key, and tree_lib.read_git_output, which lists `ls-files -s` for the leg rows. | instance | second-implementation-is-not-a-second-opinion | class:decision-re-derived-by-a-second-process |
| 3 | correctness | .githooks/pre-push:1065 | medium | medium | confirmed | The case at .githooks/pre-push:1065 maps every exit 1 to _rl_bad=1, and the block then refuses as red-fix-limits. routed_commits.py imports tree_lib, commit_trailers and history_store at module level, before main runs, and main catches only Refusal. An ImportError, or an uncaught OSError or decode error, therefore exits 1; I ran `python -c "raise ImportError('x')"` and got rc=1. resolve_kit_dir is asked only for the anchor file routed_commits.py, so a half-installed kit reaches this path. The push is refused with a message that the commit is over the limits, although nothing was graded. That contradicts spec 2 S6, which says a commit that cannot be graded is one printed line and no refusal. The suite's arms cover a verb that exits 2, a missing kit and a failed listing, not a crash. The traceback is printed and nothing is lost, so the effect is contained. On the fix: SAY is `routed-commits`, so testing for `routed-commits FAILED` separates a finding from a crash and cures the push. The alternative inside main would not catch an ImportError, because the imports run first. .githooks/commit-msg:186 reads exit 1 from the same module the same way, and this diff routes the new limits through it, so that instance stays. | instance | - | new:crash-exit-read-as-a-finding |
| 4 | seams | .githooks/pre-commit:445 | high | medium | confirmed | Read and probed. `run()` in gen_build_index.py passes `_build_git_env()`, which drops GIT_INDEX_FILE (listed in tree_lib GIT_ENV_LEAKS). `collect` and the bindings read list files through it. I re-ran the listing probe with an index copy lacking one record: git listed nothing, `gen_build_index.run` still listed the record. So under `git commit -- <paths>` the trigger (`check_staged_render`) reads the handed index while check 9's render lists the real one. A record staged but not named is counted, contrary to S5 and to the new sentence in help/commit-checks.md. The red-fix join half also holds: line 481 runs outside `with_hook_index`, and its docstring says it grades HEAD against the records in the index, so an unnamed staged record can satisfy it. The generator's drop exists unchanged at the base, where the hygiene leg ran outside the handed index. What this diff adds is the S5 and help claim that is not met, and the plain `--write` path for commits given paths. Graded medium, not high: the case is narrow, `write_commit_render` declines when the record is untracked under the handed index, and the full render at the push boundary still reds. I did not replay a whole commit. Fix: it names only check 9's modes and the join. The same hygiene leg also calls the generator for check 21 (`--print-bindings`), check 29 (`--check-coverage --staged`) and check 30 (`--check-asbuilt --staged`), which list through the same scrubbed `run()`. The documentation alternative omits those three as well. The code half also edits the generator, which the spec's section 3 puts out of scope, so it needs a spec revision. | instance | decision-re-derived-by-a-second-process | class:decision-re-derived-by-a-second-process |
| 5 | seams | .githooks/pre-commit:95 | low | low | confirmed | Replayed the real `add_refused_gate` on a FAIL block with a one-line message followed by three `ok   <test>` lines. The entry came out as `FAIL test_dossier_holds_no_prose · memory/map/x.md:12 prose · ok   test_dossier_affordance_present_or_graced · ok   test_dossier_prose_carries_no_typed_count`. test_codebase_map.py prints `ok   {name}` for each pass in the same loop as the FAIL blocks, and precommit.py passes that output through unfiltered, so it is reachable whenever a middle test fails with fewer than three message lines. Only the wording of the list changes; the refusal and its exit code do not. The suite's stub prints its one `ok` line after the last FAIL block and matches by substring, so it cannot see this. Fix: a `"ok   "*) open=0 ;;` arm ahead of the catch-all closes the entry at the first pass line, the FAIL test runs before the `case` so the next fault still opens, and the arm with an `ok` line between two FAIL blocks would observe it. | sound | - | gate:branch-guard self-test |
| 6 | verification | .githooks/pre-push.test.sh@4f62208a:3804 | medium | medium | confirmed | Read the whole block of arms. The fixture's landed main is the single commit `base` with no `Red-fix:` line. With `--not --remotes` cut, the over and below pushes still list the over-limit fix and are refused, the clean push and the deletion still list nothing, the exit-2 and missing-kit arms still print one line each, and the bad-sha listing still fails. No arm changes its answer. The spec's own staged breaks are the block cut and the listing limited to the default branch, so losing the exclusion is not among them, and S5's `for the first time` is unobserved. I re-ran the evidence: 547 `Red-fix:` commits are reachable from HEAD, 5 of them not on a remote, and `routed_commits.py --red-fix-limits e5b59e23` exits 1 on L2, so the same break here would refuse pushes over published history. The shipped hook line is correct today, so this is a missing check with a contained effect. Fix: an over-limit fix landed on main with --no-verify is tracked by origin/main, so the correct hook starts no grader on the clean push. Without the exclusion that push would list and refuse it, and the existing `0\|0\|` assertion reds. `rl_b` and the later arms build on that tip unchanged, provided the landed fix leaves file contents that the over arm's edits still change. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 7 | verification | .githooks/pre-commit.test.sh@3dfdb790:536 | medium | medium | confirmed | Observed: .githooks/pre-commit:421 starts the map render only on the literal `FAIL test_generated_artifacts_are_fresh`, and :102 matches the same literal to place the reason. The suite types it again at :536 (the stand-in runner) and :616 (map_entry). The real line comes from tools/codebase-map/test_codebase_map.py's `print(f"FAIL {fn.__name__}\n{exc}")`. A grep outside memory/ finds the name only in the hook, this suite and the codebase-map kit, and no check joins them. The base hook has no such literal, so this diff introduced it. After a rename the commit is still refused, but the render and its reason vanish while every aSR-1 arm stays green. Fix: deriving the line is right, and the suite already does it for check 9 through fail_tpl. It is not enough alone. The `branch-guard self-test` row in tools/gate-legs.json is guarded on `.githooks/`, `{prefix}/memory-tree/check-memory-hygiene.sh` and `{prefix}/lib/` only. A commit that renames the function in codebase-map trips none of those, so the guarded bar would skip the new arm on the very change it is meant to catch. | unsound | liveness-negative-from-another-population | class:two-answers-to-one-question |
| 8 | verification | .githooks/pre-commit.test.sh@3dfdb790:617 | medium | medium | confirmed | Observed: in the AC4 loop (:617-634) `form=paths` holds for switch, changed, staged and exit. Only `readme` sets `plain`, and there src/app.txt and map.txt are both v0, so the map leg passes and write_commit_render never runs. The other arms that render the map in plain or -a form (AC2, and AC6 plain) start from a tree with no foreign change. No arm therefore reaches the `dirt` check at pre-commit:333-335 with a dirty tree and `partial` empty, and limiting that check to `$partial` would leave the suite green. Spec 1's AC4 table asks for the changed-file state 'under the map's entry in every form'. The hook's present behaviour is correct, so this is a missing arm. Fix: with src/app.txt staged and other.txt modified, or an untracked file present, the current code declines and names the file. With the check skipped for non-partial forms, the map and then the index are rendered and the commit lands, so both arms go red. The code branches on `partial` alone, so plain also covers -a. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 9 | verification | .githooks/pre-commit.test.sh@3dfdb790:585 | medium | medium | confirmed | Observed: every aSR-1 fixture prints `pre-commit: map FAILED (rc 1)` after a FAIL line, so the entry-adding side of pre-commit:93 is never exercised. The older AC3 arm (:333) matches `pre-commit: A FAILED (rc 1)` anywhere in the output, which the raw echo of the runner satisfies. I ran the extracted add_refused_gate in scratch over two failing legs, one with a FAIL line and one without. The original gives 2 entries, the last being `other FAILED (rc 1)`. With the branch removed it gives 1 entry and the second leg is lost, because the fallback fires only when the whole runner produced none. Several manifest rows carry `precommit`, so two legs can fail together. No arm exercises the 300-character cut or the three-line limit either. Fix: the second-leg arm works. The combined long-line arm does not cover the join limit. With a FAIL line already over 300 characters the cut removes every joined detail, and in my probe the fourth line was absent both with the limit and with the limit removed. That assertion is vacuous, so one named gap would stay open. | instance | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 10 | verification | .githooks/pre-commit.test.sh@3dfdb790:553 | low | low | confirmed | A grep of .githooks/pre-commit.test.sh finds no arm that reads `moved nothing`, `no gen_map.py resolves`, `no gen_build_index.py resolves` or `no python launcher resolves`. The only launcher text in the suite is the policy guard's. AC4's five states are switch, changed, staged, exit 1 and readme. AC6 uses a renderer that exits 1, so the failure branch of `write_commit_render` is never entered through its `git add` arm. The diff added all these branches, and spec 1 section 4 states them. The put-back code itself is exercised by AC6, so only its entry by a refused add is uncovered. This is a test gap with no wrong behaviour shown. The fix covers three of the lines and leaves the missing index generator and both missing-launcher lines without an arm. | instance | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 11 | verification | .githooks/pre-commit.test.sh@3dfdb790:600 | low | low | confirmed | Spec 1 S9 is observed only by AC7, a one-off timing, and section 7 lists no arm for it. In the suite, `.hy-runs` is written only by `run_render_commit`, whose stand-in always fails its first run, so no clean commit is counted. The aSR-1 stand-ins from `init_refusal_repo` keep no counter, and the derived-leg arms match `*"A RAN"*`, which two runs also satisfy. Today's code is right, since both second gradings sit inside failure branches, so this is a missing regression check only. The fix counts both legs on a clean commit and after a render. Its counter file must be ignored, as the fix says, because `write_commit_render` declines on untracked files. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 12 | intent | .githooks/pre-commit:445 | high | high | confirmed | Reproduced in a scratch clone at 073584a427. I made an index copy without the newest aSingleRefusal prompts record, removed the file, and ran `gen_build_index.py --write` with GIT_INDEX_FILE naming that copy, as the hook does for a commit given paths. The copy listed the record 0 times. The generator exited 0, and README.md line 83 still named the deleted record in its `briefs` row, while the unit's spec table was rewritten. With the record also gone from the real index, a second `--write` changed that README row. The cause is `run()` using `_build_git_env()`, which drops GIT_INDEX_FILE, so `collect()` lists the real index; `check_staged_render` alone sees the deletion. `write_commit_render` does not decline, because the file is absent from both the handed index and the work tree. So `--check --staged`, which uses the same `collect()`, passes a listing the commit does not hold, against S5 and against help/commit-checks.md line 24. At the base the leg did not read the handed index, so the claim and the `--write` path are new here. I ran the generator and not a whole `git commit`. The path is narrow, a plain `rm` beside another memory change, and the push's full check would still red. The fix leaves out `--print-bindings`, which the same hygiene leg calls at lines 754 and 1802 through the same `run()`. The other engines I read, corpus_ids, row_grammar and gotchas, inherit the variable. | instance | - | class:decision-re-derived-by-a-second-process |
| 13 | intent | .githooks/pre-push:58 | medium | medium | confirmed | The code is at .githooks/pre-push:1052-1077, not line 58. Its `case` maps every exit 1 of `routed_commits.py --red-fix-limits` to `_rl_bad=1`, then refuses as `red-fix-limits` with 'is over the inline lane's limits'. `main()` catches only `Refusal` (exit 2), so any other exception exits 1. `resolve_kit_dir` tests only that `routed_commits.py` exists, while the module imports tree_lib, commit_trailers and history_store at top level. I re-ran the probe: the file copied alone, run with `--red-fix-limits HEAD`, prints ModuleNotFoundError for tree_lib and exits 1. Spec 2 S6 and the block's own comment both promise one line and no refusal for a commit that cannot be graded. The AC5 arms cover a stand-in exiting 2, a missing kit and a failed listing, never a raise. The block is new in this diff. The effect is contained: it needs a broken or mismatched kit and a `Red-fix:` commit, it fails closed, and the traceback is printed. Fix: matching the verb's own finding line cures the push hook. The same reading stands in .githooks/commit-msg, where any exit 1 of `--red-fix-message` calls `write_refusal_exit red-fix-trailer`, though that hook also means a check that could not run to be one line. That reading predates this diff, but the diff routes the limits through it. | instance | - | new:crash-exit-read-as-a-finding |
| 14 | intent | help/commit-render.md:12 | low | low | confirmed | tools/policy/catalogue.toml@faf632bd:852 still says the key decides 'Whether the pre-commit hook renders and stages the build index when check 9 refuses a commit', and help/policy.md:27 still names only the generator's `--write-staged` as its reader. In this diff `write_commit_render` in .githooks/pre-commit reads `memory.staged-render` itself, and it governs the codebase map's render and the index render of a commit given paths. At the base the hook had only the `--write-staged` call, so this diff made both texts incomplete. Neither file is in the diff's file list. S10 is worded about texts stating 'the old order or the old index', so the breach of S10 is arguable, but the texts are stale either way. help/commit-render.md, which both the policy page and the reference link to, is correct, so this is documentation only. Fix: it covers the two cited texts but leaves the group purpose at tools/policy/catalogue.toml@faf632bd:1983, which also names the build index alone. Changing the summary may also move the `usage: policy:memory.staged-render` fingerprint in help/commit-render.md, which is a marker in an authored page. | instance | - | class:amendment-leaves-its-other-half-standing |
