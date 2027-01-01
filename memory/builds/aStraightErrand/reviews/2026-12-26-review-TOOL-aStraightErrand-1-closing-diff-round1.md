**Serves:** diff-review TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-3
**Caused-by:** TOOL-aStraightErrand-1

# Closing diff review, round 1: aStraightErrand, three units

Tier-2 · 2026-12-26 · on `branch/exciting-shtern-a1edfc` · 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Unit 1 adds `tools/roles/close_pass.py`, the one command a builder closes its pass with, plus the role text and harness wording that send agents to it and rule R19 that reds when they stop. Unit 2 makes `gov_record.py new <kind> --help` print the kind's fields. Unit 3 makes the prepare-commit-msg hook write its `Gov-*` trailers at the start of the trailer block. Each line ref below is `<path>@<blob sha8>:<line>`, the blob being the file's at the reviewed sha `62acdee9`.

**Reviewed range:** `23fb5e46cb4ade18fd28080c1692705e86557344...62acdee9b018c0d42505bef3c6bed9f939568f27`. **ROUND 1.**

## Verdict: BLOCKED

One item blocks: `close_pass.py` can overwrite one unit's committed acceptance ledger with another unit's and still answer `committed` (B1).
Of the ten MEDIUM items, five are behaviour defects of the same program (M1 to M5) and five are missing checks (M6 to M10).
The behaviour those five leave unchecked is right today, except one regex in M6 that misses two red lines.
The two LOW items are a narrower shell-file rule and one unguarded prompt sentence.
B1 was established by reading, and no skeptic reports a reproduction of it.
No finding concerns unit 3's change.

## Review shape

Intensity **full** · raw **20** · confirmed **19** · refuted **0** · merged **1** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 3 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 7 | 7 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

The merged finding is id 3, a duplicate of id 1. The appendix shows its row with the verdict `refuted` because its skeptic folded it there. The claim itself is true.

Adjudicated, by item: **1 BLOCKER · 0 HIGH · 10 MEDIUM · 2 LOW** (13 items).
Adjudicated, by raw confirmed finding: **1 BLOCKER · 2 HIGH · 14 MEDIUM · 2 LOW** (19 findings).

Every finding keeps its binding grade.
No refuted finding and no same-address pair was shown, so no twin flag is raised.

## Run integrity

- Lenses **5/5** returned, **0 DIED**. Skeptic batches **5/5** returned, **0 DIED**.
- **0** contradictory verdicts demoted to unverified, **0** orphaned duplicate refutations demoted to unverified, **1** duplicate refutation counted as a merged confirmation, **0** spurious verdicts discarded, **0** duplicates.
- Fixes on confirmed findings: **11** judged sound, **6** judged UNSOUND, **2** judged INSTANCE-ONLY (curing the cited instance and leaving its class standing), **0** none proposed, **0** NOT JUDGED.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **3** RE-GRADED by the skeptic (ids 4, 11 and 12, each from high to medium).
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents supplied as `specs`.
- Checklist: 67 items, acquired by the harness from `--for-diff 23fb5e46cb4ade18fd28080c1692705e86557344..62acdee9b018c0d42505bef3c6bed9f939568f27`, each assigned to exactly one of 5 lenses: security 14, correctness 14, seams 13, verification 13, intent 13.
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed refuse. 67 class slugs handed, and 260 leg names read from `tools/gate-legs.json`.

## Items

### B1 — BLOCKER — a second unit's close overwrites the first unit's committed acceptance ledger (ids 1, 7, 18)

**Where:** `tools/roles/close_pass.py@ca4e46be:276`. The state is read at line 386, and its ledger path is kept past the commit at line 346.

**What is wrong:** The state file is named after the pass file's path and nothing else.
It stores no unit, build or repository root, and `main` compares none of them.
Line 276 reuses any ledger path the state already holds, and line 346 keeps that path on purpose after a commit.
So when unit A has closed with `<scratch>/pass.json` and unit B writes its own `<scratch>/pass.json`, the changed bytes start a new run on A's state.
`write_ledger` then writes B's text over A's ledger, and the run commits it.
A fix pass of the same unit that reuses the path loses the first pass's ledger the same way.

**Consequence:** A's acceptance evidence is replaced at HEAD, B's evidence sits under a file name carrying A's id, and B has no ledger of its own. The answer is still `committed`.
If A's run failed before its commit, B's run also unstages and deletes A's uncommitted deviation records (lines 297 to 303), which nothing else holds.
The path is reachable: the role text says only "The pass file, in your scratch folder", and all agents of a session share that folder. The help page says running the line again is always safe.
The overwrite needs both closes to carry `acceptance`. Arm 31 closes one unit only, so it cannot see this.

**Grade:** blocker, the binding grade of id 7. Ids 1 and 18 keep high, because their skeptics weighed that a pass file name must be reused and that a committed ledger survives in history.

**Fix (judged SOUND by the skeptic on all three findings):**

1. Store the repository root, the build and the unit in the state file, and start from an empty state when any of them differs from this call's.
2. Drop the kept `ledger` once HEAD holds it and the pass file has changed. This is what cures the fix-pass case, which step 1 alone leaves standing.
3. Before writing or unlinking a path taken from the state, require that it sits in `<memory_root>/builds/<build>/build/` and that its name carries `-build-<unit>-`.

