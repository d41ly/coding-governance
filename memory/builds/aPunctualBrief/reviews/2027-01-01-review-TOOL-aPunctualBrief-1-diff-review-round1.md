**Serves:** diff-review TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3
**Caused-by:** TOOL-aPunctualBrief-1

# aPunctualBrief — Tier-2 diff review, round 1

*2027-01-01. The subject is three units that make a unit's `brief` row in the run record `RUN.md` land before the commit that builds the unit. Unit 1: `tools/unattended/brief_row.py` is the one Python reader of the row, and the commit-msg hook refuses a pass commit whose own tree holds no usable row. Unit 2: `tools/roles/handoff.py` cuts no builder's work order until the row is committed at HEAD. Unit 3: `check-brief-recorded.sh` hands its violations to one `settle` call, which answers each from history as late, misread or stands, and its exception list lost the 91 rows (PINNED 2027-01-01) this settles.*

**Range reviewed: `ac6df385ac6d2ea14ed0403f8f47737030a847ca...4236b71d7efa3ba2cfe9393ece97d880953f7d40`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER, and one is HIGH.
H1: the misread rule can settle a unit whose row was written after its real build commit, which the brief-recorded leg must still red.
The path to H1 is narrow: a records commit picked as the build, an untrailered build commit, then a later trailered fix.
M1 lets a commit through although the reader refused it, when the interpreter writes to stderr first.
M2 and M3 are two printed procedures that still give the old order, so following them meets the new refusal.
M4 is a did-not-run line that no builder sees, and M5 is a printed repair that loops.
M6 is a missing test arm over code that is right today.
The four LOW items are one printed command, one fixture guard, one comment and one help table row.
Nine of the eleven fixes were judged sound, and the two judged instance-only carry the skeptic's class-level fix below.

## Review shape

Intensity full, raw 12, confirmed 11, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 2 | 0 | 1 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

**Adjudicated tally.** By item: 0 BLOCKER, 1 HIGH, 6 MEDIUM, 4 LOW, 11 items. By raw confirmed finding: 0 blocker, 1 high, 6 medium, 4 low, 11 findings. Every finding keeps its binding grade. Finding 5 repeats finding 4, was counted as merged, and is in no item.

| item | severity | findings | subject |
|---|---|---|---|
| H1 | HIGH | 1 | the misread rule skips an untrailered build commit |
| M1 | MEDIUM | 2 | a line on stderr turns the reader's refusal into an admission |
| M2 | MEDIUM | 4 | the build harness hand-out orders `facts` before the brief row is committed |
| M3 | MEDIUM | 6 | the improvement step's printed order meets a refused render |
| M4 | MEDIUM | 7 | `close_pass.py` drops the hook's did-not-run lines on success |
| M5 | MEDIUM | 11 | the repair for `moved` and `no-file` loops while the brief is unstaged |
| M6 | MEDIUM | 8 | no arm tells a crashed reader from a refusing one at the commit check |
| L1 | LOW | 3 | the work-order refusal prints a command that does not run |
| L2 | LOW | 9 | a fixture liveness guard can never fail |
| L3 | LOW | 10 | the roles suite's header names the wrong arm |
| L4 | LOW | 12 | the help table's `moved` row is ambiguous |

**Run integrity.** Lenses 5/5 returned, 0 died. Skeptic batches 4/4 returned, 0 died. Contradictory verdicts demoted to unverified 0, orphaned duplicate refutations demoted 0, duplicate refutations counted as merged confirmations 1, spurious verdicts discarded 0, duplicates 0. Fixes on confirmed findings: 9 judged sound, 0 judged unsound, 2 judged instance-only, 0 none proposed, 0 not judged. Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded. Unverified findings: 0 answered uncertain, 0 with no usable verdict.

**Inputs.** No lens notes were supplied, so every lens ran on the kit's generic brief. Three spec documents were supplied. The checklist held 80 items over the range `ac6df385ac..4236b71d7e`, each assigned to exactly one lens, 16 to each of the five. By design: the caller's list, and one invariant from the checklist's by-design block. Dispositions: `none` was refused, 80 class slugs were handed and 262 leg names were read from `tools/gate-legs.json`.

**Roles.** Finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.

**Twins.** No refuted finding and no same-address pair was shown, so there is none to flag. The appendix row of finding 5 reads `refuted` because its skeptic named it a duplicate of finding 4.

