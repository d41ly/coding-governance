**Serves:** diff-review TOOL-dTwinnedHeads-1
**Caused-by:** TOOL-dTwinnedHeads-1

# dTwinnedHeads: Tier-2 diff review of the cumulative diff landing on main, round 1

Tier-2 · 2026-12-24 · adversarial fan: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds one unit, TOOL-dTwinnedHeads-1, and the build's records commits. The unit adds rule R18 to `tools/roles/check_roles.py`, the script of the `roles catalogue` leg. R18 compares the sub-heads of the kickoff kit's brief skeleton with the brief keys a role can be handed. Every line ref in the items is pinned to its blob at the reviewed sha `9b8a6bd1`.

**Reviewed range:** `ab31937ab6436d42534aca1afa5e553ac4f06638...9b8a6bd1787b05e4d4f3d576f27af583d48736cf`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. Nine confirmed findings make three items, all MEDIUM. On the shipped tree R18 grades correctly, and none of the three items lets a wrong state pass today. M1 is a time limit that does not limit the time on Windows. M2 is a defect message whose two remedies cannot be followed. M3 is an acceptance criterion that claims more test coverage than the test has.

Neither `specs` nor `context` was supplied, so the lenses had only the range's commit messages for intent.

This synthesis ran no gate and no probe. The timings and printed lines below come from the finders' and skeptics' own probes.

## Review shape

Intensity full, raw 10, confirmed 9, refuted 1, merged 0, unverified 0 (0 uncertain), precision 0.90.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 3 items, 0 BLOCKER, 0 HIGH, 3 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 9 findings, 0 blocker, 0 high, 6 medium (ids 1, 2, 4, 6, 7, 9), 3 low (ids 3, 5, 10).
The tallies differ because M1 holds three findings on one defect and M2 holds five.
Every finding keeps its binding grade. M2 takes the highest grade among its five findings.
Refuted finding 8 concerns a repository that tracks two kickoff checkers. No confirmed finding describes that defect, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 1 judged UNSOUND, 5 judged INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: neither `specs` nor `context` was supplied, so the lenses had only the range's commit messages.
- Checklist: 33 items acquired by the harness from `--for-diff ab31937ab6436d42534aca1afa5e553ac4f06638..9b8a6bd1787b05e4d4f3d576f27af583d48736cf`, each assigned to exactly one of 5 lenses: security 7, correctness 7, seams 7, verification 6, intent 6.
- By design: none supplied — no caller byDesign and a block of 0.
- Refuted findings shown: 1. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 33 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding, so this run is complete.

## Items

### M1 (MEDIUM, findings 2, 4 and 6): on Windows, R18's 30-second limit on the kickoff checker does not end the wait

**Where:**

- `tools/roles/check_roles.py@49e92df1:1332`: R18 runs the checker through `subprocess.run` with `capture_output=True` and `timeout=handoff.CHECKER_BOUND_S`.
- `tools/roles/render_agents.py@aa7fcb85:1342`: the `hang` case of arm 28, the self-test for R18.
- `tools/roles/handoff.py@ac78154f:828` and `tools/roles/handoff.py@ac78154f:1471`: two older calls of the same shape, which predate this diff.

**What is wrong:** On Windows, `handoff.resolve_bash()` returned Git's `bin/bash.exe`, a launcher that runs the real bash as a child process. When the timeout expires, Python kills only the launcher. It then waits, with no limit, for the output pipes that the surviving child still holds open. The timeout error is therefore raised only once the child ends by itself. With a 1-second limit, a checker that slept 9 seconds held `check_brief_heads` for 9.1 seconds. (PINNED, the skeptics' probes of 2026-12-24.)

The `hang` case cannot show this. Its fixture sleeps 3 seconds and then ends by itself, and the case checks only the message, never the elapsed time. (PINNED, the fixture as reviewed.)