**Left-shift gate:** Extend arm 31 (`roles render selftest`). Close unit 1 with an acceptance entry, then unit 2 through the same pass file path, then a fix pass of unit 2. Unit 1's ledger must be byte-identical and each later pass must have a ledger of its own. See it red first. **Disposition:** id 1 `class:record-address-trusted-over-its-file-name`; ids 7 and 18 `class:content-key-omits-a-supplied-input`.

### M1 — MEDIUM — a fault the caller already read is printed again as if the fix had failed (ids 5, 10, 13, 19)

**Where:** `tools/roles/close_pass.py@ca4e46be:169` (the replay test) and `tools/roles/close_pass.py@ca4e46be:418` (the save).

**What is wrong:** Every fault is saved with `shown: False`, including one the same process prints to its own caller a few lines later.
The next call replays that fault whenever its input key is unchanged.
The key covers only the pass file and the listed files.
A fix made anywhere else is therefore not seen: an unstaged foreign path, a cleared `index.lock`, a repaired hook, a seeded list, a conf value.
No check reaches this branch, because arm 31 rewrites the pass file between its fault and its rerun.

**Evidence:** A skeptic called `derive_kept_answer` with exit 1, `shown` False and an equal key. It returned the old fault.

**Consequence:** The builder fixes the fault, runs the same line as told, and gets the identical `not committed` list although nothing ran. It reads its fix as failed, and either diagnoses again or returns the unit uncommitted. The help page and the role text promise a new start after a fix. A third call does run, so the effect is contained.

**Grade:** medium, the binding grade of all four.

**Fix:** The finders' proposals do not stand as written. The skeptics' corrections, combined:

1. **Id 19, judged INSTANCE-ONLY, the class-level fix:** Whenever a kept fault is replayed, print one extra line saying that nothing was run, that this is the previous run's answer, and that the same line run again starts anew. Reword the role text, `help/roles.md` and the docstring to match. The finder's staged-tree key cures only index changes and is an optional extra.
2. **Id 13, REJECTED, the corrected fix:** Keep the join, so a call that waited on a fresh mark always prints the answer that run left, whatever `shown` says. For a call that found no fresh mark, store the run's duration, and set `shown` true after the print when the run ended under the 180 s backgrounding limit (PINNED). Leave it false when the run was longer or never printed.
3. **Id 10, REJECTED, the corrected fix:** The same rule with `JOIN_S` as the limit, and the line of step 1 on a longer run's replay. `JOIN_S` is 150 s (PINNED), the stricter of the two limits, so it satisfies both.
4. **Id 5, REJECTED, the corrected fix:** Keep the build, the unit and the pass-file and listed-file hash as taken before the run. Store HEAD and the index tree separately, as read after the run ends, and compare those before replaying a fault. The build and unit part comes with B1's fix.

Do not simply mark an answer shown once printed, and do not add the index tree to the key taken before the run. Both break the join for a call that was moved to the background.

**Left-shift gate:** Three cases in arm 31. A fast hook refusal, then the hook removed with the inputs unchanged, commits on the next call. A joiner of a run that faults prints that fault and starts nothing. A fault whose caller died before printing is replayed once, with the replay line. **Disposition:** all four `new:kept-answer-replayed-as-a-fresh-verdict`.

### M2 — MEDIUM — inherited git variables send the stage and commit to another repository (id 2)

**Where:** `tools/roles/close_pass.py@ca4e46be:231`, and the `git diff` in `derive_kept_answer` at line 166.

**What is wrong:** `main` finds the repository root through a reader that drops every `GIT_` variable.
The run's own git children get the caller's whole environment.
With `GIT_DIR`, `GIT_WORK_TREE` or `GIT_INDEX_FILE` exported, the root is the working directory's repository, while `git add`, `git rm --cached`, `git diff --cached` and `git commit` act on the one the variable names.

**Consequence:** Files and records are validated and written in one repository, and the stage and commit land in another repository or index. The answer is still `committed <sha>`. It needs a shell or hook that exports these variables, which a builder's ordinary shell does not. Arm 31 strips them before it runs, so it cannot see the fault.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Build one child environment without the names the memory-tree kit lists as `GIT_ENV_LEAKS`, keeping identity variables such as `GIT_AUTHOR_*`. Pass it in `run_step` and in `derive_kept_answer`.

**Left-shift gate:** An arm 31 case with `GIT_INDEX_FILE`, then `GIT_DIR`, pointing at a second repository. That repository must be unchanged and the commit must be in the first. **Disposition:** `class:inherited-env-retargets-a-check`.

### M3 — MEDIUM — under `retrofit.widen = "refuse"` no pass that lists a shell file can close (id 4)

**Where:** `tools/roles/close_pass.py@ca4e46be:271`.

**What is wrong:** The program calls `ratchet.py widen` for every listed shell file and tolerates two refusals: the file is at or below its row, or no row measures it.
`run_widen` tests the policy before it measures anything. Under `refuse` it prints a third refusal and exits 2.
So a shell file that shrank or did not change size is reported as a fault.