## HIGH

### H1 — the misread rule skips an untrailered build commit

**Findings:** 1 (high).

**Where:** `tools/unattended/brief_row.py@7f1ac2bf:277`, in `scan_pass_commit`, called by `read_settlements` at line 321.

**What is wrong.** When the commit the leg picked as the build is a records commit, `scan_pass_commit` looks for the unit's real pass commit after it.
It returns the first later one-parent commit whose `Pass:` value holds the unit and which writes outside the build's folder.
It never looks at the commits it passes over.
So a commit in between that names the unit, writes product code and carries no `Pass:` value for it is ignored.
The skeptic ran it in memory over three commits: a records pick, an untrailered commit that wrote `product.txt`, and a trailered fix.
`check_records_pick` answered True and `scan_pass_commit` returned the fix, never the build.

**Consequence.** The row is then judged only at the fix commit, so a row stamped after the real build settles the unit as `misread` and the leg passes.
Before this change that unit was a violation.
It breaks the rule that a row stamped after the build commit must still red, and the spec's line that a unit whose pass commit carries no trailer stands.
The stamp in this case is honest, so the known limit on forged stamps does not cover it.
An adopter with no commit-msg hook has nothing else that stops the untrailered build commit.

**Fix (judged sound).** In `scan_pass_commit`, walk the commits after the pick in order.
Return None, so the unit stands, on reaching a one-parent commit that names the unit in its subject tokens, lacks the unit in `Pass:`, and wrote a path outside the memory root.
The skeptic checked this stop against the six real misreads, and all six still settle.
Run the 131-unit replay again to confirm it.

**Left shift.** Add a `--fixture` case to `check_settlements` in the same file: a records pick, an untrailered product commit naming the unit with no row, then a trailered commit with a row stamped after the build.
It must answer `stands`, and must be seen to answer `misread` before the fix.

## MEDIUM

### M1 — a line on stderr turns the reader's refusal into an admission

**Findings:** 2 (medium).

**Where:** `tools/unattended/unattended.sh@8254fbca:22064`, in `check_commit_message`. The capture is on the line above.

**What is wrong.** The check captures `brief_row.py at` with `2>&1` and matches `"1 brief-row: unusable · "*` against the start of the merged text.
Any line on stderr before the refusal moves it off the start, so the text falls to the `*)` arm, which only prints and admits the commit.
With `PYTHONWARNINGS=bogus` the merged text starts with `Invalid -W option ignored: invalid action: 'bogus'`, the refusal is on line two, and the exit is 1.

**Consequence.** On a machine where the interpreter writes a start-up or deprecation line, every pass commit with no usable row is accepted.
The printed line says the row could not be checked, although the reader did refuse it.
The effect is contained, because the brief-recorded leg still grades the commit later.
`check_brief_row` in `handoff.py` reads stdout alone and is not affected.

**Fix (judged sound).** Decide on stdout alone.
The module prints its exit 0 and exit 1 answers there, and uses stderr only for exit 2.
Send stderr to a scratch file that only the `*)` message reads.
This covers both the `left-out` arm and the general one.

**Left shift.** Add an arm to `tools/unattended/unattended.test.sh` that runs the check with `PYTHONWARNINGS=bogus` and no row, and expects the refusal.

### M2 — the build harness hand-out orders `facts` before the brief row is committed

**Findings:** 4 (medium).

**Where:** the new refusal is `tools/roles/handoff.py@1fb6edab:4797`. The stale order is `cutFacts` at `tools/workflows/unattended-build.js@cf55e8fe:3897` and its template `tools/workflows/unattended-build.template.js@66ea7e82:3897`.

**What is wrong.** `handoff.py facts --unit` now refuses until the unit's brief row is committed at HEAD.
The hand-out that orders that call says to run it after `declare`'s `--dispatch`, and names neither `--brief` nor a records commit.
Only `startGroup` orders those two steps, for units built in worktrees.
A unit named alone and built in the run's own tree gets neither.
The diff changed no file under `tools/workflows/`.

**Consequence.** Every unit built alone, with the hand-out followed as written, gets exit 1 and no facts.
The same hand-out calls a refusal binding, so no build call follows.
The refusal prints the repair, so the run recovers at the cost of one refused call and one extra round for each such unit.