**Consequence:** If the kickoff checker ever hangs, `check_roles.py` hangs with it until the leg's own 120-second ceiling. The promised `did not answer` line never prints. The findings of R1 to R17 are lost too, because all output comes after the rules return. The effect is contained: the leg still goes red at its ceiling, so the diagnosis is lost and not the verdict. Today `--brief-skeleton` prints and exits at once, so only a future broken checker would hang.

**Fix:** The three skeptics' fixes describe one change. The fullest form is the skeptic's correction to finding 4:

1. Add one bounded checker runner in `tools/roles/handoff.py`. It starts the checker with `Popen`, with stdin closed and in its own session on POSIX. It sends stdout to a temporary file and stderr to a file or `DEVNULL`, never to a pipe.
2. It waits `CHECKER_BOUND_S`, read at call time. On timeout it calls an inline, byte-identical copy of `run_tree_kill`, registered in the parity table of `tools/lib/resolve-python.test.sh`, and then raises `TimeoutExpired`. Otherwise it reads the file back as UTF-8 with `errors="replace"`.
3. Use it at all three calls: R18's, the `--card --path` run and the `--task-skeleton` run.
4. Give arm 28 two hang cases, `exec sleep 20` and the forking `sleep 20; :`, each with the limit at 1 second. Assert that each call returns well under 20 seconds. See both red against the current code first. (PINNED, the values proposed here.)

How each finding's fix was judged:

