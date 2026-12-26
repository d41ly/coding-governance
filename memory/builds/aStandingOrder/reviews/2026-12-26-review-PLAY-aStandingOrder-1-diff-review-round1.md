**Serves:** diff-review PLAY-aStandingOrder-1
**Caused-by:** PLAY-aStandingOrder-1

# aStandingOrder — Tier-2 closing diff review, round 1

*2026-12-26. Subject: a research unit, records only and no product code. It is judged on its report, file 6 of the build folder, and on the instruments beside it. The report explains why gov builds stall waiting for the owner, scores six designs on 117 recorded stops, and plans the follow-up build. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: no spec was supplied; `context` was the caller's statement. By design: none supplied. The checklist had 31 items, acquired by the harness from `--for-diff 01c06ed7caaf6ae718055df734dc4f7be5c8401f..HEAD`, each assigned to exactly one of 5 lenses: security 7, correctness 6, seams 6, verification 6, intent 6.*

**Range reviewed: `01c06ed7caaf6ae718055df734dc4f7be5c8401f...1b0eb676d1276adaf504d19f0fd1a1958be09355`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER. Nine raw findings, in seven items, are HIGH.

The diagnosis stands. No confirmed finding overturns the claim that most stalled builds were opened with no run record, or that the unbuilt part of dClosedLoop is not the cause. The skeptics found that the order of the six designs survives the scoring errors below.

The plan does not stand as written. Six of the seven HIGH items are faults in it, and four of them concern stage 1's units 2, 3 and 4, the door the report recommends. A builder following the text would ship a check that never fires, or one that refuses every opening. Correct sections 3, 4 and 5 of the report before the follow-up build is specced from them.

This verdict rests on source reading, transcripts, stop logs and reruns of the unit's own counting script. The review ran no gate and no suite.

## Review shape

Intensity full, raw 34, confirmed 29, refuted 3, merged 2, unverified 0 (0 uncertain), precision 0.91.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 5 | 4 | 1 | 0 | 0 | 0 | 0.80 |
| correctness | yes | 9 | 8 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 5 | 4 | 1 | 0 | 0 | 0 | 0.80 |
| verification | yes | 6 | 4 | 1 | 1 | 0 | 0 | 0.83 |
| intent | yes | 9 | 9 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 20 items, 0 BLOCKER, 7 HIGH, 10 MEDIUM, 3 LOW.
Adjudicated tally by raw confirmed finding: 29 findings, 0 BLOCKER, 9 HIGH, 16 MEDIUM, 4 LOW.
Every finding keeps its binding grade. An item takes the highest grade among its findings, so H7 holds one HIGH and one MEDIUM finding, and M8 one MEDIUM and one LOW.

Run integrity: lenses 5/5 returned, 0 DIED.
Skeptic batches 5/5 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 2 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and there were 0 duplicates.
Fixes on confirmed findings: 18 judged sound, 1 judged UNSOUND, 10 judged INSTANCE-ONLY (they cure the cited instance and leave its class standing), 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 6 RE-GRADED by the skeptic.
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.

Twins: three refuted findings describe the same defect as a confirmed one, and each is noted beside it: 4 with 17 (M7), 18 with 7 (H6), 21 with 8 (M1). They change no verdict, grade or count. The other same-address pairs are different defects.

## Items

Each address is pinned to the file's blob at the reviewed sha. Three long paths are shortened:

- `REPORT` is `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md@f0daa5fd`.
- `TURNS` is `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv@c9b78096`.
- `SCORE` is `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-3-score.py@8c5aa91a`.

Terms: a *run record* is the build's `RUN.md`, which the driver's `--preflight` writes when a build opens as an unattended run. An *attend record* is the ref `refs/gov/attendance`, which says the owner wants to attend a build. A *unit* with a number alone is a row of the plan in section 5 of the report. None of those units is built yet, so each "red case" is one the follow-up build must observe.

### H1 — HIGH — unit 3 refuses the commit that unit 2 must make (findings 3, 15, 27)

**Where:** `REPORT:134`, unit 3, against `REPORT:133`, unit 2. The order is forced by `tools/unattended/unattended.sh@aac86c6f:7928`, check 6 of `check_authorization`, and `tools/unattended/unattended.sh@aac86c6f:12116`, the clean-tree check of preflight.

**What is wrong:** Unit 2's command "renders, commits the folder and preflights". Unit 3 refuses "a commit for a build with neither a run record nor an attend record". Preflight cannot come first: it refuses when the build's README is not committed at the pinned base, and when the tree is dirty. So the opening commit always exists before any run record. This build shows the order: `01c06ed7ca` holds the folder and no `RUN.md`, and `1305c508ae` adds it. The report names no exemption, and design B in file 1 states the same rule.

**Consequence:** Built as written, no unattended build can be opened, and the refusal tells the agent to run the very command it refuses. The builder would have to bypass the hook or invent an exemption nobody reviewed, and a loose one lets the attended openings through again. Unit 3's red case, "the opening history of any build in file 2", is also red for a correct opening.