**Fix (judged instance-only; this is the skeptic's class-level fix).** In `unattended-build.template.js` and its rendered `.js`, have `cutFacts` in unattended mode order these steps for every unit:

1. after `--dispatch`, `--brief <slug> --unit <unitId> --path <briefPath>`;
2. a records commit of `RUN.md` and the brief, ending `Pass: none`;
3. the `facts` call.

Say that units started together share the one records commit `startGroup` names.
Mirror this in `tools/unattended/VERBS.template.md`, in the "named alone" sentence and the `facts` paragraph, and in its rendered guide.
Correct the printed steps of `render_steps` in `tools/improve/improve.py`, which carry the same stale order; M3 gives that change.
The finder's proposal changes the harness hand-out and its suite only, so it cures the cited instance alone.

**Left shift.** Assert in the harness's own suite, the leg `unattended-build self-test`, that the unattended hand-out names `--brief` and the records commit ahead of the `facts` call, outside `startGroup`.

### M3 — the improvement step's printed order meets a refused render

**Findings:** 6 (medium).

**Where:** the refusal is `tools/roles/handoff.py@1fb6edab:2219`, in `render_handoff`. The printed order is `render_steps` at `tools/improve/improve.py@da80c3fd:505`.

**What is wrong.** For an open record, `render_steps` prints a records commit, then `unattended.sh --brief`, then `start one gov-builder on <task>`.
`--brief` only stages the row, and no commit stands between it and the builder.
The render reads the row at HEAD, finds none, and exits 1.
`improve.py` is not in the diff, and the same steps worked before it.

**Consequence.** Following the printed steps in a live run past the cutoff always reaches one refused render for the improvement unit.
The refusal names the missing records commit, so the effect is contained.

**Fix (judged sound).** When the record is open, add a step after the `--brief` line: commit the run record in a records commit ending `Pass: none`, since the builder's work order waits for the brief row at HEAD.
Moving `--brief` ahead of the existing records commit also works, after a `git add` of the task file, because `--brief` refuses an untracked path.

**Left shift.** Update the expectation in `tools/improve/selftest.py`, the leg `improve selftest`, so that it requires a records commit between the `--brief` line and the builder line.

### M4 — `close_pass.py` drops the hook's did-not-run lines on success

**Findings:** 7 (medium).

**Where:** the line is printed at `tools/unattended/unattended.sh@8254fbca:22072`. It is dropped by `run_pass` in `tools/roles/close_pass.py@11deec98:246`.

**What is wrong.** When the reader cannot answer, the commit check prints `--check-commit could not check <unit>'s brief row, so nothing says it is recorded` and admits the commit.
Builders commit through `close_pass.py`, which reads the output of `git commit` only when the commit fails.
On success it returns the sha, the file list and its own notes, so the line reaches only the `.log` file.

**Consequence.** With no policy kit, an unreadable conf or a broken install, every builder commit passes unchecked and looks clean to the builder and the main loop.
Spec section S5 and `help/commit-checks.md` both rely on that line being seen.
The effect is contained: the work-order check adds its own note when the reader cannot answer, and the leg exits 2 there.

**Fix (judged instance-only; this is the skeptic's class-level fix).** On a successful commit, append to `notes` every line of the output that starts with `unattended: --check-commit ` or `commit-msg: `.
Match by prefix, not by listed wordings.
The finder's proposal lists some wordings, so it cures the cited line alone.
It misses, among others, the unread `Pass:` trailer line at `unattended.sh` line 21949 and the unwritten `Commit-Checked:` trailer line at 22120.

**Left shift.** Add an arm to `check_close_pass_arm` with a commit-msg hook that prints one line of each prefix and exits 0, and require both in the answer.

### M5 — the repair for `moved` and `no-file` loops while the brief is unstaged

**Findings:** 11 (medium).

**Where:** `tools/unattended/unattended.sh@8254fbca:22070`, the general refusal of `check_commit_message`.

**What is wrong.** The refusal says to run `--brief`, then `git add` the run record, then commit again.
It never says to stage the brief.
`verb_brief` hashes the work-tree file and stages only `RUN.md`, while the reader judges the brief's blob in the index.
So an edited brief that was recorded and not staged answers `moved`.
Running the printed repair then changes nothing: `--brief` says `already recorded, unchanged`, and the commit is refused again with the same text.
`no-file` loops the same way when `git commit -- RUN.md product` leaves out a newly added brief.
Both the finder and the skeptic established this by reading the code, and neither ran a staged probe.

**Consequence.** Someone who follows the printed commands exactly is refused every time.
The relayed detail does say the brief is at another hash in the index, but no printed command stages it.
No wrong commit is admitted.
The likely way out is `--no-verify`, which skips the check altogether.

**Fix (judged sound).** Name the brief in the repair: `--brief ... --path <the brief>`, then `git add` the run record and the brief, then commit again without naming paths.
Make the same change in the entry in `tools/unattended/VERBS.template.md`, its rendered copy and the kit README.
L4 covers the help page.

**Left shift.** Add an arm to `tools/unattended/unattended.test.sh` that edits a tracked brief without staging it, runs `--brief`, asserts `moved`, runs the printed commands literally and asserts exit 0.
It must be red against today's text.

### M6 — no arm tells a crashed reader from a refusing one at the commit check

**Findings:** 8 (medium).

**Where:** `tools/unattended/unattended.sh@8254fbca:22069`, the case pattern `"1 brief-row: unusable · "*`.

**What is wrong.** A reader that refuses and a reader that crashes both exit 1, and only the printed text tells them apart.
The shipped code gets this right.
The one suite arm for a reader that could not check sets `BRIEF_RECORDED_CUTOFF=soon`, which is the reader's own exit 2.
Widening the pattern to `"1 "*` therefore leaves every new arm green.

**Consequence.** The crash is reachable: a copy of `brief_row.py` with no `history_store.py` beside it exits 1 with a `ModuleNotFoundError` traceback.
If the distinction were lost, every pass commit on a partial or older install would be refused, and the printed repair could not fix it.
Spec unit 1, section 4 item 4, promises the opposite.
Unit 2 already has this arm for `handoff.py`.

**Fix (judged sound).** After the `soon` arm, run `--check-commit` from a kit copy whose `history_store.py` is removed, or whose `brief_row.py` raises `ImportError`.
Assert exit 0 and the line `could not check ARCH-tRun-1's brief row`.

**Left shift.** The arm is the gate, in `tools/unattended/unattended.test.sh`.
Observe it red with the pattern widened to `"1 "*`.

## LOW

### L1 — the work-order refusal prints a command that does not run

**Findings:** 3 (low).

**Where:** `tools/roles/handoff.py@1fb6edab:2174`, in `check_brief_row`.

**What is wrong.** The refusal says `Run unattended.sh --brief <slug> --unit <unit> --path <the brief>`, with no interpreter and no folder.
The script is on no `PATH`, and its folder differs by install.
The matching refusal in `unattended.sh` prints `bash $kd/unattended.sh --brief ...`.

**Consequence.** Pasting the line gives `command not found`.
The refusal and its arguments are right, so only the first repair attempt fails.

**Fix (judged sound).** `check_brief_row` already holds the kit folder as `script.parent`.
Print `bash <that folder relative to the root, in posix form>/unattended.sh --brief ...`.

**Left shift.** Have `check_brief_row_arm` in `tools/roles/render_agents.py` assert that the printed path names an existing file, as well as comparing the text.

### L2 — a fixture liveness guard can never fail

**Findings:** 9 (low).

**Where:** `tools/unattended/brief_row.py@7f1ac2bf:646`, in the `--fixture` run.

**What is wrong.** The guard `the exit 2 cases committed their states` fails when HEAD still equals `head`, which is read at line 623 before the conf cases.
`check_settlements` on line 645 makes many commits in the same repository before the comparison.
HEAD has therefore always moved, whether or not a conf case ran.

**Consequence.** If the conf loop is emptied or stops committing, the fixture still prints `0 failed` and the two cutoff cases vanish unnoticed.
Only the fixture's own guard is affected.

**Fix (judged sound).** Move the comparison to directly after the conf loop, above the `check_settlements` call.

**Left shift.** The moved guard is the gate.
Observe it red once with the conf tuple emptied.

### L3 — the roles suite's header names the wrong arm

**Findings:** 10 (low).

**Where:** `tools/roles/adopt-roles.test.sh@ab4b654f:70`.

**What is wrong.** The header says the check that `handoff.py facts` is refused until the brief row is committed is arm 80.
That check is arm 81, at line 7024.
Arm 80, at line 6967, is the R19 closing-command check that came in with the merge, and the header does not list it.

**Consequence.** A reader who runs arm 80 to verify the brief-row refusal gets an unrelated green.
It is a comment, with no effect on behaviour.

**Fix (judged sound).** Change `(arm 80)` to `(arm 81)`, and name arm 80's R19 check in the same sentence.

**Left shift.** When a merge renumbers an arm, search the suite for the old number before committing; the suite could also assert that each arm number its header cites has an arm heading.

### L4 — the help table's `moved` row is ambiguous

**Findings:** 12 (low).

**Where:** `help/commit-checks.md@4caa4d7d:360`.

**What is wrong.** The `moved` row gives its repair as "the same".
It follows the `no-file` row, which says "the same, with the brief itself staged first", and the `bad-hash` row, where "the same" means no staging of the brief.
The reader cannot tell which is meant, and `moved` does need the brief staged when its edit is unstaged.

**Consequence.** The page a reader opens when the printed repair fails does not clearly give the missing step.
It is documentation only.

**Fix (judged sound).** Write the row out in full: stage the brief, run `--brief`, stage `RUN.md`, and commit again without naming paths.
Fix it together with M5, so that the page and the printed repair agree.

**Left shift.** No leg reads a repair cell for meaning.
Write each repair in such a table out in full, and let the M5 arm hold the commands themselves.

review-shape kind=diff-review round=1 intensity=full coverage=skip at=synth raw=12 confirmed=11 refuted=0 merged=1 unverified=0 blocker=0 high=1 medium=6 low=4 agents=10 out-tokens=76373 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/brief_row.py@7f1ac2bf:277 | high | high | confirmed | I read scan_pass_commit (tools/unattended/brief_row.py@7f1ac2bf:277-285). It filters the commits after the pick on one parent, the unit in Pass: and a path outside the build folder, and never looks at the commits it skips. An in-memory run over a records pick, an untrailered commit naming the unit that wrote product.txt, then a trailered fix gave check_records_pick True and returned the fix commit. read_settlements then grades only the fix commit's own tree with check_row, or with check_late_row at the fix commit's time. So a row stamped after the untrailered build settles the unit as misread. The pick is reachable: build_commit takes the earliest commit naming the id that writes outside the build's record surface, and a memory/guides path qualifies while still sitting under the memory root. At the base this unit was a violation. The spec says a unit whose pass commit carries no trailer stands, and the stated invariant says a row stamped after the build commit must red. The known list does not cover it, because here the stamp is honest. The path is narrow: it needs a records pick, an untrailered build and a later trailered fix. Fix: I checked the proposed stop condition against the six real misreads (aMendedFleet-39, dEarlyVerdict-1, dGroundRules-86, dLinkedLibrary-1, dQuietDisk-11, dWellOiledMachine-10). None has such a commit between its pick and its pass commit, so all six still settle. The fix only ever turns misread into stands. | sound | - | class:invariant-held-on-one-admission-path |
| 2 | security | tools/unattended/unattended.sh@8254fbca:22064 | medium | medium | confirmed | I read unattended.sh around line 22063: `_br=$(... brief_row.py at ... 2>&1)`, then a case on `$_arc $_br` whose refusing arms are anchored at `1 brief-row: unusable`. I re-ran the evidence with PYTHONWARNINGS=bogus. The merged output starts with `Invalid -W option ignored: invalid action: 'bogus'`, the refusal is on line two, and the exit is 1. With stderr dropped, stdout holds the refusal alone. The merged string therefore falls to the `*)` arm, which echoes and sets no _cw, so the commit is admitted although the reader refused. The by-design allowance covers a reader that cannot answer, and this one did answer. The two older 2>&1 sites (attribution, decided) decide on the exit code alone, so they do not fail open; this site is new in the diff. The effect is contained: it needs interpreter noise on stderr, a line is printed, and the brief-recorded leg still grades the commit later. Fix: main() writes exit 0 and exit 1 answers to stdout and uses stderr only for exit 2, so deciding on stdout alone cures it for both the left-out and the general arm. | sound | - | new:stderr-merged-into-a-parsed-answer |
| 3 | security | tools/roles/handoff.py@1fb6edab:2174 | low | low | confirmed | tools/roles/handoff.py@1fb6edab:2173-2176 prints `Run unattended.sh --brief ...` with no interpreter and no folder. `command -v unattended.sh` finds nothing here, so the line does not run as pasted. The twin refusal in unattended.sh prints `bash $kd/unattended.sh --brief ...`. The line is new in this diff. The build skill does say that every bare `unattended.sh` means `bash <tool root>unattended/unattended.sh`, but a runtime refusal reaches readers who do not hold that skill. The refusal itself and its arguments are correct, so only the wording is affected. Fix: check_brief_row already resolves the kit folder as script.parent, and the existing arms match the substring `unattended.sh --brief ...`, which a prefixed form still contains. It is the only such printed form in the file. | sound | printed-command-fails-as-spelled | class:printed-command-fails-as-spelled |
| 4 | correctness | tools/roles/handoff.py@1fb6edab:4797 | medium | medium | confirmed | Read tools/roles/handoff.py@1fb6edab:4794-4801: `facts` with --unit calls check_brief_row, which asks brief_row.py with `--tree HEAD`, so a missing or merely staged row is a RolesError and exit 1. In unattended-build.js `declare` orders only --dispatch, and `cutFacts` orders facts 'after `declare`'s --dispatch' with 'A refusal is binding: make no Workflow call'. `--brief` plus a records commit is ordered only in `startGroup`, for units built in worktrees; a unit named alone may be built in the run's own tree and neither step is named. The serial child text, steps-recorded in tools/workflows/unattended-unit.js@4654b182:301, has the child itself run --brief, which is after facts is needed. The diff touches no tools/workflows file. At the base the same order worked, so the diff made this reachable. It is contained: the refusal prints the exact repair, and tools/unattended/VERBS.template.md@775bf39d:1658 states the new order. The fix cures the hand-out, where the child's repeated --brief is an unchanged no-op. It leaves the same stale serial order in the VERBS 'named alone' sentence and its `facts` paragraph. | instance | procedure-omits-a-step-its-gate-demands | class:procedure-omits-a-step-its-gate-demands |
| 5 | seams | tools/roles/handoff.py@1fb6edab:4797 | medium | - | refuted | duplicate of id=4. Same gate at tools/roles/handoff.py@1fb6edab:4797, same unupdated `declare`/`cutFacts` hand-out, same serial own-tree case and same consequence. The evidence reproduces: the diff lists no tools/workflows file, and only startGroup orders --brief with a records commit. Its fix covers the solo and worktree cases, the VERBS sentences and a suite assertion, so it cures the hand-out class it names. | sound | - | - |
| 6 | seams | tools/roles/handoff.py@1fb6edab:2219 | medium | medium | confirmed | Read tools/improve/improve.py@da80c3fd:500-513. For an open record the printed steps are --rescope, the table row, a records commit, then `--brief`, then directly `start one gov-builder on <task>`. verb_brief only parks the row and stages it (stage_or_fail) and makes no commit. render_handoff at tools/roles/handoff.py@1fb6edab:2218 calls check_brief_row for a role writing `product` with a unit, against HEAD, so the staged row reads as absent and the render exits 1. The unit is carried in practice: tools/improve/improve.py@da80c3fd:637 finds the step's builder by a ledger row that names the unit. improve.py is not in the diff and the same order rendered at the base, so this diff made it reachable. The refusal names the missing records commit, so the effect is one refused render per improvement step. The main fix, a records-commit step after --brief when the record is open, puts the row at HEAD before the spawn. The later batches spawn no builder and already have a run-state commit after --dispatch. | sound | - | class:procedure-omits-a-step-its-gate-demands |
| 7 | seams | tools/unattended/unattended.sh@8254fbca:22072 | medium | medium | confirmed | Read tools/unattended/unattended.sh@8254fbca:22071, which echoes the 'could not check' line and continues at exit 0. In close_pass.py run_pass, `out` of `git commit` is used only under `if rc:`. The success return holds the sha, the commit's file names and `notes`, so the line reaches only the .log file. The line is new in this diff, and S5 and help/commit-checks.md rely on it being seen, so the diff made the gap reachable for this check even though close_pass.py itself is unchanged. Contained, because the render-time check adds its own note when the reader cannot answer and the leg exits 2 there. The fix cures the cited line. It misses siblings that are equally swallowed: tools/unattended/unattended.sh@8254fbca:21949 'could not read this message's Pass: trailer ... graded nothing', :22120 'could not append its Commit-Checked: trailer', and the hook's '.unattended.conf is here but the unattended kit is not ... did NOT run' and 'git did not list the staged paths'. | instance | advisory-line-no-caller-relays | class:advisory-line-no-caller-relays |
| 8 | verification | tools/unattended/unattended.sh@8254fbca:22069 | medium | medium | confirmed | Ran a copy of brief_row.py with no history_store.py beside it: ModuleNotFoundError traceback, exit 1. The case at tools/unattended/unattended.sh@8254fbca:22061-22072 depends on the 'brief-row: unusable' text to separate that from a refusal. In unattended.test.sh the only 'could not check' arm for the brief row uses BRIEF_RECORDED_CUTOFF=soon, which is the reader's exit 2. The other new arms are real unusable answers or exit 0, so widening the pattern to '"1 "*' leaves them green. The shipped code is correct today. This is a missing arm for a case spec unit 1 section 4 item 4 states explicitly, and the roles selftest arms the same case for handoff.py with a 'crash' stub. The proposed arm exercises the exact branch and reds under the widened pattern. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 9 | verification | tools/unattended/brief_row.py@7f1ac2bf:646 | low | low | confirmed | Read brief_row.py: `head` is taken at line 623, and the comparison at line 646 follows check_settlements(repo, ...). That function calls write_commit on the same repo, with --allow-empty, many times, so HEAD always differs and the guard cannot fire whether or not the conf loop ran. Nothing between `head` and the conf loop commits, since write_state only stages, and the kit cases after the loop do not commit either. Moving the check to directly after the conf loop therefore makes it able to fail. Effect is limited to the fixture's own liveness guard. | sound | - | class:armed-but-unreachable-rule |
| 10 | verification | tools/roles/adopt-roles.test.sh@ab4b654f:70 | low | low | confirmed | Line 70 of adopt-roles.test.sh, added by this diff, cites '(arm 80)' for the facts refusal. The arm at 6967 headed 'arm 80' is TOOL-aStraightErrand-1's R19 check. The facts/brief-row check is headed 'arm 81' at 7024, and its check_arm labels all say arm 81. The header index never mentions R19 or close_pass. It is a comment only, with no effect on behaviour. The fix corrects the number and fills the one missing entry. | sound | - | class:a-spelling-change-strands-its-readers |
| 11 | intent | tools/unattended/unattended.sh@8254fbca:22070 | medium | medium | confirmed | Established by reading the code; I did not run a staged probe. verb_brief hashes the work-tree file (`GIT hash-object "$path"`), only requires the path to be tracked, and stages only RUN.md through stage_or_fail. brief_row.py check_join compares the row with the blob at `:path` in the index, so an edited, recorded but unstaged brief answers `moved`. It is not turned into `left-out`, because the work-tree and index RUN.md rows are equal. Following the printed repair, --brief finds the last row equal and prints 'already recorded, unchanged', `git add RUN.md` changes nothing, and the commit is refused again. The `no-file` case under `git commit -- RUN.md product` loops the same way, since this branch does not say to commit without naming paths. One part of the claim is overstated: the relayed detail does say the brief's path is at another hash 'in the index', so there is a hint on screen, but no command stages it. The effect is contained: a refusal loop, and no wrong commit admitted. handoff.py's sibling refusal already says to commit RUN.md and the brief. Staging the brief and committing without naming paths cures both words, and the fix covers the VERBS entry, its copy and the README; the help page is id 12. | sound | - | class:procedure-omits-a-step-its-gate-demands |
| 12 | intent | help/commit-checks.md@4caa4d7d:360 | low | low | confirmed | In help/commit-checks.md the `moved` row's repair reads only 'the same'. It sits directly under `no-file`, 'the same, with the brief itself staged first', while the earlier 'the same' on `bad-hash` means the plain repair, so its referent is ambiguous. By check_join and verb_brief, `moved` needs the brief staged when its edit is unstaged, and the page does not clearly say so. It is a separate file from id 11, and id 11's fix does not name it. It is documentation only, with no effect on behaviour. Writing the row out in full removes the ambiguity and gives the missing step. | sound | - | class:procedure-omits-a-step-its-gate-demands |