- **Finding 4:** the finder's proposal was REJECTED, and the steps above are the skeptic's corrected fix. Ending the process tree while keeping pipes is not enough: that form still took 9.2 seconds on a checker that forks. Output to a file plus the tree kill returned in about 2 seconds for both shapes. (PINNED, the skeptics' probes of 2026-12-24.)
- **Finding 2:** judged INSTANCE-ONLY. The class-level fix is the shared runner used at all three calls. The finder's proposal, a tree kill or a temporary file at R18's call plus an elapsed-time assertion, cures that call alone.
- **Finding 6:** judged INSTANCE-ONLY, with the same class-level fix. The finder's proposal likewise cures R18's call alone.

**Left-shift gate suggestion:** Hold the two elapsed-time cases in the `roles render selftest` leg. For the class, add a source check that refuses `subprocess.run` with both `capture_output=True` and `timeout=` where the command is a bash, with a shrink-only list of today's sites. The project already records this class in `memory/gotchas/bounded-through-a-pipe-is-unbounded.md`. That record is tagged for bash and was not among the slugs handed to this run. It should also name the Python form.

### M2 (MEDIUM, findings 1, 3, 5, 7 and 10): for a `### Prompt` sub-head, R18 prints two remedies and neither clears the red

**Where:**

- `tools/roles/check_roles.py@49e92df1:1353`: the clause `head.lower() == "prompt"` and the message below it.
- `tools/roles/check_roles.py@49e92df1:1367`: the check that refuses a declaration of a key the family holds.
- `help/roles.md@3f4b7e4b:697`: the help entry that offers the same two remedies.

**What is wrong:** The `prompt` key is read from the skeleton's `## The prompt` section. R18 therefore rightly refuses a `### Prompt` sub-head under `## The brief`, since no role would be handed it. The message then gives two ways out:

- **Add its key to `READ_FAMILIES`.** That list already holds `prompt`, and line 1353 refuses the sub-head anyway.
- **Declare it in `UNHANDED_BRIEF_HEADS`.** Line 1367 then refuses the declaration, saying that roles are handed the sub-head. That is untrue.

Renaming or removing the sub-head does clear the red, and the message never says so. No case of arm 28 inserts this sub-head, so the clause could be deleted without a test failing.

**Consequence:** Someone who adds a sub-head of that name moves from one red to another, and the two messages contradict each other. The effect is contained. R18 is right to go red, only its advice is wrong, and the skeleton has no such sub-head today.

**Fix:**

1. Give a sub-head whose lower-cased name is `prompt` its own message: the `prompt` key is read from `## The prompt`, so rename or remove this sub-head. Print it whether or not `Prompt` is declared, and never offer `add its key to READ_FAMILIES` for it.
2. Give the check at line 1367 its own text for `prompt`: remove the declaration. It must not claim that roles are handed the sub-head.
3. State this exception beside the two remedies in `help/roles.md` and `tools/roles/README.md`.
4. Add a `prompt-head` case to arm 28 that inserts `### Prompt` before `### Reuse` and expects one line on the checker. Add a second case with `Prompt` declared. Assert both texts, and assert that the `add its key` remedy is absent. See the first case red with the `prompt` clause removed.

How each finding's fix was judged:

- **Findings 3, 5 and 7:** judged SOUND. Each asks for the separate message and the new case. Finding 5 adds that a declaration must not clear the sub-head. Finding 7 adds that AC3's pinned count moves with the new case.
- **Finding 10:** judged INSTANCE-ONLY. Steps 1 to 4 follow the skeptic's class-level fix. The finder's proposal, a separate message or an exemption at line 1367, cures the cited instance alone.
- **Finding 1:** judged INSTANCE-ONLY. The skeptic's class-level fix also gives the sub-head its own message and drops the false remedy. It differs on one point: line 1367 exempts `prompt`, so a declaration with a reason clears the red. The finder's proposal, that exemption or a rename message plus two cases, cures the cited instance alone.

The fixes for findings 1 and 10 disagree on whether a declaration may clear the sub-head. The steps above say it may not, which is also what finding 5's fix asks. Either choice ends the contradiction, provided the message matches it.

**Left-shift gate suggestion:** Hold the new cases in the `roles render selftest` leg. For the class, ask in the checklist entry `remedy-offered-before-the-check-that-refuses-it` that each remedy a message names be applied in a test, and that the test then expect no defect.

### M3 (MEDIUM, finding 9): the spec says every branch of R18 has a test case, and at least three have none

**Where:**

- `memory/builds/dTwinnedHeads/spec/2026-12-24-spec-TOOL-dTwinnedHeads-1.md@170e2744:292`: AC3's red condition.
- `tools/roles/render_agents.py@aa7fcb85:1323`: arm 28's table of fifteen cases.

**What is wrong:** AC3 says its test goes red when `any one branch of R18 is removed, since each branch has a case that expects its line`. Three parts of the rule have no such case:

- **The `prompt` clause** at `tools/roles/check_roles.py@49e92df1:1353`. The spec's outcome table and case table omit it as well.
- **The `in_brief` guard**, which ignores `### ` lines outside `## The brief`. The real skeleton prints none there, so removing the guard changes no case.
- **The `OSError` half** of the check for a checker that did not answer. The `hang` case reaches only the timeout half.

The build's own records admit the first gap. The seen-red record says `No case holds it`, and the acceptance ledger says `No arm holds it`. The unit is still closed with AC3 evidenced, and neither deviation record covers the clause.

**Consequence:** The shipped rule works today. If the `prompt` clause were removed, the arm would still print `15 []`, and a `### Prompt` sub-head would then be dropped from every handoff unnoticed. That is the failure this unit exists to stop.

**Fix (finder's proposal judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Add a case for every branch without one, and see each go red with its branch removed.

1. `prompt-head`: insert `### Prompt` before `### Reuse`. Expect one line on the checker naming `### Prompt`. This is the same case as M2's, so add it once.
2. `outside`: insert a `### Stray` line under `## Drawn from the session`. Expect no R18 line and the clean summary.
3. `no-start`: bind `resolve_bash` to a path that does not exist. Expect one line on the checker saying the verb did not answer, and the summary `R18 graded nothing`.
4. Update the spec's outcome table, its case table and AC3's count to match. The cases M1 and M2 add move the same count, so set it once to the final number.

The finder's proposal, the `prompt-head` case with the count moved to sixteen, cures the `prompt` clause alone.

**Left-shift gate suggestion:** Hold the cases in the `roles render selftest` leg. For the class, `observed-by-claim-no-arm-discharges` should ask that a branch cut which fails no case block the claim that every branch is covered. The build either adds the case or narrows the criterion before the unit closes.

review-shape kind=diff-review round=1 intensity=full at=synth raw=10 confirmed=9 refuted=1 merged=0 unverified=0 blocker=0 high=0 medium=6 low=3 agents=11 out-tokens=50484 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/roles/check_roles.py@49e92df1:1353 | medium | medium | confirmed | Reproduced in process against the shipped tree. With `### Prompt` inserted under `## The brief`, check_brief_heads returned one defect: handed to no role, add its key to READ_FAMILIES or declare it. The key is already in READ_FAMILIES. With `Prompt` also declared, it returned one defect saying READ_FAMILIES holds the key, 'so roles are handed it'. Line 1353 excludes `prompt` from the known keys and line 1367 does not, so neither printed remedy clears the leg. None of the 15 cases in check_brief_heads_arm inserts such a sub-head, and the build's seen-red record says cutting that clause failed nothing. The function is new in this diff. The effect is contained: it fails closed, for one hypothetical sub-head name. On the fix: the line 1367 change makes the declare remedy work and leaves a stale declaration to the `not in written` branch. The undeclared message still offers `add its key to READ_FAMILIES`, which cannot be followed for `prompt`, so half of the false remedy stands. | instance | - | class:remedy-offered-before-the-check-that-refuses-it |
| 2 | correctness | tools/roles/check_roles.py@49e92df1:1332 | medium | medium | confirmed | Reproduced. resolve_bash() returned C:/Program Files/Git/bin/bash.exe. I ran check_brief_heads with its subprocess call redirected to `exec sleep 8` and timeout=1: it reported 'timed out after 1 seconds', but the call returned only after 10.1 s in total, so it waited for the sleep to end. The same launcher with output sent to a temporary file and a 5 s sleep returned at 1.03 s, which isolates the captured pipe as the cause. A checker that never ends would therefore keep R18 from printing its `did not answer` line. The `hang` case uses `exec sleep 3` and asserts only the text, so it cannot see this. The call at line 1332 is new in this diff. The effect is contained: it needs a hanging checker, and it delays or hides a red rather than passing. On the fix: the temporary-file form cures this call, and the elapsed-time assertion would hold it. The same bash-plus-checker call with capture_output and CHECKER_BOUND_S remains at tools/roles/handoff.py@ac78154f:830 and :1472, the pattern this call was copied from. | instance | - | new:bounded-through-a-pipe-is-unbounded |
| 3 | correctness | tools/roles/check_roles.py@49e92df1:1354 | low | low | confirmed | I called check_brief_heads with the real skeleton plus a `### Prompt` sub-head under `## The brief`. It printed one R18 line: 'add its key to READ_FAMILIES ... or declare it with its reason in UNHANDED_BRIEF_HEADS'. `prompt` is already a key (tools/roles/roles_lib.py@7144115a:50), and line 1353 refuses that head whatever the keys hold. With `Prompt` declared, the call printed 'UNHANDED_BRIEF_HEADS declares `Prompt`, which READ_FAMILIES holds as a brief key' (lines 1367-1369). So neither remedy clears the red, and the one that does, renaming or removing the sub-head, is never named. The seen-red record says no case holds this clause. The diff introduced it. The rule still goes red correctly and only its advice is wrong, on an unlikely input, so it is low. The fix is sound: `prompt` is the only key read from another section, so it is the only head the clause traps, and the staged case would yield exactly one checker line. | sound | remedy-offered-before-the-check-that-refuses-it | class:remedy-offered-before-the-check-that-refuses-it |
| 4 | seams | tools/roles/check_roles.py@49e92df1:1332 | medium | medium | confirmed | resolve_bash() answered C:/Program Files/Git/bin/bash.exe. With a 1 s timeout, subprocess.run on `exec sleep 8` and on `sleep 8; :` raised TimeoutExpired only after 8.1 s and 8.6 s. The real check_brief_heads, with CHECKER_BOUND_S=1 and a checker holding `exec sleep 9`, returned its 'did not answer' line after 9.1 s. So on Windows the bound only labels a run that ends by itself. A checker that never ends would hold the leg until its 120 s ceiling in gate-legs.json, and the R1 to R17 findings would be lost with it. The `hang` case sleeps 3 s and asserts no elapsed time, so it passes without the bound working. The new call is in this diff. It is medium because the leg still goes red at the ceiling: what is lost is the diagnosis, not the verdict. The fix is unsound because it offers two alternatives as equal and the first fails. Popen with pipes plus run_tree_kill returned in 1.5 s for `exec sleep 9`, but took 9.2 s for `sleep 9; :`, where bash forks a child. The docstring of run_tree_kill.py warns of this: taskkill /T may miss an MSYS descendant, so a caller bounds itself by sending output to a file, never by the kill alone. File output plus the tree kill returned in about 2 s for both shapes. The fix also leaves two calls of the same shape in handoff.py, at lines 828 and 1471, which run the same checker through pipes under the same bound; both predate this diff. | unsound | - | new:bounded-through-a-pipe-is-unbounded |
| 5 | seams | tools/roles/check_roles.py@49e92df1:1353 | low | low | confirmed | Read check_brief_heads at 9b8a6bd1. The clause `(head.lower() not in keys or head.lower() == "prompt") and head.lower() not in declared` fires for `### Prompt`, and its message says to add the key to READ_FAMILIES, whose brief family already holds `prompt`, or to declare it in UNHANDED_BRIEF_HEADS. Declaring it then reaches `if head.lower() in keys`, which reds the declaration. So neither printed remedy clears it, and renaming the sub-head is never named. None of the fifteen plants in check_brief_heads_arm inserts `### Prompt`, and the seen-red record says of the clause `No case holds it`. The code is new in this diff. The verdict stays correctly red and only the advice is wrong, for one unlikely sub-head name, so it is low. The fix gives that name its own message and a case that holds the clause; `prompt` is the only key joined to a section rather than a sub-head, so no other instance remains. | sound | - | class:remedy-offered-before-the-check-that-refuses-it |
| 6 | verification | tools/roles/check_roles.py@49e92df1:1332 | medium | medium | confirmed | Re-ran the probe with C:/Program Files/Git/bin/bash.exe, `exec sleep N`, piped output and timeout=1: TimeoutExpired was raised after 3.2 s for N=3 and 12.2 s for N=12. Git's usr/bin/bash.exe gave 3.4 s and 12.5 s. The bound therefore does not end the wait while a descendant holds the pipes. R18's new subprocess.run at tools/roles/check_roles.py@49e92df1:1332 has this shape (capture_output with timeout), and the `hang` case plants `exec sleep 3` and asserts only the message, never elapsed time, so it passes with an ineffective bound. The effect is contained: `--brief-skeleton` in manifest-check.sh is answered by an early printf and exit, so only a future broken checker would hang. I ran both proposed remedies on Windows: output to a temporary file returned after 1.0 s, and `taskkill /T` with pipes drained after 1.6 s, so the cited call is cured. The fix is graded `instance` because handoff.py runs the same checker through the same bash with capture_output and CHECKER_BOUND_S in two more places, resolve_card_path (line 828) and the `--task-skeleton` label read (line 1471), and both keep the ineffective bound. | instance | - | new:bounded-through-a-pipe-is-unbounded |
| 7 | verification | tools/roles/check_roles.py@49e92df1:1353 | medium | medium | confirmed | I ran check_brief_heads in memory over the real skeleton with `### Prompt` inserted before `### Reuse`. It printed one line on the checker, telling the reader to add the key to READ_FAMILIES (`prompt` is already there) or to declare it in UNHANDED_BRIEF_HEADS. With `Prompt` declared, a different R18 defect appeared: `declares `Prompt`, which READ_FAMILIES holds as a brief key, so roles are handed it`. Neither printed remedy clears the leg, and the second message is false for a sub-head. None of the fifteen plants in check_brief_heads_arm inserts `### Prompt`, and the seen-red record says of this clause that cutting it failed nothing and no case holds it. That contradicts AC3's claim that each branch has a case. The effect is contained: the clause works today, and the skeleton has no such sub-head. The fix holds: with the clause cut, `prompt` is in keys, so the new case would get no line and fail, and renaming the sub-head does clear the red. | sound | - | class:remedy-offered-before-the-check-that-refuses-it |
| 8 | verification | tools/roles/check_roles.py@49e92df1:1319 | medium | - | refuted | The central claim, that no arm asserts the checker resolves in this repository, is false. check_brief_heads_arm (render_agents.py, arm 28) first calls handoff.resolve_kickoff_checker on this repository's root. When that is None, which includes an index naming two files, it records a failure: `no kickoff checker resolves for this repository, so no case ran`. That arm is in the `roles render selftest` leg, which is held for the owner's opt-in, so it is a later signal than the default bar, but it exists. The skip is also not silent or undocumented: the printed note says `no kickoff checker resolves, or the index tracks more than one`, and spec section 4 specifies that the note covers both causes because the resolver answers None for both. The spec's list of what R18 does not check includes anything where the note printed. The state is not present today: git ls-files shows one manifest-check.sh (the other hit is manifest-check.test.sh, which the pathspec does not match), so it needs a hypothetical future commit. What remains true is that help/roles.md and the kit README omit the two-checker cause, which the note itself states. | sound | - | - |
| 9 | intent | tools/roles/render_agents.py@aa7fcb85:1323 | medium | medium | confirmed | Read at source. check_brief_heads has `(head.lower() not in keys or head.lower() == "prompt")`, and none of the 15 plants in check_brief_heads_arm stages a `### Prompt` sub-head, so cutting the clause changes no case. The build's seen-red.md says 'One cut failed nothing ... No case holds it', and the acceptance ledger says 'No arm holds it'. Spec AC3 still says the arm goes red when any one branch of R18 is removed 'since each branch has a case'. The spec's outcome table and case table omit the clause, and deviations 1 and 2 cover only LIVE.md and symbols.json. The shipped rule itself behaves correctly today, since my in-process probe with `### Prompt` printed one R18 line. The effect is therefore an unguarded branch plus a false acceptance claim, which is contained. The fix is sound for the cited clause: the plant yields one line on the checker, and none with the clause cut. It leaves AC3 false for other branches. The `in_brief` guard on `### ` lines has no case, because the real skeleton prints no `### ` outside `## The brief`, so cutting the guard changes nothing. The `OSError` (cannot start) half of the except has no case either. | instance | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 10 | intent | tools/roles/check_roles.py@49e92df1:1353 | low | low | confirmed | Reproduced in process by calling check_brief_heads with `### Prompt` inserted into the skeleton output. It printed 'the brief sub-head `### Prompt` is handed to no role: add its key to READ_FAMILIES ... or declare it with its reason in UNHANDED_BRIEF_HEADS there'. READ_FAMILIES['brief'] already holds `prompt`, so the first remedy does nothing. After declaring `Prompt` with a reason, it printed 'UNHANDED_BRIEF_HEADS declares `Prompt`, which READ_FAMILIES holds as a brief key, so roles are handed it', so the second remedy stays red. The code's own comment says `prompt` is read from its own section, so that second line is also untrue of the sub-head. The diff introduced it. The leg is rightly red and only the guidance is wrong, reached only if someone adds a sub-head of that name. The fix cures the printed line. The first option leaves the untrue 'roles are handed it' line for a declared `Prompt`, and leaves help/roles.md offering the same two remedies for any new sub-head. The second option leaves the useless 'add its key' remedy in the message. | instance | - | class:remedy-offered-before-the-check-that-refuses-it |