**Fix (3: judged INSTANCE-ONLY, so this is the skeptic's class-level fix; 15 and 27: judged SOUND, and contained in it):**

- Define the paths an opening may write once: the new build folder, the generated indexes and regions, and the registry row. Unit 1's preflight and unit 3's refusal both read that definition.
- Admit a commit that adds the build's README and stays inside that set. Refuse the build's next commit while the index holds neither `RUN.md` nor an attend record.
- Run the check before the function's early return for an unbound run (H2), and repeat it at the push, since a `--no-verify` commit never reaches the hook.
- Correct design B's one-line mechanism where the report restates it.

Finding 3's own proposal admits only a commit that adds the build folder, so it cures the cited instance alone. A real opening also writes `memory/LIVE.md` and the ledger.

**Left-shift gate:** `unattended kit gate`, two arms on one fixture with unit 3's refusal armed: unit 2's command completes, and a second commit with no record is refused. The class is recorded as `remedy-offered-before-the-check-that-refuses-it`.

The harness merged finding 6 into finding 3 as a duplicate.

### H2 — HIGH — the seam unit 3 names is never reached for the builds it must refuse (finding 26)

**Where:** `REPORT:134`, the Where cell. The code is `.githooks/commit-msg@d89f854d:136` and `tools/unattended/unattended.sh@aac86c6f:20594`.

**What is wrong:** Unit 3 puts its refusal in `check_commit_message`. The `commit-msg` hook starts the driver only when a tracked `RUN.md` names the branch: line 136 leaves the block when none does. `check_commit_message` then repeats the test and returns 0. A build with no run record is exactly the case where both stop. The plan never mentions the hook, or the start-up cost its narrowing avoids (`TOOL-aTrimmedHook-3`).

**Consequence:** The unit that enforces the recommended design never fires on a real commit, while an arm that calls `--check-commit` directly could be made green.

**Fix (judged SOUND by the skeptic):** Add `.githooks/commit-msg` to unit 3's Where cell and say how the narrowing changes. One way is to start the driver also when a staged path lies under `builds/<slug>/` and that folder has no `RUN.md`. Require the red case through a real `git commit` with the hook installed, not through a direct `--check-commit` call.

**Left-shift gate:** `unattended kit gate`, with an arm that makes a real commit through the installed hook. The class is `armed-but-unreachable-rule`.

### H3 — HIGH — an owner who asks in the app to attend still gets a build that lands itself (finding 2)

**Where:** `REPORT:133`, and the "never used" row at `REPORT:73`. The writer is `write_attendance` at `tools/runtime/lifecycle.py@d37397c7:571`, and its proof is `check_terminal_proof` at `tools/runtime/profile.py@162fe447:108`.

**What is wrong:** In the plan, only an attend record stops a build from landing itself. `write_attendance` prints a proposal and exits 2 unless stderr is an interactive console, which an agent's shell does not have. So the desktop-app sessions the report studied cannot write the record, and the report says only that it was "never used". Units 2 and 3 decide on the record, unit 4 decides on a quoted owner line, and the plan does not say which one wins.

**Consequence:** It fails open, against the owner's explicit words. An owner who types "I want to attend this build" gets no record, the front door reads that as unattended, and the build merges and pushes. That breaks the plan's own Done clause: "A build the owner asked to attend still stops where it does today."

**Fix (judged SOUND by the skeptic):** Name one authority for the posture and one reader. Either the front door honours a verified owner quote as the request to attend, or it stops, prints the exact terminal command and opens no run until the record exists. Add a red case to unit 2: the owner asks in chat to attend, no ref exists, and the build must not open as a run. Correct line 73 to say why the record was never used. Settle this together with H4, whose corrected fix rules out deciding the posture from brief text.

**Left-shift gate:** `unattended kit gate`, with that red case. The class is `policy-value-with-no-route`: a value the owner can want and no path in the app can set.

### H4 — HIGH — unit 4's check does not read the briefs it is meant to stop, and would accept their quote (finding 16)

**Where:** `REPORT:135`. The seam is `check_prompt_brief` at `tools/unattended/unattended.sh@aac86c6f:7706`.

**What is wrong:** Unit 4 says "attended" counts only beside a quoted line the owner typed, and places the test in "the brief check of the same driver". That function returns 0 unless the build is in prompt mode, and 18 of node a's 19 builds carry no authorization line. The test itself would also pass. All nine sessions of 23 December received "one attended build" in their first user turn, sent by another session. The brief of aNarrowedTick quotes it as a `> ` line under `## The prompt`, so matching the quote to the session's transcript succeeds.

**Consequence:** Unit 4's named red case does not go red for the aNarrowedTick brief. The route by which the attended posture spread to nine builds stays open while the plan reports it closed.

**Fix (the finder's fix was REJECTED; this is the skeptic's corrected fix):** Decide the posture only from an attend record written on the owner's path, never from brief text, in a named function that runs in every authorization mode. If a quote is accepted as evidence for that record, require that the matched turn was not sent by another session, and accept an owner's own first message. Where the sender cannot be told, the build stays unattended. Red case: aNarrowedTick's brief as committed. Green case: an owner's first message asking to attend.

**Left-shift gate:** `unattended kit gate`, with those two cases in slug mode and in prompt mode. The class is `armed-but-unreachable-rule`.

### H5 — HIGH — a fifth lock: the login the owner is asked to mint never reaches an act (finding 1)

**Where:** `REPORT:153`, the owner's acts, and "Four locks on the driver" at `REPORT:82`. The code is `tools/runtime/preflight.py@1715049f:63`, `tools/runtime/launch.py@8960caac:300`, `tools/runtime/act.py@ed828124:189` and `tools/runtime/supervise.py@5f609ef5:553`.

**What is wrong:** Lock 3 is to be opened by `claude setup-token`, whose token is read from `CLAUDE_CODE_OAUTH_TOKEN`. The environment built for an act keeps only an allowlist that omits that name. The one function that puts the credential back, `run_with_credentials`, runs only when `launch_act` is given `start`, and `build_act_launch` calls it without. Every act the supervisor starts goes that way, and so does the session executor's `build_handed_act` at `tools/runtime/supervise.py@5f609ef5:613`. The report also does not say where the token goes. `help/runtime.md` documents the reference `act_setup_token` in gov's secret store.

**Consequence:** The owner would mint a long-lived credential and register the tick, and every act would still use the expired shared login. With no place named, the owner may also leave a live secret in an environment variable or a file. Stage 2 item 4 would show the fault only after the owner has acted.

**Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Resolve the credential once for every starter of a `build_act_launch` result: the supervisor's launch and `build_handed_act`. Red first on each path: a stub `claude` records whether the token arrived. List the lock in section 3. Have the owner's act name the secret reference `act_setup_token` in the home that `runtime.secret-home` names. The finder's proposal, which changes the supervisor's launch only, cures the cited instance alone.

**Left-shift gate:** `runtime selftest`, with the stub case on both paths. The class is `invariant-held-on-one-admission-path`.

### H6 — HIGH — unit 6 hosts acts in stage 1 that cannot build a unit until stage 2 (finding 7)

**Where:** `REPORT:137`, unit 6, against `REPORT:148`, stage 2 item 1. The code is `tools/runtime/supervise.py@5f609ef5:543`.

**What is wrong:** Unit 6 hosts a build through `run.py --host-act` once `preset-session-id` is measured. A hosted act gets the same one-sentence task that the report calls lock 4, and that sentence is replaced only in stage 2. Replacing the sentence would not be enough either. The minted call holds no `specPath`, `briefPath` or `facts`, `tools/runtime/act-binding.js` refuses a call that adds them, and `unattended-unit.js` stops when a builder role arrives without `facts`.

**Consequence:** Unit 6 would pass on the mint alone and leave hosted acts that cannot do their work. That is the condition on which design A "loses alone".

**Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Cut unit 6 to the honest "who drives" line and move hosted minting to stage 2. There, have the minted call carry the harness's own inputs (`unitId`, `specPath`, `briefPath`, `facts`) inside its args-sha, and the rendered work order in `text`. Its check must run one hosted harness call past `act-binding.js` and the harness's argument checks, not only observe a mint. The finder's proposal cures the cited instance alone: its first option, moving the work order ahead of unit 6, still leaves the harness without its inputs.

**Left-shift gate:** `runtime bindings fixtures`, with a case that runs a hosted call through to the harness's argument checks. The class is `step-depends-on-a-later-build`.

Twin: refuted finding 18 names the same ordering fault. It was refuted because the exposure it claimed, for the supervisor, is not established while the tick is unregistered.

### H7 — HIGH — "the whole fix in one observation" was measured on a branch real runs seldom take (findings 20, 9)

**Where:** `REPORT:123`. The probe is `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-4-door-probe.sh@93b7268e:28`, and the guard is `tools/runtime/stop-guard.js@3d8bf14e:361`.

**What is wrong:** The probe sends the stop guard a payload with `background_tasks: []`. The guard allows any stop with a background task running, before it counts refusals and before it refuses. The real logs show how often that happens:

| Run | Allowed, `background-tasks` | Refused | Allowed, `blocks-exhausted` |
|---|---|---|---|
| dWellOiledMachine | 3024 | 6 | 88 |
| dFurnishedOrders | 328 | 3 | not stated |

This run's own log had 3 stops, all allowed for that reason. The report cites the first log for the 6 and the 88, and never mentions the 3024.

**Consequence:** The report overstates how firmly a run is held, and points the repair at unit 7, renewed refusals, alone. An opened run with any background task can still end its turn. The allowance is deliberate, because a finishing task wakes the session, so most of these stops are not stalls.

**Fix (20 and 9: both judged SOUND by the skeptic):**

- Add a second payload to the probe with a non-empty `background_tasks`, and report that it is allowed.
- Print the full counts by decision and reason in `counts.sh`.
- Withdraw "the whole fix", and list the allowance under "What still stops a real run" with its counts.
- Say what brings a run back when its stop is allowed for a background task: plan a unit for it, or name it under "What the plan does not fix".

**Grades:** 20 is HIGH and 9 is MEDIUM, as bound. Finding 9 was lowered because the allowance is deliberate.

**Left-shift gate:** no leg grades a research probe. File the new class `probe-skips-the-live-branch`: before a probe's result is called the fix, count which branch the real log takes.

### M1 — MEDIUM — stops are given by posture with no denominator (finding 8)

**Where:** `REPORT:133` as cited. The counts are in the table at `REPORT:29`, and the lead claim is `REPORT:10`.

**What is wrong:** File 2 holds 3 sessions opened as runs and 21 attended. The report never gives that split.

| Opened as | Sessions | Stops | Hours | Stops a session | Hours a session |
|---|---|---|---|---|---|
| run | 3 | 25 | 56.9 | 8.3 | 19.0 |
| attended | 21 | 92 | 288.5 | 4.4 | 13.7 |

**Consequence:** The owner is offered a design that opens every build as a run, and is not told that the runs stopped more often per session. The three runs were large builds, so this does not overturn the recommendation.

**Fix (judged SOUND by the skeptic):** Add sessions, stops a session and hours a session beside the table in section 2, with the build-size confound stated. Say in section 8 that the 82-turn figure is an upper bound: it assumes a run never turns a landing stop into a red, owner-only or parked stop.

**Left-shift gate:** `score.py` prints the denominators, so the counts are never quoted without them. The class is `rate-quoted-without-its-denominator`.

Twin: refuted finding 21 rests on the same sums. It was refuted because it inferred that the data point against the diagnosis. Its skeptic measured by elapsed time instead: about 0.10 stops an hour for runs against 0.16 for attended sessions. That figure belongs beside the per-session one when the confound is stated.

### M2 — MEDIUM — the ten turns that put design F ahead of B have no mechanism (findings 12, 19, 28)

**Where:** `SCORE:22` and `REPORT:109`.

**What is wrong:** The model lists a class for a design "only where the mechanism in its comment exists in that design". The F1 entry adds four classes of stops inside runs with no comment, and the report maps none of them to a unit. They hold rows 3, 6, 11, 17, 21, 27, 50, 123, 124 and 126 of file 2: 10 turns and 11.9 h, the whole gap between B (72) and F at stage 1 (82). The transcripts show what those rows were:

- Rows 3, 6, 11 and 27 are orphan or wedged processes the run would not kill.
- Row 17 is a landing blocked on slow suites the owner had declined.
- Row 21 is the parked question the report itself marks as already fixed.
- Row 50 is a preflight wiring refusal (M9).
- Rows 123 and 124 came after the run was marked landed, and row 126 concerns another session's landing.

**Consequence:** The headline "82, 70%" and the margin of F over B are unsupported. F keeps its rank and its losing condition stays unmet, since B alone gives 72.

**Fix (all three judged SOUND by the skeptic):** Give each F1 class the unit that answers it, in the comment, and drop every row no unit answers. Rerun file 7 and restate line 109, "stage 1 removes 82 of the 91" included. Rest the case for F over B on the driver repairs the replay showed, not on turns. If none of the ten maps to a unit, the model gives 72 turns at stage 1 and 81 after stage 2.

**Left-shift gate:** `score.py` exits non-zero on a class with no mechanism text, by making each answer a pair of class and mechanism. The class is `rule-stated-with-no-check-that-fails`.

The harness merged finding 22 into finding 28 as a duplicate.

### M3 — MEDIUM — design D is scored for stops the report says it cannot remove (findings 11, 32)

**Where:** `SCORE:19` and `REPORT:107`.

**What is wrong:** D is given B's three attended classes with no mechanism comment, and prints 72 turns and 264.1 h. The verdict in the same row is "neither unit opens a run". By the model's rule D answers none of them.

**Consequence:** "72 at most" makes D look as effective as B and only late. D loses either way.

**Fix (11: judged SOUND; 32: judged INSTANCE-ONLY, so this is the skeptic's class-level fix):** Score D as an empty set with the reason in its comment, and name a mechanism for every entry of `ANSWERS`, F1's included (M2). Regenerate file 7. Correct the D row, the sentence at `REPORT:99` that B and D score the same, and the matching "as B and D do" in section 4 of the spec. Finding 32's own proposal changes D alone.

**Left-shift gate:** the same check in `score.py` as M2. The class is `rule-stated-with-no-check-that-fails`.

### M4 — MEDIUM — the largest class holds waits that were not for "land it" (findings 13, 23, 30)

**Where:** `TURNS:36`, which is row 34, and `REPORT:31`.

**What is wrong:** Several rows are classed `landing` although the session's last message was waiting for something else, or for more than that. The transcripts contradict or qualify these:

| Row | Minutes | What the session last said |
|---|---|---|
| 34 | 386 | landing is blocked on the owner's `packet.py --repin`, bar red |
| 150 | 868 | "nothing of mine left to push"; not a stop |
| 90 | 728 | its commit is handed to the session preparing the push |
| 136 | 1098 | its sha is sent to the landing session, which will merge |
| 95 | 788 | the starting session "is merging it"; two red checks could stop the push |
| 2 | 92 | asks for the typed `slow suites:` line |
| 141 | 57 | the push is queued for the landing slot |
| 149 | 17 | asks first for the slow-suites line; landing is a later yes |
| 93, 98, 99 | 1494 | mixed: the owner's go was awaited, and `leak shapes` was still red |

Finding 30 also named row 151. The skeptic found that row correctly classed. File 12 compares time, session and wait only, so no instrument can catch a wrong class.

**Consequence:** These rows hold 92.1 h of the class's 200.1 h, and designs B, D and F are credited with all of it. The 76%, 80% and 82% hour figures are too high. The 92.1 h is an upper bound on the error, since three rows are mixed. The order of the designs survives: the report already tested it with half of this class struck out.

**Fix (all three judged INSTANCE-ONLY; this is the skeptics' class-level fix):** Re-read the session's last message before every stop row, not only the rows named here, and record what it asked for in a new column. Class each row by that message, and mark the rows where both a red and the owner's word were awaited. Add any new class, such as the landing-slot queue, to the score's stop or not-a-stop set explicitly. Rerun file 3, restate file 7 and the figures in sections 2 and 4, and state the classing rule in section 8. Each finder's own row list cures only the rows it names.

**Grades:** all three are MEDIUM, as bound. Finding 23 was lowered from HIGH because the order holds.

**Left-shift gate:** file 12 fails on a stop row whose "last message asked for" cell is empty. File the new class `stop-classed-by-its-reply`.

### M5 — MEDIUM — the Authority measure is promised and never reported (finding 5)

**Where:** `REPORT:108`, and the measure at `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-1-designs.md@053b7983:15`.

**What is wrong:** File 1 holds every design to "What the design lets a session do that nobody authorized". Section 4 gives no result for it. It counts unauthorised pushing against E alone ("silence would authorize a push"). B and F share the property: no attend record means unattended, and the opened run holds the mandate to land.

**Consequence:** The owner chooses from a table that leaves out the main security cost of the winner. The effect is contained, because the standing policy already reads unattended, section 6 asks about landing with no last look, and E also loses on its deadline.

**Fix (judged SOUND by the skeptic):** Add an Authority column for all six designs. For B, D and F, state that a folder a session wrote, with no attend record, gains the authority to merge and push. Say what bounds it, for example a landing mandate that needs the owner's request quoted and matched against the transcript. Then compare E on the same footing.

**Left-shift gate:** no leg reads a trial's measures. The checklist entry is `record-omits-a-figure-its-spec-names`: every measure the design file declares has a column in the result table.

### M6 — MEDIUM — the stop guard's bound is per run and session, not per run (finding 10)

**Where:** `REPORT:62`, against `tools/runtime/stop-guard.js@3d8bf14e:341`.

**What is wrong:** The report says "six refusals for a run's whole life". `measureBlocks` counts only the lines of the current session, and the guard's own message says "per run and session". dWellOiledMachine ran out because one session held it throughout. A resume under the same session id gets no fresh refusals; a new session id does.

**Consequence:** Unit 7 is specified from a bound that does not exist. Its author could miss that a new session already renews it. Unit 7 still has a real case: one long session.

**Fix (judged SOUND by the skeptic):** Say "six refusals per run and session, and dWellOiledMachine was one session for 17 days". State in unit 7 whether renewal on commit adds to the per-session reset or replaces it.

**Left-shift gate:** none fits a report's prose. The checklist entry is `restated-rule-drops-its-other-arms`. Unit 7's fixture should include a second session id.

### M7 — MEDIUM — check 89 is misdescribed, and unit 1 names the wrong function (finding 17)

**Where:** `REPORT:121` and `REPORT:132`. The code is `read_audit_ask_record` at `tools/unattended/unattended.sh@aac86c6f:7516`, `check_branch_carried` at `tools/unattended/unattended.sh@aac86c6f:7868` and `check_authorization` at `tools/unattended/unattended.sh@aac86c6f:7918`.

**What is wrong:** The report says check 89 takes a `spec-audit:` line "only from the default branch". In prompt mode the driver already admits it when the prompt record quotes the owner asking. aLapsedWaiver was refused because it has no `authorized-by:` line, so on the local anchor it met the slug-mode branch, which always refuses. Unit 1 places the change in `check_branch_carried`, which holds check 114 only.

**Consequence:** A builder could write a second reader beside the one that exists. Extending the existing reader to slug mode alone also leaves the red case red. It reads `> ` lines under `## The prompt` against a closed phrase set, while aLapsedWaiver's ask is the answer "Yes, review the specs (Recommended)" under `## Owner confirmation`.

**Fix (judged SOUND by the skeptic):** Correct the table row. Restate unit 1 as: extend the prompt-mode admission to a slug README on the local anchor, and have `read_audit_ask_record` also read the quoted answer under `## Owner confirmation`, recognising its wording. Name `check_authorization` and `read_audit_ask_record` as the seams.

**Left-shift gate:** `unattended kit gate`, with aLapsedWaiver's opening as the red case. The class is `restated-rule-drops-its-other-arms`.

Twin: refuted finding 4 makes the same point about check 89. It was refuted on its central claim, that the red case could never turn green.

### M8 — MEDIUM — several figures name no instrument (findings 24, 33)

**Where:** `REPORT:62`, `REPORT:55`, `REPORT:85`, `REPORT:89` and `REPORT:93`.

**What is wrong:** The build's README and scope item S6 say every figure names what produced it. These have no kept output:

- "9 h idle in all, 102 min the longest". File 14, cited there, prints refusals and allowed stops only.
- "In nine of those the folder says the landing waits for the owner".
- "Three builds met this on 25 and 26 December".
- The live call behind locks 2 and 3, with its `OAuth session expired` error.
- The dry run of the tick, "stopped after 20 minutes".

**Consequence:** A reader cannot test the claim that the 88 allowed stops cost little, nor lock 3, nor the reason given for not registering the tick now. The main diagnosis does not rest on them.

**Fix (both judged INSTANCE-ONLY; this is the skeptics' class-level fix):** Sweep every figure in the report. For each one, have `counts.sh` derive it and rerun file 14, or keep its raw output as a file, or mark it as observed by hand with no record. The finders' proposals cover only the figures they list.

**Grades:** 24 is MEDIUM and 33 is LOW, as bound. Finding 33 was graded on traceability alone.

**Left-shift gate:** no leg reads a report's figures. The checklist entry is `observed-by-claim-no-arm-discharges`.

### M9 — MEDIUM — the replay hides an opening refusal that really happened (finding 29)

**Where:** `REPORT:120` as cited, and the disclosure at `REPORT:193`. The stub is `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-4-door-probe.sh@93b7268e:25`.

**What is wrong:** The replay sets `WIRING_CHECK` to `true` and turns run claims off. The report says only that a clone cannot satisfy them. Row 50 of file 2 is a session started with `/unattended dFurnishedOrders` whose dialog reads: "The dFurnishedOrders run can't start: preflight fails its wiring check because main's committed hook table is out of date." No unit of the plan covers it.

**Consequence:** Once every build opens as a run, any landing that leaves the hook table unrendered stops every opening on the owner. The plan's "no owner turn" acceptance would fail on it. It needs that landing to happen first, so the effect is contained.

**Fix (judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Name both stubbed checks beside the replay table as refusals the probe could not see, citing row 50 for the wiring check. In the plan, give a failed wiring check a path that needs no owner: admit the re-rendered `.claude/` files in unit 1's branch-carried check, or land them first as their own commit. Add a red case with a stale committed hook table, and run the acceptance opening with neither check stubbed. The finder's proposal covers the wiring check alone.

**Left-shift gate:** `unattended kit gate`, with the stale hook table as the red case. The class is `fixture-lacks-a-gate-the-consumer-has`.

### M10 — MEDIUM — the answer about dClosedLoop leaves out the deferred specs that edit the front door (finding 31)

**Where:** `REPORT:14`, and the unit map at `REPORT:69`.

**What is wrong:** The report says retiring the two Skills "would remove names". `PLAY-dConvergedCharter-17` S4 also re-points the hand-off that section 2 blames, step 5 of the kickoff Skill, to `run.py <slug>`. Two more deferred units edit the same file and have no map row, although the map claims to cover the retirement of the attended route: `PLAY-dConvergedCharter-16`, which moves the kickoff engine out of the Skill, and `TOOL-dRankedPlan-8`.

**Consequence:** The owner asked whether the relevant part is unbuilt, and the answer hides that part of the front-door rework is already specced there. Units 2 and 4 would edit the same Skill text unaware of it. The causal conclusion stands, since none of these units opens a run record.

**Fix (judged SOUND by the skeptic):** Keep the conclusion and state it accurately: unit 17 of dConvergedCharter re-points step 5 to `run.py`, which still opens no run and leaves the "go" stop. Add map rows for `PLAY-dConvergedCharter-16` and `TOOL-dRankedPlan-8`. Name the overlap of stage 1's units 2 and 4 with those specs.

**Left-shift gate:** none fits. The checklist entry is `comment-claims-a-complete-list`: before a map claims its population, grep the deferred specs for the file it blames, here `skills/session-kickoff/SKILL.md`.

### L1 — LOW — `counts.sh` reads HEAD by default and its output names no revision (finding 14)

**Where:** `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-13-counts.sh@3e2b9c3c:5`.

**What is wrong:** At the reviewed commit it prints 20 builds, 1 with a run record and 2 with an authorization line, because it now counts this build. File 14 and section 1 say 19, 0 and 1, which reproduce only with `04dc1950eb` as the argument.

**Consequence:** A reader checking the lead figure gets a mismatch. The report's header does give the revision, so the figure is correct and recoverable.

**Fix (judged SOUND by the skeptic):** Print the resolved revision first, make `<rev>` required, and record the command with `04dc1950eb` beside file 14.

**Left-shift gate:** the script's own usage refusal when `<rev>` is missing. The class is `compare-sides-read-a-moving-ref`.

### L2 — LOW — the turn check exits 0 on two failures its criterion names (finding 25)

**Where:** `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-12-owner-turns.py@0148d4fd:81`.

**What is wrong:** AC1 is red when a build session's turn is missing from file 2 or a wait is off by more than a minute. The script counts and prints both, and neither reaches its exit code.

**Consequence:** A rerun trusted by its exit code would certify a wrong file 2. No recorded verdict was wrong, because the ledger graded AC1 from the printed counts. The skeptic lowered the grade from MEDIUM for that reason.

**Fix (judged SOUND by the skeptic):** Add `or off` to the exit condition. Exit non-zero for any `extra` folder outside a named exclusion list that holds the main checkout, with its reason. See it red once with a wait altered by 5 minutes and once with a row removed.

**Left-shift gate:** the script itself, once both conditions exit 1. The class is `criterion-asserts-what-its-own-command-cannot-show`.

### L3 — LOW — the map says `run.py` holds no reader of the attendance policy, and it does (finding 34)

**Where:** `REPORT:72`, against `tools/runtime/run.py@02dca664:255`.

**What is wrong:** `write_hosted_announce` calls `step.read_attendance_line`, and `tools/runtime/supervise.py` does the same. Both use the value only to decide what to announce. Preflight has no reader.

**Consequence:** The cell is false as written and could lead the builder of units 2 and 6 to add a second reader. Section 2's narrower statement, that nothing reads the key when a build opens, stands.

**Fix (judged SOUND by the skeptic):** Reword the cell to: "read only to decide whether steps are announced (`run.py#write_hosted_announce`, `supervise.py`); nothing reads it to choose how a build opens".

**Left-shift gate:** none fits a map cell. The checklist entry is `absence-read-from-one-of-several-homes`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=34 confirmed=29 refuted=3 merged=2 unverified=0 blocker=0 high=9 medium=16 low=4 agents=11 out-tokens=132970 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=9 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:153 | high | high | confirmed | Read at the head. LAUNCH_ENV_ALLOW (tools/runtime/preflight.py@1715049f:63) has no CLAUDE_CODE_OAUTH_TOKEN, and derive_act_env keeps only that allowlist plus GOV_SESSION_KIND. launch_act calls run_with_credentials only when `start` is given (tools/runtime/launch.py@8960caac:293-301), and its docstring says that without it no store is read. act.py's build_act_launch calls launch_act with no `start`, and tools/runtime/supervise.py@5f609ef5:1189 then starts that environment. The only other run_with_credentials callers are in preflight.py's own fixture and CLI. A token minted with `claude setup-token` therefore never reaches a supervised act. The report's section 3 and Stage 2 name neither this nor the store reference `act_setup_token` that help/runtime.md documents. Stage 2 item 4 would expose it, but only after the owner has acted. The fix covers the supervisor's launch only: build_handed_act (tools/runtime/supervise.py@5f609ef5:613) starts acts through the same build_act_launch with no `start`. | instance | - | class:invariant-held-on-one-admission-path |
| 2 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:133 | high | high | confirmed | lifecycle.py write_attendance prints a proposal and returns 2 when check_terminal_proof() is None. That proof needs stderr to be an interactive console, which its docstring says an agent's shell lacks. Section 3 of the report only says the owner's request to attend was 'never used'. Units 2 and 3 key on an attend record, while unit 4 keys on a quoted owner line, and the plan never says who can write the record or which test decides. Unit 4 has /build ask for the record first, but the front door reads a missing record as unattended. An owner who asks in chat to attend, with no terminal write, therefore gets a self-landing run, which breaks the plan's own Done clause. The proposed fix names one authority and adds a fail-closed case. | sound | - | class:policy-value-with-no-route |
| 3 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:134 | high | high | confirmed | Check 6 (tools/unattended/unattended.sh@aac86c6f:7928) refuses preflight when no build README is at the pinned BASE, so the folder must be committed before RUN.md can exist. This build did exactly that: 01c06ed7ca at 03:41 has no RUN.md, and 1305c508ae at 03:48 adds it. Unit 3 refuses a commit for a build with neither record and states no exemption, so it refuses unit 2's opening commit. check_commit_message also returns 0 when no live run is bound to the branch (line 20594), and its header says a --no-verify commit never reaches it; the report mentions neither. The fix has the right shape, but its example admits only a commit that adds the build folder. A real opening also writes memory/LIVE.md and the ledger, as 01c06ed7ca did, and unit 1 says it may touch a parent's generated region and the registry row. | instance | - | class:remedy-offered-before-the-check-that-refuses-it |
| 4 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:121 | medium | - | refuted | The central claim, that the red case cannot turn green under unit 1's own rule, is false. aLapsedWaiver's brief at its opening commit 7cd2928ccf quotes the owner asking for the audit under `## Owner confirmation`: 'do you want an independent review of the specs before any code is written? Answer: "Yes, review the specs (Recommended)"'. The finder read only the `## The prompt` quote. Unit 1 says the audit counts when the BRIEF quotes the owner asking, and this brief does. The behaviour does not already exist either: read_audit_ask_record reads only `## The prompt`, applies in prompt mode only, and its regex would not match that answer. The report's row is accurate for this replay, a slug-mode README on the local anchor. It omits the prompt-mode exception and the slug self-authorization guard, but neither makes the unit redundant or impossible. | unsound | two-answers-to-one-question | - |
| 5 | security | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:108 | medium | medium | confirmed | File 1 lists Authority among the measures every design is held to. The section 4 table reports only turns, hours, the losing condition and a verdict, and no per-design Authority result appears anywhere in the report. E is marked down because 'silence would authorize a push'. B and F are credited in score.py's ANSWERS with the 43 attended landing turns because 'the opened run holds the mandate to land', and file 1 says 'No attend record means unattended', so they too land without an owner word. The effect is contained: the owner's standing policy already reads unattended, section 6 asks the owner about landing with no last look, and E also loses on its deadline. The missing comparison is still a real gap in the evidence for the choice. | sound | - | class:record-omits-a-figure-its-spec-names |
| 6 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:134 | high | - | refuted | duplicate of id=3. Both report the same defect at the same line: unit 3 refuses the opening commit that unit 2 must make before preflight can write RUN.md. The facts hold and are confirmed there. This fix's exemption covers the build folder and generated indexes, but leaves out the registry row that unit 1 says an opening writes, so such an opening would still be refused. | instance | - | - |
| 7 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:137 | high | high | confirmed | run_host_act calls write_act_binding with hosted=True, which builds the same one-sentence `text` and adds only `script` and `workflow`. I tried to refute this on the ground that the hosted session drives the harness with its own unit args, and the code rules that out. write_named_call's args hold only item, role, text, schema, act, roles, efforts and, where they apply, returns and done. act-binding.js applies its args-sha rule to hosted calls too, so adding specPath, briefPath or facts is denied. unattended-unit.js throws when roles.builder travels without `facts`. A hosted act minted in Stage 1 therefore cannot build a unit, and the work-order repair comes only in Stage 2 item 1. Unit 6's stated purpose, 'so a hosted act can be minted', would pass on the mint alone. The fix's second option, cutting unit 6 to the honest line, works. Its first option only replaces the sentence, and the hosted harness would still lack its own arguments. | instance | - | class:step-depends-on-a-later-build |
| 8 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:133 | high | medium | confirmed | Recomputed from file 2. Runs: 3 sessions, 25 stops, 56.9 h (8.3 stops and 19.0 h a session). Attended: 21 sessions, 92 stops, 288.5 h (4.4 stops and 13.7 h a session). nifty-jennings alone has 14 stops and 44.9 h. The report gives no sessions-by-posture denominator anywhere. Section 8 says only that the scores 'do not predict how many new kinds of stop appear', which does not tell the owner that the observed run rate was higher. Graded medium, not high: the report does say 25 stops fell inside runs and lists their causes, only 1 of those 25 is a landing stop, and the build-size confound means the rate does not overturn the recommendation. The fix adds the missing figures with the confound and states the upper bound, which cures it. | sound | rate-quoted-without-its-denominator | class:rate-quoted-without-its-denominator |
| 9 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:123 | high | medium | confirmed | checkStop returns allow/background-tasks when backgroundTasks > 0, before the knob, exhausted and block branches. The probe's stop payload hardcodes background_tasks:[]. I re-counted the sidecars: dWellOiledMachine has 3024 background-tasks allows against 6 blocks, and dFurnishedOrders has 328 against 3 (2 run-open, 1 landing-unstamped). The report cites the first log for the 6 and 88 only, never mentions this allowance, and calls the replay 'the whole fix in one observation'. Row 68's prior message does show work still running while it asks for a yes or no; I did not re-read the other rows named. Graded medium because the allowance is deliberate in the guard: the harness re-invokes the session when a task completes, so most of the 3024 are not stalls. The omission overstates how firmly a run is held. The fix's extra probe arm, disclosure and explicit plan or non-plan cure it. | sound | - | new:probe-skips-the-live-branch |
| 10 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:62 | medium | medium | confirmed | measureBlocks filters on l.session === sessionId, and the guard's own note says 'at most N times per run and session', so 'for a run's whole life' is wrong. The dWellOiledMachine log holds exactly one session id, which is why its six ran out. One part of the claim is loose: the file header says the count persists across resumes, so a resume under the same session id gets no fresh refusals; only a new session id does. Unit 7 still has a real case (a long single session), so the effect is contained to its premise. The fix wording is accurate. | sound | - | class:restated-rule-drops-its-other-arms |
| 11 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-3-score.py@8c5aa91a:19 | medium | medium | confirmed | The score.py docstring says a class is listed 'only where the mechanism in its comment exists in that design'. D's row lists the three attended classes with no comment, while the report's verdict on D is 'neither unit opens a run' and section 1 says retiring the Skills 'would not open a run'. By the report's own finding D answers none of them, yet it prints 72 turns and 264.1 h, and the text says B and D 'score the same'. 'At most' softens this but does not make the model follow its rule. D loses either way, so the effect stays in the comparison column. An empty set with the reason, plus file 7 and the prose corrected, cures it; F does not derive from D. | sound | - | class:rule-stated-with-no-check-that-fails |
| 12 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-3-score.py@8c5aa91a:22 | medium | medium | confirmed | F1 adds (run, run-should-have-decided), (run, landing), (run, design-question) and (run, next-step) with no mechanism comment, against the file's own rule. The rows are 3, 6, 11, 17, 21, 27, 50, 123, 124 and 126: 10 turns, and 276.0 - 264.1 = 11.9 h, the whole gap between B and F1. The transcripts before rows 6 and 11 show a run held by wedged ps or awk processes it was not allowed to kill, and no stage 1 unit addresses that. Row 21 is the parked question the report itself says dSettledFork already fixed. Units 5 and 7 could plausibly answer some of the rest, but nothing maps them. The design order survives, so medium. Mapping each row to a unit, dropping the unmapped ones and restating 82 and 91 cures it. | sound | - | class:rule-stated-with-no-check-that-fails |
| 13 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv:36 | medium | medium | confirmed | I read the transcripts. The message before row 34 says 'Landing is still blocked on the owner's packet.py --repin' and 'bar RED at --land (spec-tokens pin arm; owner re-pin owed), nothing pushed', so 'landing' is the wrong class. Row 93 ends 'RED 8 of 131 ... leak shapes still red'. Row 98 lists the owner's go, but also a merge and green full gates still owed, with leak shapes red. Row 99 ends 'leak shapes still red'. The four rows total 1880 min, 31.3 h, all credited to B and F. Rows 93, 98 and 99 are mixed (the owner's go was also awaited), so row 34 is the certain misclass. The design order survives. The fix re-reads only the four cited rows, but the message before row 95 has the same shape ('Two red checks could stop the push', leak shapes red in eight runs), so others of the class would stand. | instance | - | new:stop-classed-by-its-reply |
| 14 | correctness | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-13-counts.sh@3e2b9c3c:5 | low | low | confirmed | Re-ran it. With no argument it prints 'node a ... 20 builds · 1 with a run record · 2 with an authorization line'; with 04dc1950eb it prints 19, 0 and 1, as file 14 records. File 14 names no revision, and the script defaults to HEAD. The report's header does say 'Read at 04dc1950eb', so the figure is recoverable and correct at its stated revision: a reproducibility nit. Printing the revision, requiring the argument and recording the command cures it. | sound | - | class:compare-sides-read-a-moving-ref |
| 15 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:134 | high | high | confirmed | Report unit 2 says its command 'renders, commits the folder and preflights'. Unit 3 refuses any commit for a build with neither a run record nor an attend record, and names no exemption. The driver forces the opening commit to come first: check_authorization runs `GIT show "$base:$rel"` and fails 6 when the README is not committed at BASE, and verb_preflight calls check_clean (line 12116), which fails 2 on a dirty or untracked tree. This build shows the same order: 01c06ed7ca carries the folder with no RUN.md, and 1305c508ae adds it. File 1's design B states the same rule ('the first commit for a build folder needs a run record'), so no exemption is written there either. Built as written, unit 3 refuses unit 2's commit. The fix's first form, plus its fixture criterion, removes the conflict and still refuses the following commit. | sound | remedy-offered-before-the-check-that-refuses-it | class:remedy-offered-before-the-check-that-refuses-it |
| 16 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:135 | high | high | confirmed | check_prompt_brief returns 0 at once unless AUTH_MODE is `prompt`. File 14 has 18 of 19 node-a builds with no authorization line, and aNarrowedTick's README has none, so 'the brief check of the same driver' never reads those briefs. I scanned the nine fix-* transcripts of 23 December: 'one attended build' is in the first user turn of all nine. aNarrowedTick's brief quotes it as a `> ` line under `## The prompt`, so matching the quote to the session's transcript would succeed. The brief's prose does say a session relayed the words, but the plan names no rule that reads that. Fix: deciding from an attend record is right. The fallback that refuses any quote matching a session's first message would also refuse an owner who asks to attend in their own opening request, which is the ordinary way to ask. | unsound | - | class:armed-but-unreachable-rule |
| 17 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:121 | medium | medium | confirmed | check_authorization already admits a prompt-mode `spec-audit:` line when read_audit_ask_record finds the owner's ask in the prompt record at BASE (owner ruling 2026-10-05). So the table's 'check 89 takes that line only from the default branch' is false in general. aLapsedWaiver has no `authorized-by:` line, so it meets the separate local-anchor slug branch, which refuses unconditionally. Unit 1's named seam, check_branch_carried, holds only check 114; both check 89 sites are in check_authorization. The reader takes only `> ` lines under `## The prompt` that match SPEC_AUDIT_ASK_RE. aLapsedWaiver's ask is `Answer: "Yes, review the specs (Recommended)"` under `## Owner confirmation`, so it matches neither the section nor the phrase set. Contained, because a builder reading check 89 would find the existing reader. The fix names the right functions; reading that answer also means recognising its wording, which the finding states. | sound | - | class:restated-rule-drops-its-other-arms |
| 18 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:137 | medium | - | refuted | The code facts hold: one build_act_launch serves both paths, and the work order is the sentence at tools/runtime/supervise.py@5f609ef5:543. The claimed exposure is not established. A supervisor starts only when `hosts.py ready` finds the node tick registered, and the report keeps that closed through stage 2: 'The owner's acts, at the end of this stage and not before: register `gov-resume-tick`' and the lasting login. Locks 1 and 3 therefore stay shut until the rendered work order (stage 2 item 1) exists, so unit 6 does not remove the only protection. I found no record of a node with the tick registered. The finding also misquotes the report, which says registering today 'would not help', not that it is harmless. | sound | - | - |
| 19 | seams | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-3-score.py@8c5aa91a:22 | medium | medium | confirmed | In score.py, F1 adds four `run` classes with no mechanism comment, although the docstring requires one. They hold 10 turns: 6 run-should-have-decided, 1 landing, 3 design-question, 0 next-step. The ANSWERS row itself was in the base, but this diff adds the report's 'F 82, 70% at stage 1' and the unit list those turns must map to, so the unsupported figure arises here. Row 21 is counted in F1 while the report marks that stop 'fixed by dSettledFork, 20 December'. Rows 3, 6 and 11 are about orphan processes, and none of the seven units touches that. Row 126 is 'Push it now' after 311 minutes, with no unit named. Contained: B alone gives 72, so F keeps its rank and its losing condition is still not met. The fix cures it. | sound | - | class:rule-stated-with-no-check-that-fails |
| 20 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:123 | high | high | confirmed | door-probe.sh builds its Stop payload with `background_tasks:[]`. checkStop returns allow/`background-tasks` before it reads the block count or reaches `run-open`. I counted the real logs. dWellOiledMachine: 3024 background-tasks, 88 blocks-exhausted, 6 run-open. dFurnishedOrders: 328 background-tasks, 2 run-open, 1 landing-unstamped. This run: 3 of 3 background-tasks. So the refusal the report calls 'the whole fix in one observation' was measured on the branch real runs almost never take, and the report never mentions the background-task allowance. counts.sh prints only the refusals and the blocks-exhausted count. A finishing task normally wakes the session, so not every such stop is a stall, but the conclusion is overclaimed and points the follow-up at unit 7 alone. The fix covers the probe, the counts and the claim. | sound | - | new:probe-skips-the-live-branch |
| 21 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:10 | high | - | refuted | The raw sums reproduce: run 25 turns, 56.9 h, 3 sessions; attended 92 turns, 288.5 h, 21 sessions. The inference that file 2 'points the other way' does not. Per-session counts mislead because the three run sessions are far longer. I measured each session from the start of its first wait to its last turn: runs span 253.8 h and attended sessions 558.3 h. That is about 0.10 stops per hour and 22% of the span stopped for runs, against about 0.16 and 52% for attended sessions, which supports the report. The classes B removes are 72 of 92 attended stops but only 4 of 25 run stops (landing 1, design-question 3, next-step 0). The report prints those run rows in section 2, so an output that could have refuted the claim is shown. Section 8 also says the scores 'do not predict how many new kinds of stop appear once every build is a run'. | sound | - | - |
| 22 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-3-score.py@8c5aa91a:22 | high | - | refuted | duplicate of id=28. The claim itself is true. score.py's F1 entry adds (run,landing) and (run,design-question) with no mechanism comment. The tsv has exactly four such rows (50, 123, 124, 126), all from magical-burnell-7d2738. The transcript has row 50 asking how to get past a preflight wiring refusal before the run existed. The stop log first reads `terminal` at 2026-12-24T22:50:41Z, before rows 123, 124 and 126. Row 126's last message says another session is ready to land. All four rows and the same uncommented F1 entry are inside id 28's ten rows. The fix names only two of the four classes to drop, but its step 'write the answering unit beside each remaining F1 class' reaches the other two. | sound | - | - |
| 23 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv:36 | high | medium | confirmed | I read the last assistant message before each turn. Row 34: 'the fix is the owner's: run packet.py --repin', and the next rows (36, 37) are classed owner-only-act for the same act. Row 150: unit 2 dropped, 'nothing of mine left to push'. Row 90: the fold is committed and the state is handed to the session preparing the push, with no ask to the owner. Row 2: asks for the typed `slow suites:` line. Row 141: the push is queued for the landing slot and the session is watching it. The minutes sum to 2131 (35.5 h of 200.1). File 12 compares only time, session and wait, plus an empty-class test. B, D and F are credited with every (attended, landing) row, so their hour shares are too high. The effect is contained: section 8 says one reader classed the turns by hand and that the order holds with half of this class struck out, and 35.5 h is less than half. The fix's reclass list misses rows of the same kind. Row 136 (1098 min) had sent its sha 'to the landing session, which will do the merge', and row 95 (788 min) says the session that started the work 'is merging it'. | instance | - | new:stop-classed-by-its-reply |
| 24 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:62 | medium | medium | confirmed | A grep of the build folder for 102, '9 h', OAuth and '20 minutes' finds the figures only in report lines 62, 89 and 93. counts.sh prints only the refusal count, the dates and the 88 allowed stops. File 9 holds the unmeasured refusal and the stub-minted argv, with no live call and no OAuth failure. The README sets the rule that 'Every figure names the instrument that produced it, and the instrument is kept beside it', and the report does not mark these as hand observations. The effect is contained: the main diagnosis does not rest on them. The fix covers the named figures but leaves another of the class: line 53's 'In nine of those the folder says the landing waits for the owner' is also printed by no instrument, since counts.sh gives only 16, 1 and 14. | instance | - | class:observed-by-claim-no-arm-discharges |
| 25 | verification | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-12-owner-turns.py@0148d4fd:81 | medium | low | confirmed | The last line of main() returns 1 only for `lost`, no transcripts seen or an empty class. `off` and `extra` are computed and printed but never reach the exit code. AC1 requires no wait off by more than a minute and is red when a build session's turn is missing. Severity is low because the docstring states exactly which conditions exit 1, both counts are printed, and the ledger graded AC1 from the printed counts (none off, 14 left out and explained). No recorded verdict was wrong. The fix makes both conditions fail, with a named exclusion for the main checkout's 14 turns. | sound | - | class:criterion-asserts-what-its-own-command-cannot-show |
| 26 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:134 | high | high | confirmed | Read at the reviewed tree. .githooks/commit-msg sets un_named from tracked `**/builds/*/RUN.md` files naming the branch ref, then runs `[ -n "$un_named" ] \|\| break` before `unattended.sh --check-commit`. check_commit_message repeats the same narrowing and does `[ -n "$rel" ] \|\| return 0`. A build with no run record is exactly the case where neither goes further. Unit 3's Where cell names only `unattended.sh#check_commit_message`, and the hook appears nowhere in the plan. A builder following the plan could see a direct `--check-commit` go red while a real commit is never checked. That would mislead the follow-up build at the unit that enforces the recommended design. The fix names the missing seam and requires the red case through a real commit, which also exposes the function's own early return. | sound | - | class:armed-but-unreachable-rule |
| 27 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:134 | high | high | confirmed | Unit 2's text is 'renders, commits the folder and preflights', so the commit comes before the run record. Unit 3 refuses 'a commit for a build with neither a run record nor an attend record' and states no exemption for the opening commit. The order is forced: check_authorization reads `git show "$base:$rel"` and fails check 6 when the README is not committed. This build shows the same order: 01c06ed7ca adds the README with no RUN.md, and 1305c508ae adds RUN.md. As written, unit 3 refuses unit 2's own opening commit, and 'the opening history of any build' is red for correct openings too. The follow-up builder would have to invent the exemption. The fix admits the README-creating commit, refuses the next one without a record, and names both cases to observe. The preflight commit that follows carries RUN.md, so it passes. | sound | - | class:remedy-offered-before-the-check-that-refuses-it |
| 28 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:109 | high | medium | confirmed | In score.py the F1 entry adds four run classes with no mechanism comment, against the docstring's own rule, and the report maps none of them to a unit. The tsv holds exactly the ten rows named, and the score output shows B at 72 and F1 at 82, so they are the whole gain. The transcripts agree. Row 3 is an order to kill two orphan bars. Row 6 is a run held on hung `ps` processes. Row 11 is a wedged process it would not kill. Row 17 is a landing blocked on declined slow suites. Row 21 is the parked question that report line 64 calls fixed on 20 December. Row 50 is a preflight wiring refusal. Rows 123 and 124 came after the run was marked landed. Row 126 concerns another session's landing. The finding does not explain row 27, but its transcript shows a wedged process the run would not kill, the same kind as 3, 6 and 11. The effect is contained: F's losing condition stays unmet at 72 of 117, F still ranks at or above B, and B's own verdict rests on the replay. The fix covers all four F1 classes. | sound | - | class:rule-stated-with-no-check-that-fails |
| 29 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:120 | high | medium | confirmed | Door probe line 25 rewrites WIRING_CHECK to "true". I read magical-burnell's transcript: the dialog of 2026-12-22T00:06:30Z says the dFurnishedOrders run can't start because preflight fails its wiring check on main's stale committed hook table, and row 50 is that dialog's answer. check_wiring in unattended.sh does fail preflight (check 4) on a non-zero probe. The report discloses the stub only at line 193 as something a clone cannot satisfy, never names the refusal that really happened, and no plan unit covers it. Graded medium: it occurs only when a landing leaves the table unrendered, and the winning design does not change. On the fix: it names one stubbed precondition while the same probe also stubs RUN_CLAIMS. A re-render also writes .claude/ files outside the build folder, which the dialog itself warned preflight may refuse on the branch. | instance | - | class:fixture-lacks-a-gate-the-consumer-has |
| 30 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:31 | medium | medium | confirmed | Transcripts read. Row 150: the last output (2026-12-25T08:37) says 'Nothing from this session is still running', 'nothing of mine left to push', and unit 2 was dropped by the owner, so 868 min is booked to a landing wait that did not exist. Row 34: the last output says 'Landing is still blocked on the owner's packet.py --repin' with the bar red, which is an owner-only act. Row 149: the session asked first for the typed slow-suites line, with landing as a separate later yes. The finding is wrong on row 151: the message before it asks for 'land it' and offers to skip the slow test, so landing is right there (0 min). Rows 34 and 150 are 1254 min = 20.9 h of the 200.1 h credited to B, D and F. The order of designs survives, so the effect is contained. On the fix: it would re-class row 151 wrongly if taken as a list, and it samples only rows whose owner words are a question. | instance | - | new:stop-classed-by-its-reply |
| 31 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:14 | medium | medium | confirmed | PLAY-dConvergedCharter-17 S4 says the kickoff card's hand-off (skills/session-kickoff/SKILL.md:210) names `run.py <slug>`, and re-points the charter's attended-build line too. That is the step 5 hand-off which section 2 of the report blames, so 'Retiring them would remove names' is incomplete. PLAY-dConvergedCharter-16 (DEFERRED) moves the kickoff engine, Steps 0 to 5b, out of the Skill, and TOOL-dRankedPlan-8 (DEFERRED) S4 edits the same SKILL.md. Neither has a map row, and the plan names no overlap with them. The causal conclusion stands: run.py and supervise.py hold no preflight call that opens a run record, and dRankedPlan-8 still ends at Step 5's hand-back. The harm is an incomplete answer and unnamed edit overlap. The fix corrects the statement, the map and the overlap. | sound | - | class:comment-claims-a-complete-list |
| 32 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:107 | medium | medium | confirmed | score.py's docstring says a class is listed for a design only where the mechanism in its comment exists in that design. D's entry copies B's three classes with no comment, and prints 72 turns and 76.5%. The report's D row says 'neither unit opens a run', so by the model's own rule D answers none of them. 'At most' softens this but does not remove the contradiction. The D verdict is still 'loses', so the choice is unaffected. On the fix: the spec's section 4 repeats the B/D tie sentence, and F1's added (run, *) classes also carry no mechanism comment, so the same defect stands elsewhere. | instance | - | class:rule-stated-with-no-check-that-fails |
| 33 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:62 | low | low | confirmed | Files 13 and 14 print only refusals, allowed stops, build counts, deferred units, act-launch lines and notice counts. No instrument computes the 9 h idle or the 102 min: a grep for 102 in the build folder finds only the report line and a tsv row number. No file holds the nine-folder count, the live claude call (file 9 covers only the unmeasured-row refusal and the argv) or the 20-minute tick dry run. Spec S6 requires each figure to name its source. The causes themselves are not shown wrong, so the effect is on traceability. On the fix: it covers only the listed figures, and line 85's 'Three builds met this on 25 and 26 December' is equally unsourced. | instance | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 34 | intent | memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1-6-report.md:72 | low | low | confirmed | run.py write_hosted_announce runs `breakpoints.py list --build <slug>` and calls step.read_attendance_line(out), then acts on its adds, and supervise.py does the same in its announce read. So the cell's '`run.py` and preflight hold no reader of it' is false for run.py. A grep of unattended.sh for attendance finds none, so the preflight half holds. The value only decides announcing, so section 2's narrower statement that nothing reads it when a build opens still stands. The proposed rewording matches the code. | sound | - | class:absence-read-from-one-of-several-homes |
