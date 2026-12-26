**Serves:** diff-review PLAY-aStandingOrder-1 PLAY-aStandingOrder-5
**Caused-by:** PLAY-aStandingOrder-1

# aStandingOrder — Tier-2 closing diff review, round 3

*2026-12-26. Subject: the repairs of round 2: records only and no product code. The report, file 6 of the build folder, explains why gov builds stall waiting for the owner, scores six designs on recorded stops, and plans the follow-up build. This round judges whether round 2's repairs hold and whether the redrawn plan of section 5 brought new faults. It is the last round. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: no spec was supplied; `context` was the caller's statement. By design: none supplied. The checklist had 33 items, acquired by the harness from `--for-diff 5c9afe8ed7c2e5d9908f1027ed558e5248dba6de..HEAD`, each assigned to exactly one of 5 lenses: security 7, correctness 7, seams 7, verification 6, intent 6.*

**Range reviewed: `5c9afe8ed7c2e5d9908f1027ed558e5248dba6de...e7a6690859cb2966d8e028c096cdcd55aa9cf602`**

**Round: 3.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER. Three raw findings, all in one item, are HIGH.

The ranking of the six designs stands: no confirmed finding changes it. No confirmed finding disputes the diagnosis.

The plan's one rule, "every build opens as a run", is not what breaks. What breaks is its second half, that attendance only adds pause points:

- The plain `attend` command writes the value `announce`, which adds no pause, while the plan promises that an attended build never lands unasked (H1).
- Both other attended values already hold a landing today, and the report says none is known to (M1).
- The hold that keeps the owner's wish cannot be taken as unit 2 describes it, and any session can end it (M2, M3).

Three stops are still credited to a run that had already landed. The first build then answers 42 of 104 stops, 40%, and not 45 (M7).

Correct units 2, 3 and 4 of section 5 before the follow-up build is specced from them.

This verdict rests on source reading, transcripts, git history and read-only calls of the loop scripts. The review ran no gate and no suite.

## Review shape

Intensity full, raw 21, confirmed 18, refuted 1, merged 2, unverified 0 (0 uncertain), precision 0.95.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 4 | 2 | 1 | 1 | 0 | 0 | 0.75 |
| correctness | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 4 | 3 | 0 | 1 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 6 | 6 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 10 items, 0 BLOCKER, 1 HIGH, 9 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 18 findings, 0 BLOCKER, 3 HIGH, 14 MEDIUM, 1 LOW.
Every finding keeps its binding grade. An item takes the highest grade among its findings, so H1 holds three HIGH and one MEDIUM finding, and M2 two MEDIUM and one LOW.

Run integrity: lenses 5/5 returned, 0 DIED.
Skeptic batches 5/5 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 2 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates.
Fixes on confirmed findings: 12 judged sound, 3 judged UNSOUND, 3 judged INSTANCE-ONLY (they cure the cited instance and leave its class standing), 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 4 RE-GRADED by the skeptic (findings 2, 5 and 6 from high to medium, finding 21 from low to medium).
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.

Twins: none. Refuted finding 4 shares an address with confirmed findings 2, 7, 9, 12, 13 and 14, and describes a different defect from each: how unit 4 checks that a run record is genuine, and which date its cutoff reads. The two merged findings are 3, a duplicate of 5 (M1), and 11, a duplicate of 14 (H1).

## Round 2's repairs, as this round's findings bear on them

| Round 2 item | What this round confirmed |
|---|---|
| H1, unit 5 refusing the repair of a refused opening | the repair is admitted, but a merge of the default branch made on the way is refused: M5 below |
| H2, the run writing its own spec-audit opt-in | the reversal is gone, and so is the route by which an owner's own ask counts: M9 below |
| H3, the attend command refusing every new build | it works only in the run's own checkout: M6 below |
| M4, what an attended value means for a run | not settled for `announce`: H1 below |
| M6 and M7, stops credited to a mechanism that was off | the new class was applied to some rows and not to others: M7 and M8 below |

No finding was confirmed against the other repairs.

## Items

Each address is pinned to the file's blob at the reviewed sha. Three long paths are shortened:

- `REPORT` is `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@9465a0b4`.
- `TURNS` is `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv@09ff7020`. Its line is two more than the row number in its first column.
- `DRIVER` is `tools/unattended/unattended.sh@aac86c6f`.

Terms: a *run record* is the build's `RUN.md`, which the driver's `--preflight` writes when a build opens as an unattended run. An *attend record* is an entry on the ref `refs/gov/attendance`, which says the owner wants to attend a build. It holds one of four values: `unattended`, `announce`, `confirm-steps` or `confirm-acts`. The last two are called the *confirm values* below. An *owner gate* is a line that reads `held` until the owner answers. A *unit* with a number alone is a row of the first build in section 5 of the report. None of those units is built yet, so each "red case" is one the follow-up build must observe. *File N* is the file of that number in the build folder.

### H1 — HIGH — an attended build is promised a pause before landing, and the value `attend` writes adds none (findings 1, 6, 14, 16)

