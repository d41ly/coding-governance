**Serves:** diff-review PLAY-aStandingOrder-1
**Caused-by:** PLAY-aStandingOrder-1

# aStandingOrder — Tier-2 closing diff review, round 2

*2026-12-26. Subject: the fix pass of a research unit, records only and no product code. The unit's report, file 6 of the build folder, explains why gov builds stall waiting for the owner, scores six designs on recorded stops, and plans the follow-up build. This round judges whether round 1's repairs hold and whether the rewrite brought new faults. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: no spec was supplied; `context` was the caller's statement. By design: none supplied. The checklist had 33 items, acquired by the harness from `--for-diff 1b0eb676d1276adaf504d19f0fd1a1958be09355..HEAD`, each assigned to exactly one of 5 lenses: security 7, correctness 7, seams 7, verification 6, intent 6.*

**Range reviewed: `1b0eb676d1276adaf504d19f0fd1a1958be09355...5c9afe8ed7c2e5d9908f1027ed558e5248dba6de`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER. Six raw findings, in three items, are HIGH.

The recommendation stands: the skeptics found that the ranking of the designs survives every scoring error below. No confirmed finding disputes the diagnosis or the five locks.

The plan is still not ready to be specced from. All three HIGH items are in units 2, 3 and 5 of the first build, and all three came in with the rewrite:

- Unit 5 refuses the commit that repairs a refused opening (H1).
- Unit 2 reverses a written rule about the spec-audit opt-in and does not say so (H2).
- Unit 3 hands an owner who asks to attend a command that always fails for a new build (H3).

The headline count is also too high. The first build answers fewer than the 55 stops the report claims, by at least the six in M6 and M7.

This verdict rests on source reading, transcripts, stop logs and reruns of the unit's own scripts. The review ran no gate and no suite.

## Review shape

Intensity full, raw 31, confirmed 29, refuted 2, merged 0, unverified 0 (0 uncertain), precision 0.94.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 7 | 6 | 1 | 0 | 0 | 0 | 0.86 |
| correctness | yes | 7 | 7 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 6 | 5 | 1 | 0 | 0 | 0 | 0.83 |
| intent | yes | 8 | 8 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 19 items, 0 BLOCKER, 3 HIGH, 11 MEDIUM, 5 LOW.
Adjudicated tally by raw confirmed finding: 29 findings, 0 BLOCKER, 6 HIGH, 15 MEDIUM, 8 LOW.
Every finding keeps its binding grade. An item takes the highest grade among its findings, so M9 holds one MEDIUM and one LOW finding.

Run integrity: lenses 5/5 returned, 0 DIED.
Skeptic batches 5/5 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates.
Fixes on confirmed findings: 22 judged sound, 3 judged UNSOUND, 4 judged INSTANCE-ONLY (they cure the cited instance and leave its class standing), 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 4, high to medium).
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.

Twins: refuted finding 5 describes the same defect as confirmed finding 10, and M3 notes it. It changes no verdict, grade or count. The other same-address pairs are different defects.

## Round 1's repairs, as this round's findings bear on them

| Round 1 item | What this round confirmed |
|---|---|
| H1, one unit refusing another's commit | holds only for an opening that passes preflight first time: H1 below |
| H3, asking to attend from the app | the wish no longer opens a run, and the route offered instead is dead for a new build: H3 below |
| M7, check 89 and the quoted answer | the section to read is named, the wording to recognise is not: M2 below |
| M4, waits classed by the owner's reply | one `landing` row still hides a red, and five credited stops came after the landing: M6 and M7 below |
| M8, figures that name no instrument | the idle figure got a script that measures something else, and new unsourced figures came in: M9 and L5 below |

No finding was confirmed against the other repairs.

## Items

Each address is pinned to the file's blob at the reviewed sha. Four long paths are shortened:

- `REPORT` is `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@5d7f73a2`.
- `SPEC` is `memory/builds/aStandingOrder/spec/2026-12-26-spec-PLAY-aStandingOrder-1.md@51048138`.
- `LEDGER` is `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-1-acceptance-ledger.md@cdb4e05d`.
- `DRIVER` is `tools/unattended/unattended.sh@aac86c6f`.

Terms: a *run record* is the build's `RUN.md`, which the driver's `--preflight` writes when a build opens as an unattended run. An *attend record* is an entry on the ref `refs/gov/attendance`, which says the owner wants to attend a build. A *unit* with a number alone is a row of the first build in section 5 of the report. None of those units is built yet, so each "red case" is one the follow-up build must observe. *File N* is the file of that number in the build folder.

### H1 — HIGH — unit 5 refuses the commit that repairs a refused opening (findings 1, 16, 24)

**Where:** `REPORT:167`, unit 5, against `REPORT:165`, unit 3. The order is forced by `DRIVER:6822` (`check_clean`), `DRIVER:7918` (`check_authorization`) and `DRIVER:12230`, where a refused preflight prints "the run-state file is unchanged".

**What is wrong:** Unit 3's command commits the build folder and then preflights. Unit 5 admits that one opening commit and refuses the next one while the build has neither a run record nor an attend record. A refused preflight writes no run record. Preflight reads the README from the committed base and refuses a dirty tree, so a fault in the committed folder can only be cured by another commit. Unit 5 refuses exactly that commit, and the push repeats the refusal.

**Consequence:** An unattended opening that fails preflight once has no planned way forward. The agent must bypass the hook, rewrite the commit in a way the plan never mentions, or start a new build. This is ordinary, not rare: file 8 shows 4 of 5 openings refused as they were made and 2 of 5 refused through the door. Units 1 and 2 remove some of those causes, and checks 2, 20 and 46 remain. Round 1's H1 has moved one commit later.

**Fix:** The skeptics judged the three proposals separately, and two workable routes came out. The plan must pick one, because the red case of the second route refuses what the first route admits.