**Consequence:** The shipped `strict` preset sets this value. An adopter on that preset with an armed shell-role ledger always gets `not committed` for a pass that touches a `.sh` or `.githooks/` file. No fix to the pass clears it, and the role text forbids a commit by hand. The refusal is visible and nothing wrong is written.

**Grade:** medium, the binding grade; the finder said high and the skeptic lowered it for the narrow population and the visible refusal.

**Fix (judged SOUND by the skeptic):** Widen only a file that grew, by measuring it against its ledger row first. Or have `run_widen` measure before it applies the policy refusal, so an ungrown file still answers "at or below". A file that did grow under `refuse` stays a fault.

**Left-shift gate:** An arm case with the policy at `refuse`: a shrunk shell file commits and a grown one is a fault. It needs the armed ledger that M6's fixture brings. **Disposition:** `class:policy-value-with-no-route`.

### M4 — MEDIUM — a path dropped from `files` after a fault is still committed (id 8)

**Where:** `tools/roles/close_pass.py@ca4e46be:252`.

**What is wrong:** A run stages its listed files even when a later step faults.
The state remembers the ledger, the deviations and the widen records, but not which files this command staged.
When the corrected pass file no longer lists a path, nothing unstages it, and the commit takes the whole index.

**Consequence:** A builder that removes `b.py` because it belongs to another unit either sees the same fault again or commits `b.py` under its own `Pass:` trailer. The answer lists the file, but the role text tells the builder to look no further. The docstring's warning covers an index someone else filled, not this command's own residue.

**Grade:** medium, the binding grade.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the class-level fix):** Keep in the state the paths this command staged that were not staged before, and unstage each one the new `files` no longer lists. Also key `widened` by shell file. For each dropped shell file take its widen back before staging: unstage and unlink its uncommitted widen record, and restore its shell-role row to HEAD's. The finder's proposal, a `git reset -q` of each dropped path, cures the cited instance alone and leaves the same residue in `widened`.

**Left-shift gate:** An arm case whose first run lists two files, one a grown shell file, and faults. The second run drops the shell file, and the commit must hold neither it, its widen record nor its raised row. **Disposition:** `new:failed-run-residue-taken-by-its-rerun`.

### M5 — MEDIUM — the kept `committed <sha>` answer outlives the commit (id 9)

**Where:** `tools/roles/close_pass.py@ca4e46be:166`.

**What is wrong:** The kept success is replayed when the pass file is unchanged and the listed files match the recorded sha.
Nothing tests that HEAD still holds that sha.

**Consequence:** After `git reset --soft HEAD~1`, or after the branch moves off the commit with the work tree unchanged, the same line prints `committed <sha>` and exits 0 while nothing is committed. The unit is reported built with its commit off the branch. It needs someone to move HEAD and rerun the same pass file. The skeptic judged this from the code, because its live probe was blocked by the write guard.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** In the exit-0 branch of `derive_kept_answer`, also require `git merge-base --is-ancestor <sha> HEAD` to exit 0, and otherwise start anew.

**Left-shift gate:** An arm 31 case: commit, `git reset --soft HEAD~1`, run the same line, expect a new commit. **Disposition:** `new:kept-answer-replayed-as-a-fresh-verdict`.

### M6 — MEDIUM — no check runs the widen step or the two text checks, and the spec books them as covered (ids 11, 20)

**Where:** `tools/roles/render_agents.py@197fc536:2104` and `tools/roles/render_agents.py@197fc536:2110`.

**What is wrong:** Spec section 7 says arm 31 covers AC1 to AC6.
Its fixture holds no `shell-role` population and no playbook kit, so the widen loop and both check calls never run. No other suite runs `close_pass.py`.
AC1's widened row with its record, and AC3's `pinned-facts` refusal, therefore rest on one observation by hand in a clone.
The arm's docstring admits the gap, and no deviation record declares it.
One regex is already wrong: `RED_LINE_RE` misses the `producer listed` and `producer stale` lines that `positional.py` prints, so such a line is dropped when another red line matches.

**Consequence:** `close_pass.py` reads the printed text of `ratchet.py`, `positional.py` and `writing_practice.py` with typed regexes. A reworded line there can turn a grown shell file or a refused text into a wrong fault or a wrong note. Part of this is softened: the ratchet's own arms pin three of the phrases, and an unmatched red falls back to the last five lines and still faults. The path and key-count parse, the staging of the widen record and `NO_LIST_RE` stay unguarded.

**Grade:** medium, the binding grade of both; the finder of id 11 said high.

**Fix (id 11 REJECTED, the skeptic's corrected fix; id 20's was judged SOUND and is contained in it):** Add a second fixture with the real `ratchet.py`, `positional.py` and `writing_practice.py`, seeded lists and an armed shell-role ledger. Where no playbook kit resolves, skip its cases with a printed line, because the leg ships and the roles kit does not require that kit. Widen `RED_LINE_RE` to `producer(?: stale| listed)?` and include a producer-listed red beside another red. Assert that the commit holds the widened row and its record, and that a `pinned-facts` refusal exits 1 naming the line with HEAD unmoved. Break each matching regex once to see its case fail. Correct the docstring's and spec section 7's coverage to what the arm runs.