**Where:** the rule at `REPORT:164`, against unit 3 at `REPORT:171` and the Done clause at `REPORT:183`. The value is `tools/loop/loop.toml@36c29bd3:316`. The default is `tools/runtime/lifecycle.py@d37397c7:573`. The gates are placed at `tools/loop/breakpoints.py@5e2c964e:226`.

**What is wrong:** The rule says that `attendance` "keeps the meaning it landed with". Unit 3 says an attended run pauses where its value says, "the landing included". The Done clause says a build the owner attends "never lands unasked".

For `announce` these cannot all hold. Its row adds only `announce` and `ask-live`, no gate is placed for it, and `help/runtime.md@be049e50:964` says "An announcement never holds work". It is also what `lifecycle.py attend <slug>` writes when no `--value` is given, and unit 2 does not say which value its printed command carries. Unit 3's red case, "an attended run lands with no pause", names no value. It is already refused under the two confirm values, and nothing in the plan turns it green under `announce`.

**Consequence:** An owner asks to attend, runs the plain command, and the build merges and pushes to main with no pause. A builder who closes that gap must change what `announce` means, which the rule forbids, in files that unit 3 never names. The bullet at `REPORT:222` says a pause is missing, but neither which value lacks it nor that the rule and the promise conflict.

**Fix:** Pick one option, state it in units 2 and 3, and give one red case per value.

- **Option A, every value keeps its meaning.** Unit 2 always prints `attend <slug> --value confirm-steps`. `REPORT:171` and `REPORT:183` promise a landing pause for the two confirm values only, and say that `announce` lands unasked. Red case: the command unit 2 prints carries no `--value`. The build also runs the exact printed command and then drives the close, which must be held.
- **Option B, `announce` gains a landing gate.** Add a closed interaction such as `confirm-landing` to its row, and rewrite the sentence "keeps the meaning it landed with" to name that change. List `tools/loop/loop.toml`, `tools/loop/loop_lib.py#ATTENDANCE_INTERACTIONS`, `tools/loop/breakpoints.py`, the policy catalogue and `help/runtime.md` in unit 3's Where cell. Red case: a plain `attend <slug>`, then a close that must be held, with the two confirm values as controls that are already green.

How each finding's fix was judged:

- Finding 1: the finder's proposal was REJECTED. The options above carry the skeptic's corrected fix.
- Finding 14: the proposal was judged INSTANCE-ONLY. The skeptic's class-level fix is Option B, with Option A's narrower promise where `announce` stays without a gate. The finder's proposal cures the cited instance alone.
- Findings 6 and 16: judged SOUND.

**Left-shift gate:** `loop breakpoint fixtures`, with one case per attendance value that states whether a landing is held, and `unattended kit gate` for the printed command and the close. The class is `policy-value-with-no-route`.

### M1 — MEDIUM — the report says no attended value pauses before a landing, and two of the three do (findings 5, 10, 17)

**Where:** `REPORT:222`, and the Where cell of unit 3 at `REPORT:171`. The gates are placed at `tools/loop/breakpoints.py@5e2c964e:226`. The close reads them at `DRIVER:16607` through `check_owner_gates` (`DRIVER:16892`), and a phase move reads them at `DRIVER:10681` through `check_phase_gates` (`DRIVER:16906`).

**What is wrong:** The sentence "No attended value is known to pause before a landing today" is false. `confirm-steps` places a held owner gate at the exit of each step, and `confirm-acts` places one before each role item. `--close` fails check 82 while any owner line reads `held`, and it does so before it writes the phase LANDING. Only `announce` holds nothing.

**Consequence:** Unit 3 is told to build "the attended values' pause before a landing" as if nothing existed. A builder may add a second landing gate beside the driver's own, or change two values that work, and miss the one value that has the gap.

**Fix:** State it per value: `confirm-steps` and `confirm-acts` are held at `--close` by `check_owner_gates` until the owner's disposition record, and `announce` places no gate. Name `check_owner_gates` and `derive_breakpoints` in unit 3 as the existing mechanism. Then take H1's choice and make the arms agree with it:

- Under Option A, which the skeptic of finding 10 prefers, build no new gate. Test `--close` refused under both confirm values and admitted under `announce`.
- Under Option B, limit unit 3's landing work to `announce` and expect `--close` refused under all three values.

Finding 17 adds that unit 3 should route a held close to `--handoff --code owner-decision`.

Findings 5 and 17: judged SOUND. Finding 10: the finder's proposal was REJECTED, and the per-value arms above are the skeptic's corrected fix.

**Left-shift gate:** `unattended kit gate`, with one `--close` arm per attendance value. No recorded class names this, so it needs a new one, `plan-rebuilds-what-its-base-has`.

### M2 — MEDIUM — unit 2's hold cannot be taken as described, and nothing ties its end to the attend record (findings 9, 12, 18)

**Where:** unit 2 at `REPORT:170`, and section 6 at `REPORT:231`. The hold is `run_hold` at `DRIVER:11409`, and its release test is `check_hold_condition_met` at `DRIVER:1434`.

**What is wrong, taking the hold:** Unit 2 "renders, commits the folder and preflights", then "holds the new run at once". `run_hold` refuses that.