- **Route A, admit the repair** (finding 1: proposal REJECTED, this is the skeptic's corrected fix). While no record exists, admit the opening commit and any later repair commit that touches only paths the opening commit itself wrote, plus the generated surfaces of unit 1. Refuse the first commit that adds a new file under the folder's `spec/`, `build/` or `reviews/`, or touches any path outside unit 1's definition. Prove it through the installed hook: an opening, a preflight refused by check 89, the repair commit admitted, the preflight passing. Then a new spec file or a product path with no record is refused.
- Finding 16's proposal, judged SOUND, is the wider form of Route A. It judges by content and not by position, refuses a commit that adds a spec or build record, and states the same rule for the push check. Its green arm is an opening refused over a malformed README, then repaired.
- **Route B, undo the opening** (finding 24: proposal REJECTED, this is the skeptic's corrected fix). Unit 3's command undoes its own opening commit when preflight refuses, as a soft reset to the parent that keeps the files staged. The repaired folder is committed again as the opening by re-running the same command. Unit 5 keeps admitting only a commit that adds the build's README and stays inside unit 1's set. The green case is an opening refused, repaired and re-opened through the installed hook. The red case is a second folder-only commit with neither record, still refused.

Neither route may simply admit every folder-only commit. A whole records-only build, such as this one, would then never be refused.

**Left-shift gate:** `unattended kit gate`, with an arm that drives a refused opening through its repair with unit 5's hook installed. The class is `two-guards-one-question-two-answers`: two guards that together leave no legal move.

### H2 — HIGH — unit 2 lets a run write its own spec-audit opt-in, against a written rule (finding 2)

**Where:** `REPORT:164`. The rule is `memory/guides/UNATTENDED-VERBS.md@48c58d55:1400`, its shipped twin is `tools/unattended/VERBS.template.md@48c58d55:1400`, and the guard is the local-anchor branch of check 89 at `DRIVER:8133`.

**What is wrong:** Unit 2 makes the driver accept, for a build opened by slug, a quoted answer under the brief's `## Owner confirmation`. The run itself writes that section. The kit says: "A `spec-audit:` ask counts only inside `## The prompt`, never in a section the run wrote." An existing arm, the `_qb_audit` fixture at `tools/unattended/unattended.test.sh@1e068111:6056`, holds an ask placed outside the prompt. The plan names neither the rule nor its reversal, and asks for no check of the quoted answer.

**Consequence:** On the local anchor, the README and the quoted answer both sit in a commit the run made. Writing "Answer: Yes, review the specs" would authorize the audit. Check 89's local-anchor branch exists to stop a run from opting itself in. Section 4 tells the owner that what bounds authority "is unchanged", and section 6 does not ask. The builder would also break the written rule and its fixture without warning. Builds opened by prompt already trust a record the run writes, which narrows the added exposure.

**Fix (the finder's proposal was REJECTED; this is the skeptic's corrected fix):**

- State the reversal in unit 2 and put it to the owner in section 6.
- If it is kept, match the Asked/Answer pair against the transcript once, at the first preflight. Refuse when it is missing or unmatched, and pin the result in the run record.
- Take-over and close then read the pinned result against the same base blob and do not need the transcript. Another node or session may not hold it.
- List `UNATTENDED-VERBS.md`, `VERBS.template.md`, check 89's text and the `_qb_audit` arm among the files.
- Add a red case for an answer no transcript holds.

Settle this together with M2, which concerns the wording the same reader must recognise.

**Left-shift gate:** `unattended kit gate`, with that red case. The class is `exemption-declared-by-the-graded-change`.

### H3 — HIGH — the command unit 3 prints for attending refuses every new build (findings 3, 15)

**Where:** `REPORT:165`. The refusal is `check_build_folder` at `tools/runtime/lifecycle.py@d37397c7:122`, called at `tools/runtime/lifecycle.py@d37397c7:656` before the attend branch.

**What is wrong:** Where the owner asks in chat to attend, unit 3 "opens nothing and prints the terminal command that writes the record". That command refuses a build whose folder does not exist, and nothing was opened, so none does. Two finders ran `lifecycle.py attend` on a slug with no folder, and it answered "names no build folder under memory/builds/" with exit code 2. The refusal comes before the terminal proof, so the owner's own terminal gets it too. The Where cell names only `resolve_attendance`, so a builder is not pointed at the refusal.

**Consequence:** The plan makes the attend record the only authority, and no new build can get one through the door. Section 6 says such a build "waits", and it would wait forever. The plan's Done clause, "A build the owner asked to attend stops where it does today", cannot be met. This is the repair of round 1's H3.

**Fix (3 and 15: both judged SOUND by the skeptic):** Take one of two ways, and say which in unit 3.

- The command writes the build folder uncommitted, prints the attend command with the checkout to run it in, and commits only once the record exists.
- Or `attend` accepts a well-formed slug with no folder yet. Then add `lifecycle.py#main` and `#check_build_folder` to the Where cell.

Add a second red case: the printed command, run verbatim at a terminal for a build not yet opened, writes the record, and the build then opens attended.

**Left-shift gate:** `runtime lifecycle fixtures`, with that second red case. The class is `remedy-offered-before-the-check-that-refuses-it`.

### M1 — MEDIUM — unit 1 admits the hook table, and other shared files, by path alone (finding 4)

**Where:** `REPORT:163`. The seam is `check_branch_carried` at `DRIVER:7868`.

**What is wrong:** Unit 1 adds "the rendered hook table" to what an opening may write. The named check decides from file names only, and the unit states no condition on content. The hook table holds the commands every session runs, the stop guard and the question guard among them.

**Consequence:** An opening commit could alter a hook command and still pass check 114, so the commit that opens a run could weaken the guards that hold it. The effect is partly contained. The same preflight runs `check-wiring.sh --check`, which reds stray entries, unknown packs, empty events and a missing dispatcher. It does not compare the table with a fresh render, and it only notes an entry stripped of `onFailure`.

**Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Grade every surface unit 1 admits outside the new build folder by content: each generated index, each generated region in another build's README with the bytes outside its markers unchanged, the hook table and the registry. Each must equal the renderer's output applied to the default branch's version of that file, plus exactly this build's row. Red cases: a hook command altered, `onFailure` removed, and authored text edited in another build's README. The finder's proposal covers the hook table and the registry row, so it cures the cited instance alone.

**Left-shift gate:** `unattended kit gate`, with those three red cases. No recorded class names this, so it needs a new one, `surface-admitted-by-path-not-content`.

### M2 — MEDIUM — unit 2 cannot turn its own red case green (finding 26)

**Where:** `REPORT:164`. The reader's pattern is `SPEC_AUDIT_ASK_RE` at `DRIVER:7505`, and the reader is `read_audit_ask_record` at `DRIVER:7516`.

**What is wrong:** Unit 2 widens the section the reader looks in and does not say which wording it must recognise. The pattern accepts only a literal `spec-audit:` or "opt in to the spec review for this build", and the reader collects only `> ` lines. The answer in aLapsedWaiver's brief matches neither: 'Asked: do you want an independent review of the specs before any code is written? Answer: "Yes, review the specs (Recommended)".' (`memory/builds/aLapsedWaiver/prompts/2026-12-25-prompt-TOOL-aLapsedWaiver-1-brief.md@2166960b:104`). Round 1's M7 fix asked for the wording as well.

**Consequence:** A builder who follows the row still sees check 89 refuse the aLapsedWaiver replay. They must then invent the accepted wording of an opt-in only the owner may give.

**Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**

- An Asked/Answer pair under `## Owner confirmation` counts only when the question asks for the spec audit and the answer is affirmative. Judge the pair as a unit: the kickoff card's question, "Declare `spec-audit:` for this build?", already matches the pattern even when it was answered No.
- State the closed set of question wordings beside `SPEC_AUDIT_ASK_RE`, holding the kickoff card's question and aLapsedWaiver's.
- Have the kickoff Skill and `/build` record the answer in one fixed line from then on.
- Red cases: aLapsedWaiver's opening, a kickoff-card Yes, and a No to each wording, which must still be refused.

The finder's proposal, one pattern for one card wording, cures the aLapsedWaiver replay alone.

**Left-shift gate:** `unattended kit gate`, with those cases. The class is `restated-rule-drops-its-other-arms`.

### M3 — MEDIUM — units 3 and 5 decide the posture by two different rules (finding 10)

**Where:** `REPORT:165` and `REPORT:167`. The reader is `resolve_attendance` at `tools/runtime/lifecycle.py@d37397c7:555`, and the policy key is `tools/policy/catalogue.toml@f1f539dd:76`.

**What is wrong:** Unit 3 is built over `resolve_attendance`, which returns the newest attend record or, with none, the policy value of `attendance`. The same row says the attend record is the only authority, and unit 5 looks for a record. Where the policy itself says attended, unit 3 opens no run, no record exists, and unit 5 refuses the build's next commit.

**Consequence:** In a project whose policy attends by default, every build deadlocks after its opening commit until the owner writes a record for it at a terminal. This repository's policy uses the default, `unattended`, so the fault is hidden here. Both kits ship to other projects.

**Fix (judged SOUND by the skeptic):** Give units 3, 4 and 5 one predicate and state it in unit 3. Either all three read the resolved value, and unit 5 admits a build whose resolved value is not `unattended`. Or all three read records only, and the policy key never decides an opening. Add a red case with policy `attendance = "confirm-steps"` and no record: the second commit must not be refused for want of a record.

Refuted finding 5 is a twin of this one: it says unit 5 tests that a record exists and not what it says. It stays refuted and uncounted.

**Left-shift gate:** `unattended kit gate`, with that red case. The class is `two-guards-one-question-two-answers`.

### M4 — MEDIUM — the plan reads "attend" as "open no run", and the landed setting means something else (finding 25)

**Where:** `REPORT:165`, with units 4 and 5. The landed meaning is in `help/runtime.md@be049e50:964` and `help/runtime.md@be049e50:972`.

**What is wrong:** The setting has four values: `unattended`, `announce`, `confirm-steps` and `confirm-acts`. The help page says the supervisor "drives a build whether you attend it or not" and that an announcement "never holds work". `lifecycle.py attend` writes `announce` by default. The plan treats any attend record as the alternative to a run and never maps the four values to run or no run.

**Consequence:** An owner who attends only to see the steps announced would get a build with no run record. By the report's own replay, that build has neither the stop guard nor the question guard.

**Fix (judged SOUND by the skeptic):** State in unit 3 which values open no run, if any, and how the others open. The option that fits the landed meaning is to open the run in every case and let the value add breakpoints. Otherwise, name a new value for "no run" and list `help/runtime.md` and the catalogue row among the unit's files. Decide this before M3, because the first option changes what M3's predicate has to ask.

**Left-shift gate:** `runtime lifecycle fixtures`, with one arm per value. The class is `policy-value-with-no-route`.

### M5 — MEDIUM — the push half of unit 5 has no file and no red case (finding 27)

**Where:** `REPORT:167`.

**What is wrong:** Unit 5 says "the push repeats the check". Its Where cell names only `.githooks/commit-msg` and `check_commit_message`, and both run at commit time. Its red case is a commit through the installed hook.

**Consequence:** A `--no-verify` commit never reaches the commit hook, so the push is the only half that can catch one. Built from the row, that half is unowned and untested. AC4 asks every unit for its files and its red case.

**Fix (judged SOUND by the skeptic):** Name the push seam: `.githooks/pre-push@0b60f4d9`, or the gate leg it runs, with its entry in `tools/gate-legs.json`. Add a second red case: a `--no-verify` second commit on a build with neither record, refused at the push.

**Left-shift gate:** `pre-push self-test`, with that second red case. The class is `rule-stated-with-no-check-that-fails`.

### M6 — MEDIUM — the score credits the door with stops made after the build had landed (finding 8)

**Where:** `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-3-score.py@a4374252:16`, and rows 46, 127, 131, 133 and 148 of file 2. The guards are `tools/runtime/stop-guard.js@3d8bf14e:351` and `tools/runtime/gate-guard.js@14ebaf53:1218`.

**What is wrong:** The model answers every attended `next-step` stop with "a run picks and goes on; the ask-guard refuses the question". In four of those rows the session had already landed its build, and row 148, a `slow-suites` stop, is a landed build too. Once a run has landed, both guards allow the stop and the question. The model already gives no credit for rows 123 and 124, asks made after a run landed, so it scores one kind of stop two ways.

**Consequence:** 5 stops and 18.1 h are credited to a mechanism that does nothing. B drops from 54 to 49 stops, F's first build from 55 to 50, F in full from 62 to 57, and C from 29 to 25. The report's 52%, 53% and "about half of the recorded stops" are too high. The ranking holds.

With M7's row moved as well, a rerun of file 3 gives this:

| Design | Stops, of 104 | Hours |
|---|---|---|
| B, run at the door | 48, 46% | 97.0, 34% |
| C, guard on the claim | 25, 24% | 41.6, 15% |
| F, first build | 49, 47% | 97.0, 34% |
| F, both builds | 56, 54% | 104.6, 37% |

Ten more stops, 79.3 h, are answered in part. These figures move only the six rows named here, and the fixes below ask for a wider recheck.

**Fix (judged SOUND by the skeptic):** Re-read each `next-step`, `design-question` and `slow-suites` row for whether its build had landed when the session stopped. Give those rows a class of their own, such as `after-landing`, that no design answers. Rerun file 3, regenerate file 7, and restate sections 1, 2, 4 and 5. Say under "What the plan does not fix" that a question asked after the landing still waits for the owner.

**Left-shift gate:** none fits a hand-classed table. No recorded class names this, so it needs a new one, `mechanism-credited-in-a-state-it-skips`.

### M7 — MEDIUM — row 92 is classed as a plain wait to land, and a red stood (finding 9)

**Where:** `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv@8cfdcfc9:94`.

**What is wrong:** The row's class is `landing` and its evidence reads "the word to merge or push". The session's last message asked for more: the owner's go, "plus a one-time exception at the push", with the leak-shapes check "still red when I last ran it" and a full bar that "was red". Row 93, with the same red standing, is classed `landing-and-red`.

**Consequence:** B and F get full credit for a stop where a run would still meet a red and need a hook exception, which the plan says a run may not take. In the table of section 2, `landing` should read 18 turns and 42.8 h, and `landing-and-red` 10 turns and 79.3 h.

**Fix (judged SOUND by the skeptic):** Reclass row 92 as `landing-and-red`, with the ask "the word and a push exception, with leak shapes red". Recheck the last message of every remaining `landing` row for a red or a push exception. Rerun file 3 and restate files 7 and 6, in one pass with M6.

**Left-shift gate:** none fits a hand-classed table. The checklist entry is `one-value-field-records-a-mixed-outcome`: take the value that demands something.

### M8 — MEDIUM — the sensitivity test the spec promises was deleted from the report (findings 11, 20)

**Where:** `SPEC:130`. The missing statement belongs in section 8, at `REPORT:228`.

**What is wrong:** The spec says the report states "whether the order of the designs holds with half of the largest class struck out". The earlier report had that sentence, and the rewrite removed it. No text states the test now, and file 3 does not print it.

**Consequence:** The one stated defence against a wrong hand classing is gone, just after the first classing proved wrong. F leads B by a single stop. The skeptics ran the test on the current classes and the order holds, so the promised statement is missing and the ranking is not wrong.

**Fix (11 and 20: both judged SOUND by the skeptic):** Have file 3 print the test on the corrected classes, halving `landing` and then `next-step`, and state the result in section 8. Otherwise remove the promise from the spec's risk line. Do this after M6 and M7, which change both classes.

**Left-shift gate:** none fits. The checklist entry is `amendment-leaves-its-other-half-standing`.

### M9 — MEDIUM — the "9.0 h idle" figure counts work as idle time (findings 13, 19)

**Where:** `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-13-counts.sh@f7a7469a:40`, printed in file 14 and quoted at `REPORT:77`.

**What is wrong:** The script measures from each stop the exhausted guard let pass to the next stop in the log. That span includes whatever work the session did after it woke. The loop also drops the log's last line, which is itself such a stop.

**Consequence:** The total is overstated by about 30%. Measured to the session's next transcript entry, it is about 6.9 h, with a longest wait of 101 minutes. The figure is the only one that sizes unit 8. The conclusion about the stop guard stands. Finding 13 is LOW and finding 19 MEDIUM, both at their binding grades.

**Fix (13 and 19: both judged SOUND by the skeptic):** End each gap at the first transcript entry after the allowed stop, and print file 14 and the report row again. Or keep the computation and label it "from an allowed stop to the next stop, work included" in the script, file 14 and the report.

**Left-shift gate:** none fits a one-off counting script. The checklist entry is `docstring-misnames-a-returned-value`, here a printed label that names the wrong quantity.

### M10 — MEDIUM — the ledger records AC5 as met, and AC5 is red as written (findings 7, 12, 18, 28)

**Where:** `LEDGER:20`, against `SPEC:161` and `SPEC:115`. Finding 7 cites ledger line 24; the entry is on line 20.

**What is wrong:** AC5 allows changes only in this build's folder, `memory/LIVE.md` and `memory/ledger/2026-12.md`, and is "Red when: any other path is named". The fix pass filed three asks, which changed `memory/backlog/PLAY.md`. The ledger line went from "only `memory/LIVE.md` moved" to "only generated files under `memory/` moved", which is a looser test than the criterion.

**Consequence:** The acceptance record certifies a criterion whose red condition is met. Anyone who runs AC5's command gets the opposite answer. The file is a generated view, so the write itself is harmless.

**Fix (7, 12, 18 and 28: all judged SOUND by the skeptic):** Add `memory/backlog/PLAY.md`, the generated view of this build's `BACKLOG.md`, to AC5 and to "Files touched", with a revision-log line. Have the ledger list the paths the command prints: `memory/LIVE.md` and `memory/backlog/PLAY.md`.

**Left-shift gate:** none compares a ledger line with its criterion. The checklist entry is `restated-rule-drops-its-other-arms`.

### M11 — MEDIUM — the owner is told to store a login token, and no command stores it safely (finding 6)

**Where:** `REPORT:188`. The only writer is `write_secret_ref` at `tools/runtime/secret_scan.py@c2159f8b:282`.

**What is wrong:** The owner's acts say to store the token as the secret `act_setup_token`, "never in a file or an environment variable". No command does that. `secret_scan.py` has a command line and no verb that stores a value, and `write_secret_ref` is called only for the node salt. No unit of the second build adds a writer.

**Consequence:** The obvious route on Windows is `cmdkey` with the token as an argument, which puts a live token in the process list and the shell history. Pasting it into an agent session puts it in a transcript. The Credential Manager window is a safe manual route, and neither the report nor the help page describes it.

**Fix (judged SOUND by the skeptic):** Add to the second build a terminal-only command that reads the value from a no-echo prompt and calls `write_secret_ref`, and name it in the owner's acts. Until it exists, warn against passing the token as an argument or pasting it into a session.

**Left-shift gate:** `help page commands`, once the new command is on the help page. No recorded class names this, so it needs a new one, `owner-act-named-without-a-command`.

### L1 — LOW — unit 8's red cases cannot show its change (finding 22)

**Where:** `REPORT:170`. The code is `measureBlocks` at `tools/runtime/stop-guard.js@3d8bf14e:339`, and the arm that already passes is `tools/runtime/stop-guard.test.sh@60e9c2b6:490`.

**What is wrong:** Unit 8 renews the stop guard's refusals when the run makes a commit. Its "fixture with a second session" is green today, because the guard already counts only the asking session's refusals. Its other case, the stop log of dWellOiledMachine, holds no commit field, so it cannot show a renewal on a commit.

**Consequence:** A builder could count a fixture that already passes as the red-first observation, and the changed behaviour would have no failing case.

**Fix (judged SOUND by the skeptic):** Name the real red case: one session, six refusals, then a commit by the run, then a stop. Today it is allowed as `blocks-exhausted`, and it must be refused. Keep the second session as a case that must stay green.

**Left-shift gate:** `unattended kit gate`, or the leg that runs `stop-guard.test.sh`, with that case. The class is `observed-by-claim-no-arm-discharges`.

### L2 — LOW — the list of what the plan does not fix is incomplete (finding 30)

**Where:** `REPORT:195`.

**What is wrong:** By the report's own count F answers 62 of 104 stops, which leaves 42. The list accounts for 11, 10 and 9 of them and for the landing queue. It leaves out four stops over a stuck process, one run that waited 5.2 h for "Push it now", two design questions asked inside a run, one wait on another landing, and three since fixed.

**Consequence:** The stuck-process and in-run stops happened in sessions that already had a run record. They show what opening every build as a run will still leave, and a reader cannot reconcile the list with file 7.

**Fix (judged SOUND by the skeptic):** Add one line giving the rest by class from file 7: `stuck-process` 4, run `landing` 1, run `design-question` 2, `other-landing` 1, `fixed-since` 3. Make the listed counts sum to the remainder. That remainder is 42 on the current classes and grows once M6 and M7 are applied, so write this line after them.

**Left-shift gate:** none fits. The checklist entry is `comment-claims-a-complete-list`.

### L3 — LOW — the follow-up ask blames all 104 stops on the missing run record (finding 14)

**Where:** `memory/builds/aStandingOrder/BACKLOG.md@738ed634:5`.

**What is wrong:** The ask says "a build with no run record has no guard, so 104 recorded stops waited for the owner". File 7 shows 21 of those stops in the three sessions opened as runs, which had both guards. Only 83 belong to attended sessions.

**Consequence:** The ask that drives the follow-up build overstates its cause by a quarter. It also contradicts the report, which says runs stopped more often per session. The ask's scope and accept clause do not change.

**Fix (judged SOUND by the skeptic):** Write "83 of the 104 recorded stops were in sessions with no run record", and give beside it the number the first build is scored to answer.

**Left-shift gate:** none fits. The checklist entry is `rate-quoted-without-its-denominator`.

### L4 — LOW — the spec's file table was left behind by the fix pass (findings 17, 23, 29)

**Where:** `SPEC:63`, `SPEC:65` and `SPEC:71`, the rev-2 log line, AC1 at `SPEC:140`, and `REPORT:152`.

**What is wrong:** Section 2 of the spec says section 4 lists every deliverable.

- The table and the rev-2 log line stop at file 15. The same commit adds file 16, the probe with a background task running, and the report cites it.
- Row 2 omits file 2's new evidence column, `last-message-asked-for`.
- AC1's red conditions omit a stop with no evidence, on which file 12 now exits 1.
- File 8 is listed as file 4's output, and it was printed by an earlier form of file 4.
- File 16 covers aSharedAnswer alone, while the report's paragraph opens "In every build that opened".

**Consequence:** A reader working from the spec does not find file 16, and may take the background-task result as measured on three builds. No figure or behaviour changes.

**Fix (17 and 23: judged SOUND; 29: judged INSTANCE-ONLY, so its part is the skeptic's class-level fix):**

- Add a row for file 16: file 4 rerun on aSharedAnswer with the busy payload. Mark file 8 as printed by the earlier form of file 4.
- Correct the revision log to name files 13 to 16.
- Say in the report that the background-task case was run on aSharedAnswer alone.
- Add the evidence column to row 2, and "a stop with no last-message ask" to AC1's red conditions.

Finding 29's own proposal leaves the revision log line wrong, so it cures the cited instance alone.

**Left-shift gate:** none fits. The checklist entry is `a-folded-field-leaves-its-row-shape-docs-behind`.

### L5 — LOW — new figures in the report name no source (finding 31)

**Where:** `REPORT:52`.

**What is wrong:** `The three runs were the largest builds, 63 to 174 units over days` names no file or command, and no kept output holds it. Scope item S6 asks each figure to name what produced it. Two others have the same fault: "one session for 17 days" cites file 14, which prints no session span, and "about a third of the largest class" in section 8 cites nothing.

**Consequence:** The unit counts explain why runs stopped more often per session, and a reader cannot check them. The skeptic counted the README rows and got 63, 100 and 174, so the numbers are right. No size of the attended builds is kept to support "the largest".

**Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Have `counts.sh` print the unit counts of the three runs' builds and of the attended builds, and the first and last stop time of dWellOiledMachine's session. Rerun file 14 and cite it at both places. Then sweep the report for any other figure with no source, and give each a file or command, or drop it. The finder's proposal sources the unit counts, so it cures the cited instance alone.

**Left-shift gate:** none can tell a sourced figure from an unsourced one, as S6 itself says. The checklist entry is `rule-stated-with-no-check-that-fails`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=31 confirmed=29 refuted=2 merged=0 unverified=0 blocker=0 high=6 medium=15 low=8 agents=11 out-tokens=119884 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=6 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:167 | high | high | confirmed | Report line 167 refuses 'the commit after an opening' while the build has no run or attend record, and its red case is 'the second commit passes today'. In verb_preflight (unattended.sh ~12116-12228) check_clean and every other precondition feed `status`, and a refusal prints 'the run-state file is unchanged', so no RUN.md exists. check_authorization reads the README blob at the pinned BASE, so a refusal such as 89 ('delete the line') needs a new commit, which unit 5 as written refuses. The rewrite introduced the one-opening-commit exemption, and it covers only an opening that preflights first time. The fix contradicts itself: unit 1's definition admits the whole new build folder and a spec-builder's output lands in that folder, so 'admit any commit inside the definition' cannot also refuse a spec-builder output. | unsound | - | class:two-guards-one-question-two-answers |
| 2 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:164 | high | high | confirmed | Unit 2 says the audit reader 'also reads the quoted answer under ## Owner confirmation' in slug mode. UNATTENDED-VERBS.md states that a spec-audit ask 'counts only inside ## The prompt, never in a section the run wrote', and read_audit_ask_record reads only that section. The slug-mode local-anchor branch of check 89 refuses because 'the opt-in may be the run's own'. The base text said only 'when the brief quotes the owner asking'; naming the run-written section is new. The report discloses the reversal nowhere: section 6 omits it and section 4 says what bounds authority 'is unchanged'. Prompt mode already trusts a run-written record, which narrows the added exposure, but the plan still sends a builder against a written rule and its fixture. The fix breaks a sibling path: check_authorization also runs at take-over (line 13913) and at close (16955), where another node or session may not hold the transcript, so 'refuse otherwise' would wedge an honest run. | unsound | - | class:exemption-declared-by-the-graded-change |
| 3 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:165 | high | high | confirmed | lifecycle.py main() calls check_build_folder(repo, args.slug) at line 656, before the attend branch at 671, and it raises Refused when memory/builds/<slug> is not a directory. Unit 3 'opens nothing and prints the terminal command that writes the record', so for a new build the printed command is refused. The sentence is new in this diff. The attend route is the only authority the plan admits, and the last sentence of Done depends on it. Creating the folder uncommitted before printing clears the is_dir test and does not meet unit 5, which grades commits, so the fix holds. | sound | - | class:remedy-offered-before-the-check-that-refuses-it |
| 4 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:163 | high | medium | confirmed | check_branch_carried grades `git log --name-only` output, so it decides by path only, and unit 1, which newly adds 'the rendered hook table', states no content condition. An altered table would pass check 114. The claimed impact is overstated: the same preflight runs WIRING_CHECK=check-wiring.sh --check, whose check_packs arm reds stray entries, unknown packs, empty events and a missing PermissionRequest dispatcher. It does not compare the table with a fresh render, and an entry stripped of onFailure is only a 'note', so a weakened table can still pass. The effect is real but partly contained. The fix covers the table and the registry row only; the other surfaces unit 1 admits outside the folder, such as another build's README region, stay admitted by path. | instance | - | new:surface-admitted-by-path-not-content |
| 5 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:167 | medium | - | refuted | Pre-existing and a matter of wording. Unit 3 of the report at the base 1b0eb676d1 already read 'A commit for a build with neither a run record nor an attend record is refused', the same exemption in the same words, so this diff did not introduce it. The text also says 'attend record', not 'attendance record', and unit 3 now names resolve_attendance, which returns the newest override's value, as the single reader of the posture. Nothing in the plan says the test is on presence. | sound | - | - |
| 6 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:188 | medium | medium | confirmed | The owner's act at line 188 (new in this diff; the base only named `claude setup-token`) says to store the value as `act_setup_token`, and names no command. secret_scan.py's main offers publish, scan, payload, proof, request-text and request-check and no store verb (it does have a command line, contrary to the finding). write_secret_ref's callers are only commit_keys.py and govkit/steps/node_salt.py. No unit of the second build adds a writer. The Windows Credential Manager window is a safe manual route, since read_credential_manager reads UTF-16LE entries, so exposure is avoidable, but neither the report nor the help passage gives the steps or warns against passing the token as an argument. A no-echo prompt over write_secret_ref fits the existing seam. | sound | - | new:owner-act-named-without-a-command |
| 7 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-1-acceptance-ledger.md:24 | medium | medium | confirmed | I ran `git diff --name-only 01c06ed7ca 5c9afe8ed7`: it lists memory/backlog/PLAY.md, which this fix pass changed (+3 lines). AC5 in the spec allows only the build folder, memory/LIVE.md and memory/ledger/2026-12.md and is 'Red when: any other path is named', and 'Files touched' lists the same three. The ledger line was reworded in this diff to 'only generated files under memory/ moved' and records the criterion as met. The criterion is red as written. The extra path is a generated render, so the harm stays in the record. | sound | - | class:restated-rule-drops-its-other-arms |
| 8 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-3-score.py@a4374252:16 | medium | medium | confirmed | I read the last message before each owner turn in the transcripts. Row 46: 'pushed - origin/main fe19ac9ed6..70e4d30ffa', 2/2. Rows 127 and 133: '5/5 landed'. Row 131: '1/1 landed'. Row 148: 'that closes the landing: everything finished is on GitHub main at 04fefcde5c'. stop-guard.js checkStop allows on TERMINAL, and gate-guard.js checkAsk skips a terminal phase or a TERMINAL liveness, so a landed run refuses neither the stop nor the question. score.py credits all five through DOOR, while (run, design-question) rows 123 and 124 get no credit. The waits sum to 1070 + 15 minutes, and B 54 to 49, F1 55 to 50, F2 62 to 57 and C 29 to 25 follow. This diff rewrote the model and the figures, and it moved row 148 into the credited slow-suites class (owner-only-act at the base). The ranking holds, so the effect is contained. The fix re-reads every row of the three credited classes, so it reaches the class. | sound | - | new:mechanism-credited-in-a-state-it-skips |
| 9 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv:94 | medium | medium | confirmed | The transcript of fix-method-cf69d4 at 2026-12-24T09:32Z says landing needs 'the owner's go, plus a one-time exception at the push for bfc7b668', that leak shapes 'was still red when I last ran it', and that the full bar 'ran once, at 4e6cd9d658, and was red'. Row 93, with the same standing leak-shapes red, is classed landing-and-red; row 92 is classed landing and credited in full. The landing-and-red class is new in this diff. Moving 240 minutes gives landing 18 turns / 42.8 h and landing-and-red 10 turns / 79.3 h, as claimed. The fix also rechecks every remaining landing row, so it covers the class. | sound | - | class:one-value-field-records-a-mixed-outcome |
| 10 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:165 | medium | medium | confirmed | lifecycle.py#resolve_attendance returns the newest override, else the policy value of attendance, and catalogue.toml allows announce, confirm-steps and confirm-acts. Unit 3 is specified over that function and yet says 'The attend record is the only authority'. Unit 5 refuses the second commit when there is 'neither a run record nor an attend record'. With an attending policy value and no override, unit 3 opens nothing and unit 5 refuses, until the owner writes a record at a terminal. The base plan named no reader function and did not call the record the only authority, so this diff sharpened the contradiction. This repo's policy is the default unattended, so it stays latent here. One predicate shared by units 3, 4 and 5, with the red case, cures it. | sound | - | class:two-guards-one-question-two-answers |
| 11 | correctness | memory/builds/aStandingOrder/spec/2026-12-26-spec-PLAY-aStandingOrder-1.md:130 | medium | medium | confirmed | The spec's risk line still promises that the report says whether the order holds with half of the largest class struck out. The base report had that sentence at line 190. In the rewritten report a grep for half, struck and sensitiv finds only unrelated lines, and score.py prints no such test. I ran the test on the current classes: with half of landing or half of next-step struck, F1 still leads B by one turn and C, A, E and D keep their places. The conclusion survives, but the promised statement is missing. Either branch of the fix cures it. | sound | - | class:amendment-leaves-its-other-half-standing |
| 12 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-1-acceptance-ledger.md:20 | medium | medium | confirmed | git diff --stat 01c06ed7ca 5c9afe8ed7 lists memory/backlog/PLAY.md with 3 lines added, and this diff added them. AC5 allows only the build folder, memory/LIVE.md and memory/ledger/2026-12.md, and is 'Red when: any other path is named'. The ledger records AC5 as met under a looser wording, 'only generated files under memory/ moved'. The shard's header says it is generated and never authored, so the write is harmless and within S5. The acceptance record still certifies a criterion whose red condition is met. Amending AC5 and 'Files touched' with a revision entry, and listing the printed paths, cures it. | sound | - | class:restated-rule-drops-its-other-arms |
| 13 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-13-counts.sh@f7a7469a:40 | low | low | confirmed | counts.sh line 40 takes when[i+1] - when[i] over consecutive stop-log lines, so any turn between two stops counts as idle, and rows[:-1] drops the last line. The live log's last line is itself a blocks-exhausted stop, so that drop is real. I measured from each such stop to the session's next transcript event and got 6.8 h, against 9.03 h by the script, with a longest of 101 minutes. The report's '9.0 h idle in all' is an upper bound stated as a measurement. The figure was already in the base report, but this diff added the script line that defines it as idle. The effect is limited to the size of one supporting figure. Either branch of the fix works. | sound | - | class:docstring-misnames-a-returned-value |
| 14 | correctness | memory/builds/aStandingOrder/BACKLOG.md:5 | low | low | confirmed | BACKLOG.md line 5, added in this diff, says 'a build with no run record has no guard, so 104 recorded stops waited for the owner'. File 7 prints 21 of the 104 stops in three sessions opened as runs and 83 in attended sessions, so the stated cause cannot cover all 104. The report itself separates the two groups and says runs stopped more often per session. This is wording in an ask: its scope and accept clause do not change. I found the figure repeated in no other hand-written record of the build, and the PLAY.md shard truncates before it, so the reworded sentence cures it. | sound | rate-quoted-without-its-denominator | class:rate-quoted-without-its-denominator |
| 15 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:165 | high | high | confirmed | In tools/runtime/lifecycle.py, main() calls check_build_folder(repo, args.slug) at line 656. That is before write_attendance (672) and its terminal proof, and the function raises Refused when memory/builds/<slug> is no directory. No verb skips it. Unit 3 says that on a chat request to attend the command 'opens nothing and prints the terminal command that writes the record', so the folder does not exist when the owner runs it. The Where cell names only resolve_attendance. The base plan had no such route, so this diff introduced it. The only way round is for someone to create the folder by hand, which the plan never says. Either branch of the fix clears the refusal, and its second red case would catch a relapse. | sound | - | class:remedy-offered-before-the-check-that-refuses-it |
| 16 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:167 | high | high | confirmed | check_authorization reads the README with GIT show "$base:$rel", and check_clean refuses a dirty tree. On any refusal preflight prints 'the run-state file is unchanged' and writes no RUN.md. Unit 3 commits first and preflights second, so a content refusal (file 8 shows 20, 46, 89 and 114) leaves an opening commit with no record. Curing it needs changed committed bytes. Unit 5 refuses 'the commit after an opening' by its position, and the push repeats the check. Its only stated exemption is the opening commit itself. Amending the opening might get past the hook, but the plan does not mention it. This is a narrower path than round 1's H1, hence high. Judging by path admits the repair commit and still refuses the first work commit. | sound | - | class:two-guards-one-question-two-answers |
| 17 | seams | memory/builds/aStandingOrder/spec/2026-12-26-spec-PLAY-aStandingOrder-1.md:71 | low | low | confirmed | The spec table's file 4 row reads '8 its output', the table ends at 15, and the rev-2 log says 'files 13 to 15 listed'. The same diff adds file 16 (the door probe's busy output), and the report cites it. The effect is a documentation mismatch only. | sound | - | class:a-folded-field-leaves-its-row-shape-docs-behind |
| 18 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-1-acceptance-ledger.md@5c9afe8e:20 | medium | medium | confirmed | I ran git diff --stat 01c06ed7ca 5c9afe8ed7. It names memory/backlog/PLAY.md (+3) outside the build folder, beside memory/LIVE.md. AC5 admits only the folder, memory/LIVE.md and memory/ledger/2026-12.md, and is 'Red when: any other path is named'. At the base the ledger said only LIVE.md moved, which was true. This diff widened it to 'only generated files under memory/ moved', while the spec's AC5 stayed as it was. The path is a harmless generated index, so the effect is contained. | sound | criterion-asserts-what-its-own-command-cannot-show | class:restated-rule-drops-its-other-arms |
| 19 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-13-counts.sh@5c9afe8e:40 | medium | medium | confirmed | I re-ran the join of stop.dWellOiledMachine.log to transcript e60f74ec over the 87 gaps. Stop to next stop line is 9.03 h, longest 101.75 min. Stop to the next user or assistant transcript entry is 6.86 h, longest 100.8 min. The script computes when[i+1]-when[i] between stop lines and labels the result 'idle', so work done after each wake is counted. The base counts.sh printed no idle figure, so this diff added the mislabelled instrument. The conclusion about the stop guard still stands. | sound | - | class:docstring-misnames-a-returned-value |
| 20 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@5c9afe8e:228 | medium | medium | confirmed | Spec section 5 still says 'The report says whether the order of the designs holds with half of the largest class struck out.' The base report had that sentence at line 190. A grep of the current report for half, struck, strik and largest finds no such statement, and section 8 now only admits that the second classing is unchecked. The order does hold on the new classes: with half of next-step struck, B is about 44 against C at 19, and with half of landing struck, B is about 44 against C at 29. So the missing piece is the promised check, not a wrong ranking. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 21 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-1-acceptance-ledger.md@5c9afe8e:18 | medium | - | refuted | Pre-existing at the base. The facts hold: the second build's items name no files, and several have no red case. But at 1b0eb676d1 the ledger's AC4 line already certified 'Each unit has its order, its files and its red case' over a Stage 2 list of four numbered items with no files and no red-first cases. AC4's text is unchanged too. The fix pass reworded and extended the outline without creating the gap or making it newly reachable, so it falls outside this round's scope. | sound | criterion-asserts-what-its-own-command-cannot-show | - |
| 22 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@5c9afe8e:170 | low | low | confirmed | measureBlocks filters on l.session === sessionId, and stop-guard.test.sh 490-494 already asserts 'another session's lines are not counted', so the second-session fixture is green before the change. That fixture is new in this diff (the base cell read only 'the stop log of dWellOiledMachine'). The sidecar line written in checkSession has no commit field, and the real log's lines confirm it. Neither named case states the commit that should renew the count. The Where and unit text still say what must change, so the effect is small. The fix names a case that is allowed as blocks-exhausted today and must block. | sound | - | class:observed-by-claim-no-arm-discharges |
| 23 | verification | memory/builds/aStandingOrder/spec/2026-12-26-spec-PLAY-aStandingOrder-1.md@5c9afe8e:63 | low | low | confirmed | At 5c9afe8e, row 2 of the spec's file table lists 'time, session, opened as run or attended, minutes waited, class, the owner's words'. The new evidence column is absent there, though section 4's prose mentions it. The table and the rev-2 log line stop at file 15, while the diff adds file 16 and the report cites it. AC1's 'Red when' omits the no-evidence condition that file 12 now exits 1 on. Section 2 says 'Section 4 lists them'. It is a documentation gap only. | sound | a-folded-field-leaves-its-row-shape-docs-behind | class:a-folded-field-leaves-its-row-shape-docs-behind |
| 24 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:167 | high | high | confirmed | Unit 5 refuses 'the commit after an opening' while neither record exists and admits only 'the opening commit itself'. Unit 3 commits and then preflights. check_clean fails 2 on a dirty tree, and check_authorization reads the README with `git show $base:$rel`, so a repair of a refused folder must be committed. No RUN.md exists at that point, so unit 5 refuses that repair commit. File 8 shows refusals are ordinary: 4 of 5 as opened, 2 of 5 through the door. Units 1 and 2 remove some causes (114, 89), but others remain (20, 46, 2). The plan names no repair path. The exemption came in with this diff. The finder's first remedy admits every folder-only commit for as long as no record exists. The spec phase of an attended-by-omission build, and a whole records-only build such as this one, would then never be refused at the commit or at the push that repeats the check, which reopens what unit 5 closes. Its alternative, undoing the commit on refusal, does not have that hole. | unsound | - | class:two-guards-one-question-two-answers |
| 25 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:165 | medium | medium | confirmed | The catalogue allows unattended, announce, confirm-steps and confirm-acts. `attend` writes `announce` by default. help/runtime.md says 'The supervisor drives a build whether you attend it or not' and 'An announcement never holds work'. The rewritten unit 3 names resolve_attendance as its reader, and that function returns the policy value where no override exists. Yet unit 3 says 'the attend record is the only authority', and unit 5 treats an attend record as the alternative to a run record. The plan never maps the four values, or a policy value of `announce`, to run or no run. An owner who attends only to see steps announced would get a build with no run record and so no guards. The base already paired the two records, but binding the plan to this four-valued reader is new in this diff. The effect is contained, since the next build's specs must settle it. The fix's main demand, to state the mapping per value, cures it. | sound | - | class:policy-value-with-no-route |
| 26 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:164 | medium | medium | confirmed | SPEC_AUDIT_ASK_RE matches only `spec-audit:` or 'opt in to the spec review/audit for this build', and read_audit_ask_record collects only `> ` lines under `## The prompt`. aLapsedWaiver's brief line 104 is an unquoted 'Asked: do you want an independent review of the specs ... Answer: "Yes, review the specs (Recommended)"', which matches neither. Unit 2 widens the section read and does not mention the wording, although round 1's M7 fix said 'recognising its wording'. The builder would have to invent the accepted wording of an owner-only opt-in. The fix rests on a 'card question's fixed wording' that does not exist. The kickoff Skill's own card reads 'Declare `spec-audit:` for this build?', the aLapsedWaiver question was free wording, and other briefs word it in many further ways. One pattern for this wording therefore cures this replay alone. | instance | - | class:restated-rule-drops-its-other-arms |
| 27 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:167 | medium | medium | confirmed | Unit 5 says 'the push repeats the check'. Its Where cell names only .githooks/commit-msg and check_commit_message, and its red case is only a real commit through the installed hook. The commit hook's own header says a --no-verify commit is never seen there and is left to the push. AC4 asks for the files each unit changes and the case seen red first, and the push half has neither. The clause came in with this diff. The fix names a seam that exists, .githooks/pre-push, which already grades routed commits per pushed ref, and adds the missing red case. | sound | - | class:rule-stated-with-no-check-that-fails |
| 28 | intent | memory/builds/aStandingOrder/spec/2026-12-26-spec-PLAY-aStandingOrder-1.md:161 | medium | medium | confirmed | I ran `git diff --stat 01c06ed7ca 5c9afe8ed7 -- . ':!memory/builds/aStandingOrder'`. It prints memory/LIVE.md and memory/backlog/PLAY.md. At 1b0eb676 it printed LIVE.md alone, so the fix pass caused this. AC5 permits only the build folder, LIVE.md and ledger/2026-12.md, and is red when any other path is named. The ledger's AC5 line was reworded in this diff from 'only memory/LIVE.md moved' to 'only generated files under memory/ moved', which hides the failure. PLAY.md is a generated view, so the harm stops at the acceptance record. Amending AC5, 'Files touched' and the ledger cures it. | sound | - | class:restated-rule-drops-its-other-arms |
| 29 | intent | memory/builds/aStandingOrder/spec/2026-12-26-spec-PLAY-aStandingOrder-1.md:71 | low | low | confirmed | Spec section 2 says 'Section 4 lists them' of the deliverables. The section 4 table ends at file 15 and the rev-2 log line reads 'files 13 to 15 listed'. This diff adds file 16, and report line 152 cites it; nothing else in the folder names it. The diff also changed file 4 to print 'with a background task ...'. File 8, still listed as 'its output', has no such text. File 16 holds aSharedAnswer only, while the report's paragraph opens 'In every build that opened' and gives the background-task result without that limit. The effect is on the records only. The fix covers the table, file 8 and the report, but leaves the rev-2 log line the claim also names. | instance | - | class:a-folded-field-leaves-its-row-shape-docs-behind |
| 30 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:195 | low | low | confirmed | Recomputed from file 7 and the ANSWERS table of file 3. F2 answers 19+20+9+6+1+7 = 62 of 104, which leaves 42: landing-and-red 9, red-or-hook-override 11, owner-only-act 10, stuck-process 4, fixed-since 3, run design-question 2, run landing 1, other-landing 1, landing-queue 1. The section 'What the plan does not fix' names only the 11, the 10, the nine and the landing-slot queue, plus two causes with no count. File 2 rows 123, 124 and 126 are the run's two design questions and the 311-minute 'Push it now', and no line of the list covers them or the four stuck-process stops. The diff created these classes and rewrote the list, so the gap is in scope. The section 2 table does show the classes, so the effect is contained. The proposed counts, with the queue's 1, sum to 42. | sound | - | class:comment-claims-a-complete-list |
| 31 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:52 | low | low | confirmed | The sentence 'The three runs were the largest builds, 63 to 174 units over days' is new in this diff; the base report has no such figure. It names no file or command, and neither counts.sh nor file 14 prints unit counts for these builds, which spec item S6 requires a figure to name. Counting status rows in the build READMEs gives 63, 100 and 174, so the numbers are right and only the source is missing. The fix sources this one figure. Others of the same class stay: 'one session for 17 days' cites file 14, which prints no session span, and 'wrong for about a third of the largest class' in section 8 cites nothing. | instance | - | class:rule-stated-with-no-check-that-fails |