**Left-shift gate:** The fixture above is the gate, in `roles render selftest`. **Disposition:** id 11 `class:consumer-armed-against-a-stub-of-its-producer`; id 20 `class:observed-by-claim-no-arm-discharges`.

### M7 — MEDIUM — no test covers a commit that a hook refuses (id 12)

**Where:** `tools/roles/close_pass.py@ca4e46be:197`.

**What is wrong:** The only hook in arm 31's fixture is `sleep 6`, which passes.
The branch after a refused `git commit`, and all of `derive_refusal`, are never run by a check.
`derive_refusal` depends on three literals that gov's `.githooks/pre-commit` prints: `REFUSED`, `its own lines are above` and the `pre-commit: ` prefix.

**Consequence:** A refused commit is a common failure for a builder, and the answer is all it may act on. Rewording the hook or breaking the branch would return an answer that names no fault, with every gate green. The behaviour is right today, and a refused commit would still exit 1.

**Grade:** medium, the binding grade; the finder said high.

**Fix (REJECTED, the skeptic's corrected fix):** Add two cases to arm 31: a pre-commit that prints leg lines and then the `REFUSED` list, and a commit-msg hook that refuses with no list. Assert exit 1, HEAD unmoved and the underlying line in the answer, and see both fail with `derive_refusal` returning an empty string. Put the check that the three literals still occur in `.githooks/pre-commit` in gov's own unshipped `.githooks/pre-commit.test.sh`, or run it only where that file is gov's hook. An adopter's hook may be absent or its own.

**Left-shift gate:** The two arm cases and the literal check above. **Disposition:** `class:refusal-branch-with-no-arm`.

### M8 — MEDIUM — R19 can be unwired, or grade nothing, with every check green (id 14)

**Where:** `tools/roles/check_roles.py@4f4eb9fd:1307`.

**What is wrong:** Arm 78 itself calls `check_closing_command` directly and never runs `check_roles.py` over the broken kit.
Deleting the two lines that wire the rule in leaves every check green.
The function also returns an empty list for an empty population, and the summary line prints no R19 count, unlike R16, R17 and R18.

**Consequence:** The rule that reds when the builder text stops naming the closing command can stop running unseen. A renamed `writes` value, or a role file missing from the parsed set, leaves it grading nothing with no printed sign. It works today.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** In arm 78, run the checker itself over the untold fixture and assert exit 1 with one `: R19 — ` line, as arm 54 does for R17. Return the graded count, print `R19 <n> product role(s)` in the summary, and make zero a defect or an explicit unarmed note.

**Left-shift gate:** The arm 78 change, in `roles adopter self-test`. See it red with the wiring lines cut. **Disposition:** `class:rule-stated-with-no-check-that-fails`.

### M9 — MEDIUM — nothing checks that the rendered builder text names a command that exists (id 15)

**Where:** `tools/roles/roles_lib.py@ebf4958a:3855`.

**What is wrong:** Role bodies now carry a `{{KIT_DIR}}` token that the renderer replaces with the kit's path.
No arm asserts the result.
The render-wiring leg compares the agent file with the same renderer's output, so both sides move together. R19 reads the unrendered source. Spec AC7 has no arm in section 7.

**Consequence:** If the replacement is dropped, or gives a wrong path at an adopter's prefix, a re-render makes every leg green while the builder is handed a command that cannot run. It may not commit by hand, so its pass cannot close. The committed render is right today.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** In the adopter self-test, which already installs the kit at a fixture prefix, assert that the rendered `gov-builder.md` contains `python $KREL/close_pass.py`, that this file exists relative to the fixture root, and that no `{{` token remains.

**Left-shift gate:** That assertion, in `roles adopter self-test`. See it red with the `KIT_DIR_TOKEN` replacement cut. **Disposition:** `class:assertion-between-two-derived-values`.

### M10 — MEDIUM — the record door's help arm skips three kinds, the only ones that reach the `--name` branch (id 16)

**Where:** `tools/memory-tree/check-memory-hygiene.test.sh@a26044d3:3798`.

**What is wrong:** The arm runs the command line that each kind's help prints, but it skips a kind with no `build_records.KINDS` entry.
That drops `log`, `research` and `design-record`.
These are the only generic-door kinds with an empty `id-rule`, so they alone reach the branch that prints `--name <stem> is needed`. Nothing asserts that sentence.

**Consequence:** Spec S2 and `help/record-origin.md` promise a passing command line for every kind the generic door writes. For three of the eight the line is never run, so the branch can break or be deleted with the suite green. The behaviour is right today: the skeptic ran all three printed lines in a scratch repository, and each exited 0 and wrote its record.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Drop the `KINDS` filter. Derive the wanted fields from the row's schema, substitute a `<stem>` that satisfies the row's home, and run the printed line for the three kinds too. Assert the `--name` sentence.

**Left-shift gate:** The widened arm, in `memory-hygiene self-test`. See it red with the `if not row.get("id-rule")` block removed. **Disposition:** `class:observed-by-claim-no-arm-discharges`.

### L1 — LOW — an extensionless shell script outside `.githooks/` grows with no widened row and no note (id 6)

**Where:** `tools/roles/close_pass.py@ca4e46be:254`.

**What is wrong:** The program treats a file as shell when it ends in `.sh` or sits under `.githooks/`.
The ledger's own rule, `sh_hygiene.py#read_shell_sources`, takes `.sh` or any extensionless file with a shell shebang, wherever it sits.

**Consequence:** An adopter that grows `bin/deploy` closes the pass with no widened row and no note. The `portability (shell lines only shrink)` leg then reds at the bar, though the role text promised that the command raises the row. This repository's ledger holds no such path.

**Grade:** low, the binding grade.

**Fix (REJECTED, the skeptic's corrected fix):** Select a listed file when its basename ends in `.sh`, or has no dot and its first line matches a shell shebang. That is the predicate of `sh_hygiene.py#read_shell_sources`, carried inline in the kit. Do not offer every dotless file to `ratchet.py widen`: under a `refuse` policy an edit to `LICENSE` would then block the commit.

**Left-shift gate:** An arm case with a grown extensionless script outside `.githooks/`, on M6's armed fixture. **Disposition:** `class:two-answers-to-one-question`.

### L2 — LOW — no check guards the prompt sentence that exempts the closing command (id 17)

**Where:** `tools/workflows/instructions.toml@db1a1b66:4504`.

**What is wrong:** Spec section 4 adds an exception to `orders.p3`: "your role's closing command is joined by running the same line again".
The unattended-build self-test asserts the neighbouring p4 sentence and nothing of this one.

**Consequence:** If a later edit drops the exception, the prompt again orders the builder to await a notice that never comes inside a Workflow, against its own role text, and no check reds. The shipped wording is right today.

**Grade:** low, the binding grade.

**Fix (judged SOUND by the skeptic):** Add one `has` row beside the p4 needle asserting that the typed prompt carries the exception, and raise the floor by one.

**Left-shift gate:** That row, in the existing leg. **Disposition:** `gate:unattended-build self-test`.

## Fold order

Fold B1 first: M1, M4 and M5 all change what the state file holds or when it answers.
Fold M6's armed fixture before M3, M4 and L1, whose cases need a seeded shell-role ledger.
M7's refusing hook also serves M1's first case.

review-shape kind=diff-review round=1 intensity=full at=synth raw=20 confirmed=19 refuted=0 merged=1 unverified=0 blocker=1 high=2 medium=14 low=2 agents=11 out-tokens=95509 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=3 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/roles/close_pass.py@ca4e46be:276 | high | high | confirmed | Read the whole path. main derives state_path only from the pass file's name (378) and loads it (386). derive_kept_answer returns None once the bytes differ (166), and run_pass takes state['records'] unchecked (223). Line 276 then keeps any earlier ledger path, and line 346 clears only deviations and widened after a commit. The state stores exit, lines, sha, key and pass hash, but no unit, build or root. So a second unit with a rewritten pass.json has write_ledger overwrite and commit unit A's ledger under B's header. After a failed run by A, lines 297-303 git-rm and unlink A's uncommitted deviation records, because HEAD lacks them. The role text gives no unique name ('The pass file, in your scratch folder'), and help/roles.md:706 says running the line again is always safe. Arm 31 uses one unit only, so it cannot see this. Graded high, not blocker: it needs a reused pass file name, and a committed ledger can be recovered from history. The fix resets state on another subject and stops reuse of a committed ledger. It keeps the fault-then-rerun case that arm 31 exercises. | sound | record-address-trusted-over-its-file-name | class:record-address-trusted-over-its-file-name |
| 2 | security | tools/roles/close_pass.py@ca4e46be:231 | medium | medium | confirmed | Line 231 passes {**os.environ, ...} to every child, and the git diff at 166 passes no env, so both inherit GIT_DIR, GIT_WORK_TREE and GIT_INDEX_FILE. root comes from run_slot_reader, whose environment drops every GIT_ name (tools/roles/roles_lib.py@ebf4958a:3221). The in-process legacy_ledger._run_git also drops GIT_DIR and GIT_WORK_TREE. With such a variable exported, validation and record writes use the cwd repository, while add, diff --cached, commit and rev-parse HEAD use the redirected repository or index. Arm 31 strips GIT_* first (tools/roles/render_agents.py@197fc536:2120), so it cannot see it. The path is unusual, since a builder's ordinary shell exports none of these, so medium. Dropping the GIT_ENV_LEAKS names in run_step and derive_kept_answer covers every git spawn that acts in this file. git commit sets its own hook variables afresh, so the hooks are unaffected. | sound | - | class:inherited-env-retargets-a-check |
| 3 | correctness | tools/roles/close_pass.py@ca4e46be:276 | high | - | refuted | duplicate of id=1: the same line 276, the same unbound state file and the same overwritten ledger of another unit. The claim itself is true. Its fix, storing build and unit and dropping the ledger path after a commit when the pass file hash changed, also cures the defect. | sound | - | - |
| 4 | correctness | tools/roles/close_pass.py@ca4e46be:271 | high | medium | confirmed | In ratchet.py run_widen, the read_widen_policy(root) == 'refuse' branch prints 'retrofit.widen is refuse, so no widen record and no widened row is written' and returns 2 before measure_widened_rows runs. The 'at or below its row's' text comes only from that later measurement. tools/roles/close_pass.py@ca4e46be:271 tolerates only that text and 'measures no row for', and line 264 calls widen for every listed .sh or .githooks file without first testing for growth. So an ungrown or shrunk shell file is a fault and the commit is skipped. tools/policy/presets.toml@88913881:776 sets refuse in a shipped preset, and tools/gate-lint/kit.toml@1c3ec4c1:523 ships the shell-role population. It is reached only where an adopter has both that preset and an armed shell-role ledger, since an unseeded home skips the step. The effect is a visible refusal to commit, not a wrong result, so medium. Either form of the fix lets an ungrown file pass and keeps a grown file under refuse as a fault. | sound | - | class:policy-value-with-no-route |
| 5 | correctness | tools/roles/close_pass.py@ca4e46be:169 | medium | medium | confirmed | Established by reading; I ran nothing. Lines 417-419 store the answer with `shown: False`, and line 424 then prints it to the running caller without setting `shown`. On the next identical call, line 169 finds `not shown` and an equal key. The key (lines 112-119) hashes only the pass file and the listed files, so the old faults are printed and nothing runs. A cleared index.lock, a transient hook failure or a fix to an unlisted staged file changes neither input. The role text says 'Fix those and run the same line again', and help/roles.md:707 says it 'starts anew after a fix', so the behaviour contradicts the documented contract. The spec's replay rule exists for a caller that never saw the answer, not for this case. The effect is contained, because a third call runs. A wrong `--build` is caught only where the folder is absent; a wrong but existing one replays too. The fix is unsound because the key is computed at line 408, before the run stages anything. Adding the index tree there makes the key differ after every run that staged something, so a backgrounded caller's rerun would never receive its kept fault and the join breaks. HEAD and the index also do not cover a cleared lock or a transient hook failure, for which the note is the only help. | unsound | - | new:kept-answer-replayed-as-a-fresh-verdict |
| 6 | correctness | tools/roles/close_pass.py@ca4e46be:254 | low | low | confirmed | Line 254 takes `.sh` or `.githooks/`. sh_hygiene.py#read_shell_sources (lines 1363-1367) takes `.sh` or any extensionless file with a shell shebang, and run_shell_role_scan uses that population both for the seed and for the leg. A grown `bin/deploy` in an adopter's repository is therefore neither widened nor noted, and the leg later reports it above its row. The spec's step 2 states the narrower rule, but the role text and help promise to raise the row of a shell file that grew. The bar catches the miss, so the effect is small. The fix is unsound because ratchet.py#run_widen checks the widen policy before it measures. Under a `refuse` policy it exits 2 without 'measures no row for', so offering every dotless file would turn an edit to LICENSE or a Makefile into a fault that blocks the commit. | unsound | - | class:two-answers-to-one-question |
| 7 | seams | tools/roles/close_pass.py@ca4e46be:276 | blocker | blocker | confirmed | Established by reading; I did not reproduce it. The state path is derived from the pass file's path alone (line 378), and main() never compares the unit, build or root with the state read at line 386. After a commit, line 346 clears `deviations` and `widened` but keeps `ledger`. When unit B uses the same path, its pass file differs, so derive_kept_answer returns None and a new run starts with A's state. Line 276 then keeps A's ledger path, line 278 overwrites that file with B's text, and it is staged and committed under B with the answer `committed`. The unit is never checked against the ledger path. If B has no `acceptance`, A's path is only dropped from the state, so the overwrite needs both units to write a ledger. The role text and help/roles.md name only 'the pass file, in your scratch folder' with no per-unit name, and the scratch folder is shared across a session's sub-agents, so a multi-unit build reaches this. A dead run's uncommitted deviation records would also be unstaged and unlinked by lines 297-303. Arm 31 uses one unit only, so nothing catches it. The proposed identity check cures both paths. | sound | - | class:content-key-omits-a-supplied-input |
| 8 | seams | tools/roles/close_pass.py@ca4e46be:252 | medium | medium | confirmed | Line 252 stages the held files even when a later step faults. The state (line 223) records only `ledger`, `deviations` and `widened`, and the cleanup at lines 297-306 covers records only. No step unstages a path that the corrected `files` no longer lists, and line 339 commits the whole index. The dropped path is therefore re-graded at line 314 or committed under this unit's `Pass:` trailer. The docstring's 'the index held nothing else' caveat concerns content already in the index, not this command's own residue, and the program does undo its own stale records. The answer lists the committed files, but the role text tells the builder to return with no further look, so the effect is contained rather than prevented. The fix cures `files` but leaves the same residue in `widened`. When the dropped path is a shell file, its widen record and raised ledger row stay in `records["widened"]`, and line 307 stages them again. | instance | - | new:failed-run-residue-taken-by-its-rerun |
| 9 | seams | tools/roles/close_pass.py@ca4e46be:166 | medium | medium | confirmed | derive_kept_answer's exit-0 branch checks only the pass-file hash and `git diff --quiet <sha> -- files`. That compares the work tree with the sha's tree and never consults HEAD. After `git reset --soft HEAD~1` the object still exists and the work tree still matches, so the old `committed <sha>` prints with exit 0 and run_pass never runs. I judged this from the code; a live probe was blocked by the write guard. gov-builder.agent.md calls that line the whole answer and says to look no further. It needs someone to move HEAD off the commit and rerun the same pass file, and the missing commit then shows on the branch, so the effect is contained. The ancestor check cures the branch: a fresh run finds the still-staged files and commits, and state['records']['ledger'] is reused. | sound | - | new:kept-answer-replayed-as-a-fresh-verdict |
| 10 | seams | tools/roles/close_pass.py@ca4e46be:418 | medium | medium | confirmed | main() saves the answer with `shown: False` and prints it without marking it shown. The next identical call reaches `not held['shown'] and held['key'] == derive_input_key(...)`. That key hashes only the pass file and the listed files, so a fix made elsewhere (a conf value, a seeded list, a stale rendered artifact, index.lock) replays the old fault. A third call is needed to run anew. Spec S4 intends a replay only for an answer the caller has not seen, and help/roles.md says a rerun starts anew after a fix. The cost is one false failure and one wasted call. The primary fix is unsound: a call moved to the background also prints at its end, into output its caller is told not to read. Marking that answer shown makes the join after a fault start a whole new run instead of printing the answer, which breaks S4. | unsound | - | new:kept-answer-replayed-as-a-fresh-verdict |
| 11 | verification | tools/roles/render_agents.py@197fc536:2104 | high | medium | confirmed | The arm's fixture copies only the roles and memory-tree kits and asserts exactly two notes, for no shell-role population and no playbook kit. The widen loop body and both check calls therefore never execute, and a grep of tools and .githooks finds no other test that runs close_pass.py. Spec section 7 books the arm as covering AC1 to AC6. RED_LINE_RE does return None on both `producer listed` and `producer stale` lines, which check_producers emits as reds, so such a line is dropped when another red line matches. It is medium, not high: the docstring itself says a widened row and the playbook checks are not checked, and the acceptance ledger records AC1 and AC3 observed by hand in a clone. What remains is an unguarded regression risk. The fix is unsound as written: kit.toml does not list the playbook kit in `requires`, and this self-test leg ships, so an arm that must copy that kit fails in an adopter without it. It also leaves the RED_LINE_RE miss it names unrepaired. | unsound | consumer-armed-against-a-stub-of-its-producer | class:consumer-armed-against-a-stub-of-its-producer |
| 12 | verification | tools/roles/close_pass.py@ca4e46be:197 | high | medium | confirmed | The only hook the arm writes is `sleep 6`, which exits 0. The exit-1 case is a missing path, which faults before the commit. So the `if rc:` branch after `git commit` and all of derive_refusal run in no test. derive_refusal keys on `REFUSED`, `its own lines are above` and a leading `pre-commit: `, all printed by .githooks/pre-commit, and grep finds the second literal in no file but those two. It is medium: the behaviour is right today, a refused commit still exits 1 with `not committed`, and a missed literal falls back to refusing lines or the tail. Only the usefulness of the answer would drift. The fix is unsound as written: the self-test leg ships to adopters, whose .githooks/pre-commit may be absent or their own, so an unconditional assertion on its literals would fail there. | unsound | - | class:refusal-branch-with-no-arm |
| 13 | verification | tools/roles/close_pass.py@ca4e46be:169 | medium | medium | confirmed | main() stores the answer with shown False (lines 417-418), prints it at 424 and never marks it shown. The next call with an unchanged pass file and unchanged listed files therefore takes line 169 and replays the old fault. I re-ran derive_kept_answer with exit 1, shown False and an equal key, and it returned [1, ['not committed', '- old']]. The input key covers only the pass file and the listed files, so a fix to the index, a hook, a config or an unlisted list file is invisible to it. help/roles.md:706 promises only 'an answer you have not seen'. In arm 31 the only fault case is followed by write_pass, which changes the key, so the branch is never reached. The effect is contained: the replay happens once and the third call runs anew. The proposed fix is unsound. In its first alternative, a backgrounded run prints successfully into output the agent never reads, so its answer would be marked shown. A joiner waiting on the mark would then get None from derive_kept_answer and start a whole new run, which breaks the join for every faulted run. In its second alternative, HEAD and the index tree miss a repaired hook, config, lock or unlisted work-tree file, so the fixture-hook arm it proposes would still replay. | unsound | - | new:kept-answer-replayed-as-a-fresh-verdict |
| 14 | verification | tools/roles/check_roles.py@4f4eb9fd:1307 | medium | medium | confirmed | R19 is wired only at tools/roles/check_roles.py@4f4eb9fd:1307-1308. Arm 78 (tools/roles/adopt-roles.test.sh@552cc079:6568-6599) imports check_closing_command and calls it directly, and a grep finds no other test that names R19, so deleting the two wiring lines leaves every check green. check_closing_command(kit, {}) returned [] when I ran it. The summary carries r16, r17 and r18 segments and none for R19, so an empty population is silent. The rule works today, so the effect is a gap in its guard. The fix runs the checker itself over the broken fixture and prints the graded count, which covers both the wiring and the empty population. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 15 | verification | tools/roles/roles_lib.py@ebf4958a:3855 | medium | medium | confirmed | The substitution is at tools/roles/roles_lib.py@ebf4958a:3855. A grep of adopt-roles.test.sh and render_agents.py finds no assertion on a rendered KIT_DIR path: close_pass appears only in arm 31, which runs the program, and arm 78, which reads the unrendered source. The surviving-token check at tools/roles/adopt-roles.sh@5d6511b1:347 is on the Skill render path, and arm 3 plants its token in SKILL.template.md. read_role_parts vets tokens before substituting and does not look at the result. The agent --check compares against the same renderer, and spec section 7 lists arms for AC1 to AC6, AC8 and AC9 but none for AC7. The committed render is right today (python tools/roles/close_pass.py), so this is a missing check and not a live fault. The proposed assertion on the rendered builder at the fixture prefix, with the file's existence and no surviving token, exercises the one shared substitution that every route uses. | sound | - | class:assertion-between-two-derived-values |
| 16 | verification | tools/memory-tree/check-memory-hygiene.test.sh@a26044d3:3798 | medium | medium | confirmed | The arm skips a row when its kind is not in build_records.KINDS. My probe over read_record_kinds shows log, research and design-record as generic-door kinds with id-rule '' and no KINDS entry, and they are the only such kinds that reach the `if not row.get("id-rule")` branch of render_kind_help. planted-ask has an id-rule. No assertion in the suite names the '--name <stem> is needed' sentence, so the branch can be cut with the suite green. In a scratch repository I ran the printed line for all three with a suitable stem, and each exited 0 and wrote its record, so the behaviour is right and only the check is missing. The fix is workable: with the KINDS filter dropped, the planted-ask line that joins the loop also ran and wrote. | sound | - | class:observed-by-claim-no-arm-discharges |
| 17 | verification | tools/workflows/instructions.toml@db1a1b66:4504 | low | low | confirmed | Grep over tools/ finds the exception text only in tools/workflows/instructions.toml@db1a1b66:4504 and its render in unattended-unit.js. FF2 AC2 (tools/workflows/unattended-build.test.sh@bc560b5b:3602-3608) asserts the deviation keys, the absent record door and the p4 sentence, and nothing from p3's exception. Spec section 4 orders that exception by name, so an edit to the source plus a re-render drops it with no red. The effect is a test gap only; the shipped wording is right today. One `has` row on the same typed prompt cures it. | sound | - | gate:unattended-build self-test |
| 18 | intent | tools/roles/close_pass.py@ca4e46be:276 | high | high | confirmed | state_path derives from the pass file's path alone (line 378), and the state holds no build or unit. After a commit, line 346 clears deviations and widened but keeps records['ledger']. A later run with new pass file content at the same path misses the kept answer, because the hash differs. Line 276 then reuses the old path, whichever unit or build is passed, and write_ledger overwrites the committed ledger with the new unit's text. The role text says only `The pass file, in your scratch folder` and asks for no unique name, so two builders of one session can share a path. Spec act 3 allows the rewrite only for `a rerun of this pass file`. The earlier text survives in git history, and the path needs a reused name, hence high and not blocker. Keying the state by build and unit, and dropping the ledger path after a commit unless the pass file's hash is unchanged, cures both the cross-unit and the fix-pass case. | sound | content-key-omits-a-supplied-input | class:content-key-omits-a-supplied-input |
| 19 | intent | tools/roles/close_pass.py@ca4e46be:418 | medium | medium | confirmed | Line 417 saves every fault with shown False, including one the same process prints at line 424. derive_kept_answer (line 169) replays it once while the pass file and listed files hash the same. The two checks grade the whole index (lines 309-328) and hooks can refuse over unlisted state, so a real fix outside `files` leaves the key unchanged and the next call prints the old `not committed` without running. Spec section 4 words the rule as `no later call has printed`, but S4 and help/roles.md:706 promise a print of an answer not yet seen and a new start after a fix, and nothing in the output says the answer is a replay. A third call runs, so the effect is contained. The staged-tree key covers only index changes: it misses an unstaged edit of an unlisted file, which is likely because the role forbids `git add`, and it misses a repaired hook, config or charter. The finding's alternative, the printed line, covers those too. | instance | - | new:kept-answer-replayed-as-a-fresh-verdict |
| 20 | intent | tools/roles/render_agents.py@197fc536:2110 | medium | medium | confirmed | The docstring of check_close_pass_arm says it does not check a widened row or the playbook kit's checks, and the fixture copies only the roles and memory-tree kits with no shell-role population, asserting two notes instead. Spec section 7 states that the arm covers AC1 to AC6, while AC1 requires the widened row and its record and AC3 the pinned-facts refusal. None of the unit's five deviation records declares the gap, and the only other close_pass arm, 78, tests R19. The acceptance ledger holds one manual observation of each. Part of the impact is softened: ratchet.py's own arms pin the prefixes `widened ·`, `at or below its row's` and `measures no row for`, and an unmatched red line falls back to the last five lines and still faults. The path and `N keys` parse, the staging of the widen record and NO_LIST_RE stay unguarded. | sound | - | class:observed-by-claim-no-arm-discharges |