- It fails check 56 unless `--reaped` names the live keepalive or `--keepalive-unreachable` is given. Only the session can stop that job.
- It fails check 2 on a dirty tree, and preflight has just left `RUN.md` staged and uncommitted.
- It fails check 57 on an unpublished tip where `ANCHOR_SCOPE` is `published`. This repo reads `local`, while adopters of the kit may not.
- It fails check 89 for the code `owner-decision`.

**What is wrong, ending the hold:** `attend` only writes the ref. `check_hold_condition_met` returns 0 for every condition except `after`, so a hold `--until owner` ends on any session's `--resume`, with or without an attend record. An owner hold also owes no restart, so nothing resumes the run once the owner has written the record.

**Consequence:** Section 6 tells the owner that a build asked for in chat "opens held, and waits for that command". Built as written, the opening ends with a live run that is not held. Once held, it can be resumed before the owner has run anything. It then reads as `unattended` and lands itself. `REPORT:222` names only the idle-wake, whose job must already be stopped for the hold to be accepted.

**Fix:** Spell out both ends in unit 2.

- **The sequence:** preflight; commit the staged run record; push the branch where `ANCHOR_SCOPE` is `published`; have the session stop its keepalive job, because the driver cannot; then `--hold --code host-owner-action --until owner --reason <text> --reaped <id>`.
- **The release:** mark the hold as pending an attend request. `--resume` refuses it until an override for that build exists on `refs/gov/attendance`. Say which session resumes the run after that. `unattend` also writes an override, so the owner can still drop the wish.
- **The Where cell:** add `run_hold`, `check_hold_condition_met` and `verb_resume`.
- **The red cases:** a hold taken straight after preflight; `--resume` with no attend record, admitted today; a written record after which nothing resumes the build.

Findings 9 and 12: the proposals were judged INSTANCE-ONLY, and the text above is the skeptics' class-level fix. Finding 9's proposal leaves out the push and who stops the job, and finding 12's leaves out the push, so each cures the cited instance alone. Finding 18: judged SOUND.

**Left-shift gate:** `unattended kit gate`, with an arm that drives the opening through the hold and the resume. The class is `procedure-omits-a-step-its-gate-demands`.

### M3 — MEDIUM — the run can release the owner's pause itself, and the plan does not say so (finding 2)

**Where:** `REPORT:171`, and section 4 at `REPORT:138`. The gap is stated at `tools/loop/breakpoints.py@5e2c964e:78` and `help/loop.md@ba22a5f7:2076`, and lies in `read_newest_dispositions` at `tools/loop/adapt.py@8d4ab0b0:232`.

**What is wrong:** An owner gate stops reading `held` once any disposition record in the build folder names its item. The reader checks the build, the item, the form and the date, and never the writer. The help page says that anyone who can write such a record releases a gate. The hold of unit 2 is as weak, as M2 shows.

**Consequence:** Until now a chat request to attend opened no run, so nothing held a mandate to land. Under the plan the build opens with merge and push authority, and a file the same session can write removes the owner's pause. Section 4 tells the owner that what bounds this authority is "unchanged". The weakness in the code is older. The plan is what makes the owner's wish depend on it.

**Fix (judged SOUND by the skeptic):** In units 2 and 3, require that a gate with cause `attendance`, and a hold opened because the owner asked to attend, is released only by a record written under the owner's proof (`check_terminal_proof`), such as one on a `refs/gov/` ref as `attend` already writes, or by a live answer that the hook records. Name `tools/loop/breakpoints.py` and `unattended.sh#check_hold_condition_met` in the Where cells. Red cases: the run commits its own disposition record for the gate and closes; the run's own session resumes the hold with no attend record. Until that is built, state the gap under "What could go wrong".

**Left-shift gate:** `loop breakpoint fixtures` for the self-written disposition, and `unattended kit gate` for the self-resumed hold. The class is `inputs-inside-the-subjects-reach`.

### M4 — MEDIUM — new work in a build that has already landed escapes both guards (finding 7)

**Where:** unit 4 at `REPORT:172`. The guards that skip a finished run are `check_commit_message` at `DRIVER:20591` and `tools/runtime/stop-guard.js@3d8bf14e:351`.

**What is wrong:** Unit 4 acts only "while a build has none", meaning no run record. A build whose run has landed still holds a `RUN.md`, so it passes for good. That record is finished, so the commit check skips it and the stop guard allows every stop. `--preflight` can rotate a finished record, but no unit says that follow-up work must do so.

**Consequence:** Follow-up units in a landed build are worked with neither guard, which is the state the rule "every build opens as a run" is meant to end. The recorded sample holds two cases. `aSingleRefusal` read 5/5 landed and then got unit 7 (`b5f4a5b6e1`, `613edbcb05`). `aUntrackedPacket` read 1/1 landed and then took two more fixes (`1b9a16352a`, `a9a982688f`).

**Fix (judged SOUND by the skeptic):** Key unit 4 on a run record that is not terminal, with an exemption for commits that only close out the landed run. Have units 2 and 3 re-open a landed build through the same command, using preflight's rotation. Red case: a landed build gets a new spec commit with no new preflight, and it is refused.

**Left-shift gate:** `unattended kit gate`, with that red case. The class is `mechanism-credited-in-a-state-it-skips`, which round 2 named and `PLAY-aStandingOrder-4` already asks to be recorded.

### M5 — MEDIUM — unit 4 refuses a merge of the default branch into a build not yet opened (finding 13)

**Where:** unit 4 at `REPORT:172`, against unit 1 at `REPORT:169`. The hook is `.githooks/commit-msg@d89f854d:137`, which runs `check_commit_message` (`DRIVER:20582`).

**What is wrong:** While a build has no run record, unit 4 refuses a commit that touches any path outside unit 1's definition. The hook also fires on every concluded merge, whose staged set holds every file the default branch gained. `check_commit_message` has no exemption for merges, and unit 4 mentions none. `check_branch_carried` avoids this by listing `HEAD --not` the default branch (`DRIVER:7873`).

**Consequence:** Unit 1 admits only bytes that match a render over the default branch. When that branch moves between a refused opening and its repair, the indexes must be rendered over the new tip, and the usual way is to merge it in. Unit 4 refuses that merge, so an ordinary landing elsewhere can close the repair route again. This is the fault of round 2's H1 in a new place: one unit refuses what another needs. A fresh worktree or a rebase is a way round.

**Fix (judged SOUND by the skeptic):** Say in unit 4 that a merge is graded only on what it changes against the default branch, or that a commit with a `MERGE_HEAD` reachable from the default branch is admitted when its merged-in paths equal that branch's bytes. The push half reads `--not <default>`, as `check_branch_carried` does. Green case through the installed hooks: opening refused, default branch advances, merge, re-render, preflight passes. Red case: the same merge carrying one extra product path is refused.

**Left-shift gate:** `unattended kit gate`, with both cases. The class is `a-merge-of-the-default-branch-read-as-additions`.

### M6 — MEDIUM — the printed attend command still fails from the owner's usual terminal (finding 19)

**Where:** unit 2 at `REPORT:170`. The refusal is `check_build_folder` at `tools/runtime/lifecycle.py@d37397c7:122`, called at line 656 of that blob with the current directory as the repo.

**What is wrong:** Unit 2 says the command "works because the folder now exists". The folder exists only on the run's branch. The command looks for it in the checkout it is run from. Round 2's H3 asked for the command to be printed with the checkout to run it in, and for a red case that runs it verbatim. Neither is in the row.

**Consequence:** An owner who opens a terminal in the main folder still gets "names no build folder under memory/builds/" and exit code 2, for every new build opened in a worktree. The spec's table and the ledger record H3 as repaired. The command does work from the run's own worktree.

**Fix (judged SOUND by the skeptic):** Unit 2 prints the command with the absolute path of the run's worktree. Red case: the printed line, run verbatim from a terminal in another checkout, writes the override.

**Left-shift gate:** `runtime lifecycle fixtures`, with that red case. The class is `printed-command-fails-as-spelled`.

### M7 — MEDIUM — three credited stops came after their build had landed, so the headline scores are too high (finding 8)

**Where:** `TURNS:136`, `TURNS:137` and `TURNS:139`, which are rows 134, 135 and 137. The figures that carry them are in file 7, the designs table of the report, and `memory/builds/aStandingOrder/BACKLOG.md@ceb1c92e`, "scored to answer 45".

**What is wrong:** The three rows are classed `landing` and credited to the opened run, because it "holds the mandate to land". Each waited on follow-up work in a build that had already landed: rows 134 and 137 for `aUntrackedPacket` (`043fb907f9`), row 135 for `aSingleRefusal` (`9480078a67`). Rows 131 and 133 of the same two sessions were moved to `after-landing` for that reason.

**Consequence:** Three stops and 149 minutes are credited to a run that would already have ended, and no unit re-opens it (M4). The order of the designs does not change.

| Design | Stops as reported | Without the three rows |
|---|---|---|
| B | 44, 42% | 41, 39% |
| F, the first build | 45, 43% | 42, 40% |
| F, both builds | 52, 50% | 49, 47% |

**Fix (judged SOUND by the skeptic):** Take one of two ways.

- Move rows 134, 135 and 137 to `after-landing`, rerun file 3, and restate files 7 and 6 and `BACKLOG.md`.
- Or add to units 2 to 4 the rule that follow-up work on a landed build opens a new run, as M4 asks, and state that these three credits depend on it.

**Left-shift gate:** none can check a class given by hand against a transcript. The checklist entry is `mechanism-credited-in-a-state-it-skips`, as for M4.

### M8 — MEDIUM — three stops after a landing are listed as stops inside a run (findings 15, 20)

**Where:** `TURNS:125`, `TURNS:126` and `TURNS:128`, which are rows 123, 124 and 126. The report repeats them at `REPORT:43` and `REPORT:209`.

**What is wrong:** The new class `after-landing` was given to attended sessions only. The three rows belong to the run session `magical-burnell-7d2738`, whose build was on main and marked landed before each of them. Rows 123 and 124 answer the message that says so, and keep `design-question`. Row 126 keeps `landing`, but the message before it asks for the go on another session's landing. Round 2's M6 had already named rows 123 and 124.

**Consequence:** Section 2 counts 6 stops after a landing, attended only, and there are more, under both postures. "What the plan does not fix" lists 2 design questions inside a run and 1 "run's own landing", and none of the three is that. The list would send a follow-up to look for a run that failed to land itself. No design is credited with these rows, so the 43% and 50% do not move on this account. Criterion AC1 of unit 5's spec cannot catch it, since its command only compares file 7 with a rerun over the same hand-given classes.

**Fix (both findings judged SOUND by the skeptics):**

- Reclass rows 123 and 124 as `after-landing`.
- Reclass row 126 too. Finding 20 puts it in `after-landing`, which gives 9 turns and 31.1 h. Finding 15 also allows `other-landing`, which leaves 8 turns. Say which meaning of the class is taken.
- Print file 7 again. Restate the section 2 table and the remainder list at `REPORT:208` to `REPORT:211`.
- Say in unit 5's AC1 that its command proves only that file 7 matches files 2 and 3, and that a reader checks the classes against each session's last message.

If M7's first way is taken as well, its three rows join the same class, so restate the figures once for both.

**Left-shift gate:** none, for the reason given in M7. The checklist entry is `amendment-leaves-its-other-half-standing`.

### M9 — MEDIUM — an owner who asks for a spec audit gets none, and is not told (finding 21)

**Where:** `REPORT:185`, against unit 2 at `REPORT:170`. The rule is in `check_authorization` at `DRIVER:8129`, over `read_audit_ask_record` at `DRIVER:7516`.

**What is wrong:** The plan says a spec audit "counts only when the owner's own request asks for it". Unit 2's command "writes no spec-audit line", with no exception. In a build opened by prompt, the driver admits the README's `spec-audit:` line when the prompt record quotes the owner's ask. With no line there is nothing to admit, and the other sources do not read the opening folder. Dropping round 2's wider reader was deliberate. This is a different loss: the route that works today.

**Consequence:** An owner whose request asks for the audit gets a run that pins none, and nothing says so.

**Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):** Word unit 2 so that the command writes a dated `spec-audit:` line only when both hold: the README it opens declares `authorized-by: prompt`, and the reading of `read_audit_ask_record` matches, which is `SPEC_AUDIT_ASK_RE` over the quoted `## The prompt`. Otherwise it writes none. Where a request in a build opened by slug asks for the audit, the command says that the ask was not taken. Add two cases: a prompt-mode request that asks opens with the audit pinned, and a slug-mode one that asks opens with no line and prints the notice.

**Left-shift gate:** `unattended kit gate`, with those two cases. The class is `restated-rule-drops-its-other-arms`.

review-shape kind=diff-review round=3 intensity=full at=synth raw=21 confirmed=18 refuted=1 merged=2 unverified=0 blocker=0 high=3 medium=14 low=1 agents=11 out-tokens=117097 trigger=- shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=- count=3 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:183 | high | high | confirmed | Report lines 164-165 say each `attendance` value 'keeps the meaning it landed with', while lines 171 and 183 promise a pause at 'the landing included' and 'never lands unasked' for every attended build. I read `lifecycle.py` line 573: `value or ("announce" if verb == "attend" ...)`. loop.toml gives `announce` only `adds = ["announce", "ask-live"]`. `derive_breakpoints` places attendance gates only for `confirm-step-exit` and `confirm-before-act`, and its fixture lists `announce` with just the plan gate. help/runtime.md says an announcement never holds work. So a plain `attend <slug>` holds no landing, and the two sentences cannot both be built. The base text did not have this: there an attended build 'stops where it does today'. The hard-spots note admits a pause is missing but does not say which value lacks it or that the rule conflicts. This will mislead the builder of units 2 and 3. The fix is unsound as worded: its red case (a plain `attend` must be held) cannot pass under its first option, where `announce` still holds nothing. Its second option changes what `announce` means while leaving the 'keeps the meaning' sentence standing. | unsound | policy-value-with-no-route | class:policy-value-with-no-route |
| 2 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:171 | high | medium | confirmed | The mechanism is as claimed. `adapt.py#read_newest_dispositions` filters only on build, malformed, id and Item, never on the writer. The breakpoints.py docstring lists 'whether the disposition record's writer is the owner' under what it does not check, and help/loop.md says anyone who can write a disposition record releases a gate. `check_hold_condition_met` returns 0 for `owner`, and the `--resume` path asks for an owner disposition only on a `park-for-owner` exhaustion row. The code weakness is older, but the redrawn plan makes it carry the owner's wish: at the base a chat request to attend 'opens nothing', and now it opens a run that is held. The report mentions only the idle-wake resuming a hold, not a self-written release. I grade it medium, not high: the session would have to forge the owner's record or resume against its instructions, and half of the hold weakness is already stated under 'What could go wrong'. The fix covers both release paths with an existing proof, `check_terminal_proof`, and requires the gap to be stated until then. | sound | - | class:inputs-inside-the-subjects-reach |
| 3 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:222 | medium | - | refuted | duplicate of id=5. Same line 222, same false sentence, same mechanism (`check_owner_gates` at `--close`, `check_phase_gates` at the phase move) and same correction. The claim itself is true; it is judged under id 5. | sound | - | - |
| 4 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:172 | medium | - | refuted | Pre-existing at the base. At 5c9afe8ed7 the same report's unit 5 already refused the next commit 'while the build has neither a run record nor an attend record', with no word on how a run record is checked. Its unit 1 already admitted 'the new build folder' whole, and it already said 'Unit 5 starts at a cutoff date' without naming the date read. The diff renumbers that unit to 4, drops the attend-record alternative and tightens what an unopened build may commit. It adds neither the RUN.md predicate gap nor the cutoff ambiguity, and makes neither newly reachable. | sound | - | - |
| 5 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:222 | high | medium | confirmed | Line 222, new in this diff, says 'No attended value is known to pause before a landing today'. The code contradicts it for two of the three attended values. `derive_breakpoints` places `held` owner gates at each step exit under `confirm-step-exit`, and its `attendance-values` fixture expects design.exit, build.exit, test.exit and deploy.close. Under `confirm-before-act` it places one before each role item. The driver's close calls `check_owner_gates` at line 16607, before the Definition of Done, and fails 82 on any `held` owner line. `check_phase_gates` also holds a phase move past a held exit. `.unattended.conf` sets LANDER_MODE to in-place, so a run lands through that close. Unit 3's Where cell names no existing mechanism, so a builder may add a second landing gate. I grade it medium: the red case 'an attended run lands with no pause' can still be seen under `announce`, the default of `attend`, so the unit stays buildable and the harm is duplicated work. The fix corrects the false sentence per value and points unit 3 at the existing gate. How `announce` should then behave is id 1's question. | sound | - | new:plan-rebuilds-what-its-base-has |
| 6 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:164 | high | medium | confirmed | Checked at the head. In loop.toml the `announce` row adds only `announce` and `ask-live`. derive_breakpoints places owner gates only for `confirm-step-exit` and `confirm-before-act`, and its docstring says `announce` places none. tools/runtime/lifecycle.py@d37397c7:573 defaults `attend` to `announce`. The report says attendance 'keeps the meaning it landed with', yet unit 3's red case is 'an attended run lands with no pause' and the Done clause says an attended build 'never lands unasked'. Both cannot hold for `announce`, the value the plain attend command writes, and unit 2 names no value. The one-rule text and these clauses are new in this diff. Graded medium, not high: the 'Two hard spots' bullet already tells units 2 and 3 to show the pause, so the gap is partly flagged and the next specs must settle it. | sound | - | class:policy-value-with-no-route |
| 7 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:172 | medium | medium | confirmed | Unit 4's condition is 'While a build has none' (no run record). check_commit_message skips a record whose phase is LANDED or ABORTED, and tools/runtime/stop-guard.js@3d8bf14e:351 allows a stop on a TERMINAL verdict. verb_preflight can rotate a terminal record, but no unit of the plan requires that for follow-up work. Git shows the case is real: aSingleRefusal's session read '5/5 landed', then unit 7 was specced and built (b5f4a5b6e1, 613edbcb05). aUntrackedPacket read '1/1 landed', then took fixes 1b9a16352a and a9a982688f. The report says both guards are off after a landing, but only about questions, not about new work in that folder. That work would escape the rule 'No work without a run record'. The effect is contained because this is a plan, not shipped code. | sound | - | new:mechanism-credited-in-a-state-it-skips |
| 8 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv:136 | medium | medium | confirmed | I read the session transcripts and git. fix-packet's message before row 131 ends 'aUntrackedPacket - 1/1 landed', and fix-commits' before row 127 ends 'aSingleRefusal - 5/5 landed'. Row 134's wait is for the merge of the re-pin follow-up (043fb907f9, 13:54 local, 11 minutes after the turn). Row 137 is the push of the same work. Row 135 precedes the merge of aSingleRefusal-7 (9480078a67). File 3 credits all three to 'the opened run holds the mandate to land', but that run would already be terminal and no unit re-opens it. This diff created the `after-landing` class and moved rows 131 and 133 of the same sessions, so the reclass is incomplete and the restated figures carry it. The arithmetic checks: 64+14+71 = 149 minutes, B 44 to 41, F1 45 to 42 (40%), F2 52 to 49 (47%). The ranking does not change. | sound | - | new:mechanism-credited-in-a-state-it-skips |
| 9 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:170 | low | low | confirmed | run_hold calls `check_clean` with no argument. scan_dirty_paths includes `git diff --cached`, so a RUN.md that preflight staged but nobody committed fails 2. The comment above check_clean says `--hold` passes no exemption. run_hold also refuses 56 without `--reaped` or `--keepalive-unreachable`. Unit 2 reads 'renders, commits the folder and preflights ... holds the new run at once' and names neither the record commit nor the keepalive step. Low, because the driver refuses loudly and the unit's own red case would expose it. | instance | - | class:procedure-omits-a-step-its-gate-demands |
| 10 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:222 | medium | medium | confirmed | The sentence is false at the head. Under `confirm-steps`, breakpoints.py places held owner gates at item.design.exit, item.build.exit, item.test.exit and item.deploy.close. Its `attendance-values` case expects exactly those lines. Under `confirm-acts` it places one before each role item. read_held_gates collects every owner line ending `held` whatever its cause, and check_owner_gates fails 82 on any of them. verb_close calls it before it writes phase LANDING and before it prints the command to land. So both confirm values already stop the run before a landing, and only `announce` does not. The sentence is new in this diff and sends unit 3 to build a pause that exists for two of the three attended values. The next spec would meet the existing gate, so the effect is contained. | unsound | - | new:plan-rebuilds-what-its-base-has |
| 11 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:171 | high | - | refuted | duplicate of id=14. The fact is true: `announce` adds only `announce` and `ask-live` in tools/loop/loop.toml, derive_breakpoints places no gate for it, and write_attendance defaults `attend` to it. But this is the same root defect at the same report line with the same two-way remedy as id=14. That one also covers the red case and the false sentence at line 222. This fix cures the rule and the Where cell, but leaves line 222 and the red case that names no value standing. | instance | - | - |
| 12 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:170 | medium | medium | confirmed | Read in tools/unattended/unattended.sh. run_hold refuses without --reaped or --keepalive-unreachable (fail 56) and then calls check_clean. A first preflight requires a live --keepalive-id (fail 8) and leaves the new RUN.md uncommitted, so 'holds the new run at once' omits the record commit and the reap. On release, check_hold_condition_met returns 0 for `owner`. The HELD row of --resume adds a check only for owner-decision with a spent rework budget, so any resume is admitted with no attend record. An owner hold also owes no restart, and write_attendance only writes the ref. Section 6 says the build 'waits for that command', but nothing joins the two. Line 222 admits only the idle-wake half and names neither function nor a red case. The effect is contained because this is a plan and the hard spot is partly flagged. The fix joins both ends, but its sequence omits the push that run_hold demands under ANCHOR_SCOPE=published (fail 57). This repo reads `local`, while adopters of the kit may not. | instance | - | class:procedure-omits-a-step-its-gate-demands |
| 13 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:172 | medium | medium | confirmed | The hook's header says commit-msg fires on every concluded merge, with MERGE_HEAD present. The unattended --check-commit call runs ahead of the merge-only exit, and check_commit_message has no merge exemption (no MERGE_HEAD anywhere in the driver). Unit 4 refuses any path outside unit 1's definition, which is the build folder plus bytes equal to the renderers' output. Ordinary files that main gained are neither. The gotcha record lists `git diff --cached` during a merge as reading all merged-in files. check_branch_carried avoids this by listing HEAD --not the default branch, and unit 4 does not say so. A fresh worktree or a rebase is a way round, so the effect is contained. The row is new in this diff. Grading a merge only on what differs from the default branch, for both the commit and the push, cures the class, and the extra-path red case keeps it closed. | sound | a-merge-of-the-default-branch-read-as-additions | class:a-merge-of-the-default-branch-read-as-additions |
| 14 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:171 | high | high | confirmed | Verified in source. derive_breakpoints places owner gates released `held` at every step exit for confirm-step-exit, and before every role item for confirm-before-act. check_owner_gates runs early in --close and refuses with fail 82 on any held owner line. I ran `loop_table.py phase --from=VERIFYING --to=LANDING` and it printed `crosses item.test.exit`, which check_phase_gates holds under confirm-steps. So line 222, 'No attended value is known to pause before a landing today', is false, and unit 3's red case is already green for two of the three values. The third value, `announce`, places no gate and is what a plain `attend` writes, so that run lands unasked, against the Done clause. The Where cell names no file for the one part that must change. This misleads the builder of units 2 and 3. The fix's first option leaves a plain `attend` landing with no pause, and its own rewritten red case could then never turn green. It also omits help/runtime.md. | instance | - | class:policy-value-with-no-route |
| 15 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv:125 | medium | medium | confirmed | I read the magical-burnell-7d2738 transcript. The message of 2026-12-24T22:50 ends 'pushed - origin/main 88098babbf..7e22984c13', and the owner's row 123 turn follows at 22:57. The 22:58 message before row 124 says 'Work left: none, it's already on main'. The 03:06 message before row 126 asks for the go on a different session's build. File 2 still classes these rows design-question, design-question and landing. The report counts after-landing as 6, attended only, and its new remainder list calls them '2 design questions inside a run' and '1 a run's own landing'. The class and that list are both introduced by this diff, and round 2's M6 had already described rows 123 and 124 as asks made after a run landed. File 3 credits no design with these run classes, so 43% and 50% stand and the effect is contained. Reclassing, reprinting file 7, restating the table and the remainder, and stating AC1's limit cures it. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 16 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@9465a0b4:164 | high | high | confirmed | Read and holds. tools/loop/loop.toml gives `announce` only `announce` and `ask-live`. The breakpoints.py header says `announce` places no gate, and derive code adds owner gates only for `confirm-step-exit` and `confirm-before-act`. help/runtime.md says an announcement never holds work. lifecycle.py write_attendance uses `value or "announce"` for `attend`, so the plain command writes the value with no pause. The report's rule says `attendance` keeps its landed meaning, while unit 3 says 'the landing included' and the Done clause says an attended build 'never lands unasked'. For `announce` both cannot hold, and no unit or red case names a value. The risk line at 222 admits a hard spot but does not name this contradiction or settle it. The text came in with this diff. A builder is misled on whether to change the landed meaning of `announce`. Fix: either branch removes the contradiction, and one red case per value covers all four values. | sound | - | class:policy-value-with-no-route |
| 17 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@9465a0b4:222 | medium | medium | confirmed | Code contradicts the sentence. breakpoints.py appends an owner gate at every step's exit under `confirm-step-exit`, and one before each role item under `confirm-before-act`, both with release `held`. tools/unattended/unattended.sh@aac86c6f:16607 calls check_owner_gates inside --close. That function fails 82 while read_held_gates finds any owner line ending `held`. LANDING is written by --close alone (check 15 in the phase verb). The attendance value is read through read_attendance_override, which asks `lifecycle.py attendance --build`. So both confirm values already stop a run before its landing until the owner's disposition record. The line was added by this diff and sends unit 3 to build something that exists, with a red case that is already green for those two values. Fix: it corrects the statement, narrows unit 3 to `announce`, and its hand-off route matches the remedy read_held_gates already prints. It needs id 16's choice about `announce` made openly beside it. | sound | - | new:plan-rebuilds-what-its-base-has |
| 18 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@9465a0b4:170 | medium | medium | confirmed | Read run_hold: it fails 56 without --reaped or --keepalive-unreachable, and fails 56 again where --reaped is not the recorded keepalive. It calls check_clean before writing, and fails 89 for the hand-off codes `owner-landing` and `owner-decision`. check_hold_condition_met returns 0 for everything but `after`, so `owner` is met on any resume. verb_resume adds an owner check only for an `owner-decision` hold with a park-for-owner exhaustion row. So a hold taken by unit 2 can be left by any session with a keepalive id while no attend record exists, and attendance then resolves to the policy value `unattended`. The report's risk line covers only the idle-wake. Unit 2's Where cell names no hold or resume function, and nothing says who resumes the run after the record is written. The red case tests only that a hold is taken. The effect is contained because this is a plan with a partly flagged risk. Fix: the sequence satisfies each refusal, and the release rule closes the gap for every session. `unattend` also writes an override, so the owner can still drop the wish. | sound | - | class:procedure-omits-a-step-its-gate-demands |
| 19 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@9465a0b4:170 | medium | medium | confirmed | lifecycle.py main sets `repo = os.getcwd()` and calls check_build_folder(repo, slug) before the attend branch. That function refuses unless memory/builds/<slug> is a directory in that checkout. Unit 2's command commits the folder on the run's branch only, so in the main folder the command still prints 'names no build folder' and exits 2. The report says it 'works because the folder now exists' and names no checkout. Round 2's H3 fix asked for 'the checkout to run it in' and for a red case running the printed command verbatim, and neither is in unit 2's row. The spec's repair table records H3 as repaired by the folder's existence alone. The command does work from the run's worktree, so the effect is contained. Fix: the worktree path in the printed line, plus a verbatim run from another checkout, forces the line to change directory and cures the class. | sound | fold-text-is-unreviewed-surface | class:printed-command-fails-as-spelled |
| 20 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv@09ff7020:128 | medium | medium | confirmed | Re-read from the magical-burnell transcript. At 2026-12-24T22:50Z it says dFurnishedOrders 'is finished: all 63 units are on main at 7e22984c13, and the run is marked landed', and asks about the hostile-value tests. Rows 123 (22:57) and 124 (23:03) answer that. At 2026-12-25T03:06Z its last message says the follow-up session 'is ready to land and waiting for your go', which is another session's landing, and row 126 waited 311 minutes from there. All three came after the run had landed, yet they are classed `design-question` and `landing`. The class `after-landing` and the lines '2 were design questions inside a run, 1 a run's own landing' are new in this diff, so the defect is in scope. The corrected figure is 9 turns, 25.7 + 0.2 + 5.2 = 31.1 h. score.py credits no design with run `landing` or run `design-question`, so the scores do not move. I read the last messages of the other next-step, design-question and slow-suites rows and found no further clear miss. Fix: it reclasses the three rows and restates every figure that depends on them. | sound | - | class:amendment-leaves-its-other-half-standing |
| 21 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@9465a0b4:185 | low | medium | confirmed | Report line 170 (unit 2) says the opening command 'writes no spec-audit line', with no condition. Line 185 says an audit 'counts only when the owner's own request asks for it'. In tools/unattended/unattended.sh, check_authorization admits a prompt-mode README's `spec-audit:` line when read_audit_ask_record finds the ask quoted under `## The prompt` at BASE. That branch runs only if the README front matter already carries the key, so a matching prompt record alone opts nothing in. The other sources (SPEC_AUDIT_DEFAULT, review.design, a placed breakpoint) are read at the default-branch side for a local or run-branch anchor, so an ask in the opening folder does not reach them. An owner's request for an audit would therefore pin none, and the plan names no notice of it. The diff introduced this: at the base, unit 2 widened the reader and had no such sentence. The effect is contained: a plan sentence, correctable when the unit's spec is written. Fix: it restores the prompt-mode route but leaves out the authorization mode. A slug-mode README on the local anchor is refused by the second check 89 branch even when its prompt record quotes the ask, so a line written on the regex match alone would make that opening refuse, the same check 89 refusal aLapsedWaiver met. | unsound | - | class:restated-rule-drops-its-other-arms |
