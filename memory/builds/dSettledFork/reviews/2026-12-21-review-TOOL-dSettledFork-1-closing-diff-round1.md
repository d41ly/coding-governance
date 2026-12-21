**Serves:** diff-review TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6
**Caused-by:** TOOL-dSettledFork-1

# Tier-2 review: the closing diff review of build dSettledFork (units 1 to 6)

Provenance: a Tier-2 closing review at full intensity, run on 2026-12-21 over the cumulative diff of build dSettledFork's six units.
The build makes an unattended run settle its own forks instead of stopping for the owner.
Five lenses ran (finders gov-reviewer), then four skeptic batches (gov-skeptic), then synthesis (gov-synthesizer).
Seven spec documents were supplied as intent, beside the range's commit messages.
The checklist held 84 items, acquired from `--for-diff` over the range below and split across the five lenses.

Reviewed range: 218167411ae7f78c0984db4c5eb56d0fda7bbd06...720fb8920c437acaa07222442c0e1420fc8acb73

ROUND 1

## Verdict: CLEAN WITH FIXES

No blocker and no high item stands.
Four medium items and four low items stand, one confirmed finding each, and every item carries a fix.
The one security item (M1) reopens a write hole at `item — none` through an evasive `/dev/..` spelling; fix it first.
Two medium items (M3, M4) are test gaps: an arm the specs say covers a branch does not fail when that branch breaks.
One fix (L2, id 4) was judged UNSOUND by its skeptic; the report carries the skeptic's corrected fix.

## Review shape

The review ran at intensity full: raw 8, confirmed 8, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 0 blocker, 0 high, 4 medium, 4 low (8 items).
Adjudicated tally by raw confirmed finding: 0 blocker, 0 high, 4 medium, 4 low (8 findings).
No findings were merged, and every grade is the binding grade.
No refuted finding and no same-address pair was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 7 judged sound, 1 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- By design: the caller's byDesign, plus 1 invariant from the checklist's by-design block.
- Dispositions: unclassed is refuse; 84 class slugs and 242 leg names were handed.

The run is complete: no lens or skeptic batch died, so the zero counts stand as evidence for what the lenses covered.

## Medium

### M1 — a `/dev/..` write target is dropped as a device, so a held run can write any file beside a records path (id 1, medium)

Where: `tools/hooks/scratch-guard.js@86050e27:3536` (the DEVICE_NAME constant at line 2357).

What is wrong: Unit 3's new checkFreeRoutes drops every write target that DEVICE_NAME matches before it judges the rest. The pattern `/^(?:nul|con|\/dev\/.+)$/i` matches any path that starts with `/dev/`, so `/dev/../<any path>` is dropped as a device.
If the same command also writes one target in the build's records, that records target alone yields a `records` route, checkFreeRoutes returns a witness, and checkFreeAction admits the write at `item — none`.
checkShellWrites (line 2494) skips the same spelling, so nothing downstream catches it.

Consequence: a held run with no red open can write any file, the hooks included, by adding a records path to the command. Git Bash and Linux both resolve `/dev/..` to `/`. At base, read-only-probes refused every `write` at `item — none`, so this diff opened the hole in the enforcement boundary. The spelling is evasive, which holds the grade at medium.

Fix (judged SOUND by the skeptic): drop a target only if it is an actual device. Match `/dev/(null|stdout|stderr|tty|fd/[0-9]+)` exactly, and `nul` or `con` with no path separator. Alternatively, normalize with `path.posix.normalize` and test again after normalizing. Send any target that still holds a `..` segment to `{ why: 'it cannot be placed' }` instead of dropping it.

Left-shift gate: add a case to `actions-free.fixture.sh` under the `scratch-guard self-test` leg. At `item — none` with no red row, run `echo a > <MEMORY_ROOT>/builds/<build>/n.md; echo b > /dev/../<abs path of P>` and expect exit 2 with the refusal naming the `/dev/..` target. Add a second case for the same spelling through checkShellWrites.

### M2 — the tails-only fallback of check_open_decision ignores a later pick, so it admits an owner-decision hand-off over a settled legacy row (id 2, medium)

Where: `tools/unattended/unattended.sh@dcc6b16f:11210`.

What is wrong: the open-decision rule has three copies, and the fallback awk disagrees with the other two. position.py's read_open_decisions (line 852) and the driver's measure_owed_parked (line 17383, `settled += 1 + legacy[item]`) both let a later pick settle earlier legacy rows of the same whole item. The fallback counts every row whose kind is not `pick` as open.
The fallback runs when position.py `--open-decisions` does not resolve, exits non-zero, or prints a last line that is not the count.
The header comment names only the two divergences that come from records, not this one.

Consequence: on the fallback path, a run whose only decision is a legacy question it has since picked passes the S5 guard. It can then hand the owner a question that position.py and `--status` both read as settled. That is the stop on a settled fork this build exists to remove. The path is narrow and the effect is a needless owner stop, so medium.

Fix (judged SOUND by the skeptic): make the fallback awk apply the settle-by-later-pick rule. Track `legacy[item]++` on legacy rows, set `legacy[item]=0` on a pick, count withheld rows, and at END take open = withheld + the sum of remaining legacy. Better, share one awk function between measure_owed_parked and check_open_decision so the rule has one copy. Name the remaining divergence (records not read) in the header comment.

Left-shift gate: an arm in the `unattended-build self-test` leg. Plant legacy-then-pick rows in a run-state file, make the loop kit unresolvable (hide position.py), and expect `--handoff --code owner-decision` to fail 91.

### M3 — no arm drives check_open_decision's fallback, and no arm tells it from the primary reader (id 5, medium)

Where: `tools/unattended/unattended.test.sh@b5e5b909:13361` (the arm at lines 13355-13368), over `tools/unattended/unattended.sh@dcc6b16f:11203-11211`.

What is wrong: the arm for `--handoff --code owner-decision` drives three cases: no row, a picked row alone, and a picked row with a withheld safety row. All three give the same verdict on the primary `--open-decisions` reader and on the awk fallback. `run` merges stderr into stdout (line 795), yet the arm never asserts that the 'could not be read through the loop kit' NOTE is absent.
No arm plants an untailed row under this hand-off, and no arm runs from a kit copy without its loop directory.
Spec 2 §7 says this arm covers AC2 and AC3, and AC3 requires exactly those cases.

Consequence: a broken `loop: open decisions · N` parse, or a resolve_position_engine that fails, drops silently to the fallback with the suite green. On that path a pick the owner overruled reads as settled, so an owner-decision hand-off over it is wrongly refused. The defect is a test gap, so medium.

Fix (judged SOUND by the skeptic): add `miss "$out" "could not be read through the loop kit"` to the picked and withheld readings. Add a second arm that runs the driver from a kit copy with no loop directory, or with resolve_position_engine shadowed to return 1. Over a picked row it asserts the refusal plus the NOTE; over a withheld row and an untailed row it asserts `phase HELD`. Add a primary-path reading over a pick the owner overruled through a disposition record, which must be admitted. Stage the break by replacing the `_od_n` parse with `_od_n=""` and see the arms go red.

Left-shift gate: the `harness arms (fail branches armed or pinned)` leg should treat a reader's fallback branch as a branch that needs an arm or a pin, so a fallback with no arm reds the bar.

### M4 — no arm drives check_hold_decision's legacy veto branch, so deleting it leaves the suite green (id 6, medium)

Where: `tools/unattended/unattended.sh@dcc6b16f:17409` (check_hold_decision, lines 17401-17411).

What is wrong: the branch `kind == "legacy" && why ~ /veto [23]/ { held[item] = 1 }` lets an untailed veto-2/3 row hold a READY ask unless a later pick settles it. The diff rewrote every test park that relied on it (`unattended.test.sh@b5e5b909:15983-15994`) into `--pick` or `--withheld safety`. `--park` now refuses an untailed row (line 18383), so the suite cannot write one through the verb, and no arm plants a veto row with printf. The printf plants at test lines 6828, 16474 and 18852 use 'reason untailed' with no veto text and never reach the close's READY-ask hold.

Consequence: deleting line 17409, or the `delete held[item]` that settles it, passes every arm. That contradicts spec 2 AC9's red-when 'a legacy veto row no longer does'. An in-flight run whose RUN.md predates this change, with a bare veto row, depends on this branch at its close. The defect is a contained test gap, so medium.

Fix (judged SOUND by the skeptic): add an arm beside the AC20/F3 block that writes untailed decision rows straight into RUN.md with printf, as the AC7 status arm already does. Over a bare `veto 2` row naming EXMP-aFoo-3, assert that the close does not print 'no parked decision names the withheld class'. Then append a pick row for the same whole item and assert that it does. Optionally source the driver and call check_hold_decision directly over the five AC9 rows (exit codes 0/0/1/1/1). Stage the break by deleting line 17409; the first reading must go red.

Left-shift gate: an arm in the `unattended-build self-test` leg as above. Where a verb change makes a row shape unwritable through the verb, the build's checklist should require a printf plant for every reader branch that still accepts that shape.

## Low

### L1 — readCardPreconditions still reads `item` as unmet at `item — none` where actions.free now admits the commit (id 3, low)

Where: `tools/hooks/scratch-guard.js@86050e27:1374` (the item reader at lines 1363-1378; docstring at 1300-1304).

What is wrong: Unit 3's checkFreeRoutes (line 3592) lets the actions.free arm admit a records commit, or a red-fix-lane commit, at `item — none` under read-only-probes. The item reader returns an unjudged row only when actions.free reads `recorded-anything`; otherwise it returns `unmet` with a `--card --boundary` remedy. The docstring says `item` is unjudged wherever the arm would not refuse, which is now false.

Consequence: a records commit refused for a stale READY line or a tree mismatch lists `item — ... holds no item in flight` as unmet (via line 1448), sending the operator through a boundary step this commit does not need. Only the refusal text is wrong, so low.

Fix (judged SOUND by the skeptic): have the item reader ask what the arm asks. Where read-only-probes is in force, `itemRefused` is unset and the payload is a commit, call `checkFreeRoutes(data, 'commit', toplevel, ptr.build, env)`. On `{ witness }`, return an unjudged row ('actions.free admits this commit at item — none: <witness>'). At minimum, correct the docstring at lines 1300-1304.

Left-shift gate: a case in the `scratch-guard self-test` leg. Stage only a file under `memory/builds/<build>/` with a card that has no READY line, run the hook on `git commit -m x`, and assert the refusal does not list the `item` row.

### L2 — refusal 104's remedy still says bare `--park`, which verb_park now refuses under the default policy (id 4, low)

Where: `tools/unattended/unattended.sh@dcc6b16f:15516` (and the remedy at line 12725).

What is wrong: check_handoff_override's fail 104 tells the run to 'park a decision with --park'. Under Unit 1, verb_park (lines 18366-18377) refuses a bare `--park` whenever run.on-owner-question answers `resolve`, which is the default (read_owner_question, line 20037). The diff updated the sibling remedies at 15547 and 15901 and left this one. Line 12725's 'record why with --park' is the same shape.

Consequence: a run that follows the remedy gets a second refusal (fail 43), costing a turn, and the wording points at the owner-question park this build retires. The second refusal names the flags, so low.

Fix (the finder's fix was judged UNSOUND; this is the skeptic's corrected fix): build the park clause of fail 104, and of the remedy at line 12725, from read_owner_question at the moment it prints. When it answers `resolve`, print '--park <slug> --item <question> --reason <why> --pick <option>, or --withheld <class> for an act under "What still waits for the owner"'. For any other value, print a bare '--park <slug> --item <question> --reason <why>'. If the reader refuses, name both forms and the condition each applies under. An unconditional `--pick`/`--withheld` respelling would be refused under park-item, park-build, stop-run or owner, where verb_park admits neither flag.

Left-shift gate: an arm in the `unattended-build self-test` leg that follows each `--park` remedy the driver prints, under `resolve` and under `park-item`, and asserts the verb admits it.

### L3 — the `bar.inline-red-fixes` page omits the three new parts that ignore the switch (id 7, low)

Where: `help/red-fix-lane.md@6065d454:345` (the paragraph at lines 340-346).

What is wrong: 'The switch' section lists the parts of the lane that run whatever `bar.inline-red-fixes` says. The diff added the `--pay-leg` section just above it and did not extend the list. None of `run_leg_payment` (`unattended.sh@dcc6b16f:15344`), the `<leg> is payable here` line from print_red_fixes_seen (line 15238) or `write_red_fix_rows` reads the key.

Consequence: an owner who sets the key `off` still gets payable-command lines, `--pay-leg` ledger rows and OWED decision rows at the close, and the page does not say so. Only documentation is affected, so low.

Fix (judged SOUND by the skeptic): extend the paragraph to say that with the key `off`, the `--pay-leg` verb still runs and writes its ledger row, the VERIFYING listing still prints each `is payable here` command, and the close still writes its OWED and paid `decision` rows, because none of the three reads the key.

Left-shift gate: the `help reference pages` leg could require that every surface a section names as switch-exempt is cross-checked against the code paths that do not read the key; short of that, add the case to this project's bug-class checklist under `off-switch-leaves-new-output-standing`.

### L4 — the `--pay-leg` exit list names 0, 1 and 77 but the verb also exits 2 (id 8, low)

Where: `tools/unattended/VERBS.template.md@4165be3c:458` (lines 458-461), its copy at `help/red-fix-lane.md@6065d454:302-305`, and the signature comment of `run_leg_payment` at `tools/unattended/unattended.sh@dcc6b16f:15344`.

What is wrong: `run_leg_payment` calls `print_env_failure 37`, which always exits 2, in three cases: HEAD or the manifest blob could not be read (line 15396), the leg never started because RB_HANDLE is empty (line 15402), and the ledger row could not be written (line 15418). This matches the spec 5 §4 row 'never started, RB_HANDLE empty → exit 2'. The guide, the help page and the signature comment name only 0, 1 and 77.

Consequence: a caller reading the pages has no meaning for exit 2 and could read it as a red run, though nothing was measured and no row was written. Only documentation is affected, so low.

Fix (judged SOUND by the skeptic): add 'and 2 where the leg could not be started, HEAD or the manifest could not be read, or the ledger row could not be written, which writes no row and leaves the leg as it read' to the `--pay-leg` entry in `tools/unattended/VERBS.template.md`, then re-render it with adopt-unattended.sh. Add the same sentence to help/red-fix-lane.md §'Paying a held OWED leg' and to `run_leg_payment`'s signature comment.

Left-shift gate: the `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` leg could compare each verb's documented exit list against the exit codes its function reaches, including through `print_env_failure`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=8 confirmed=8 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=4 low=4 agents=10 out-tokens=113110 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/scratch-guard.js@86050e27:3536 | medium | medium | confirmed | checkFreeRoutes is new in this diff: at base checkFreeAction read `if (value === 'read-only-probes') admit = cls === 'read'`, and no DEVICE_NAME constant existed. Now line 3536 filters write targets with DEVICE_NAME `/^(?:nul\|con\|\/dev\/.+)$/i`. I ran scanWriteTargets on `echo a > memory/builds/dSettledFork/n.md; echo b > /dev/../c/projects/x/tools/hooks/scratch-guard.js`. It returned both targets as redirects, and DEVICE_NAME matches the `/dev/..` one, so that target is dropped before deriveTargetRoute. The records target alone yields a `records` route with no why and no lane, so checkFreeRoutes returns a witness and checkFreeAction admits the write (`admit = ... Boolean(routes.witness)`). runFreeAction then only prints the witness. checkShellWrites (line 2494) skips the same spelling, and it did so at base as well (base line 2477), so nothing downstream catches it. The diff therefore opened this path at `item — none`. The spelling is evasive, so the effect stays contained: medium. | sound | - | new:device-name-pattern-admits-a-traversal |
| 2 | correctness | tools/unattended/unattended.sh@dcc6b16f:11210 | medium | medium | confirmed | The fallback awk in check_open_decision (unattended.sh 11209-11211) counts as open every row with `kind != "pick"`. measure_owed_parked (17383) clears earlier legacy rows on a later pick (`settled += 1 + legacy[item]; legacy[item] = 0`). position.py read_open_decisions (852) drops earlier legacy rows of the same item when a standing pick arrives. So for a legacy row followed by a pick, the fallback exits 0 (an open decision stands) and lets through the `--handoff --code owner-decision` that S5 is meant to refuse. The header comment names only the two divergences that come from records (an overruled pick reads settled, an answered row reads open), not this one. The path is narrow: the loop kit has to fail to resolve or to answer, and a NOTE goes to stderr. Its effect is a needless owner stop, so medium. | sound | - | class:two-guards-one-question-two-answers |
| 3 | seams | tools/hooks/scratch-guard.js@86050e27:1374 | low | low | confirmed | At HEAD, readCardPreconditions' item reader (tools/hooks/scratch-guard.js@86050e27:1374-1378) returns an unjudged row only when actions.free reads recorded-anything. Otherwise it returns unmet with a --card --boundary remedy. checkFreeRoutes (line 3476) is new in this diff; the base file has no such function. Through checkFreeAction it now lets read-only-probes admit a commit of the build's records, or a red-fix lane commit, at item — none (line 3592). The orientation check at line 1448 calls readCardPreconditions(asked) without itemRefused, so a records commit refused for a stale READY line or a tree mismatch lists the item row as unmet, even though the arm would admit that commit. The docstring at 1300-1304 says item is unjudged wherever the arm would not refuse, and that is now false. The only effect is wrong remedy text, so the grade is low. | sound | - | class:amendment-leaves-its-other-half-standing |
| 4 | seams | tools/unattended/unattended.sh@dcc6b16f:15516 | low | low | confirmed | tools/unattended/unattended.sh@dcc6b16f:15516 (fail 104) still says 'park a decision with --park'. That text is unchanged from base line 15191. Unit 1's verb_park now refuses a bare --park when run.on-owner-question answers resolve, with fail 43 'pick, or name the class that withholds it'. read_owner_question (line 20037) answers resolve by default. The diff made this stale remedy reachable, and it updated the siblings at 15547 and 15901 but not this one. Following the remedy costs one extra refusal turn, and that refusal names the flags, so the grade is low. The fix as proposed is unsound. It respells the remedy as an unconditional --pick/--withheld. When run.on-owner-question answers park-item, park-build, stop-run or owner, verb_park refuses either flag ('park it with neither flag'), so the new text would be the same kind of refused remedy under those values. | unsound | remedy-offered-before-the-check-that-refuses-it | class:remedy-offered-before-the-check-that-refuses-it |
| 5 | verification | tools/unattended/unattended.test.sh@b5e5b909:13361 | medium | medium | confirmed | I read check_open_decision at tools/unattended/unattended.sh@dcc6b16f:11198-11212. When position.py --open-decisions fails or its last line does not parse, it falls back to an awk read of the row tails and prints the NOTE at line 11208. The arm at tools/unattended/unattended.test.sh@b5e5b909:13352-13369 drives three cases: no row, a picked row alone, and a picked row plus a withheld safety row. All three give the same verdict on the primary path and on the fallback path, and the arm never runs `miss` on the NOTE. A grep for 'could not be read through' finds nothing in any test file. No arm plants an untailed row under --handoff owner-decision, and no arm uses a kit copy without its loop directory. Yet spec 2 section 7 says this arm 'covers AC2 AC3', and AC3 (spec lines 397-400) requires exactly those cases. So a broken `_od_n` parse would leave the suite green. The diff introduced both the function and the arm. The 'suite not run' by-design item does not cover this, because the claim is about what the arm asserts, not about whether it ran. The defect is a test gap, so its effect is contained: medium. | sound | - | class:observed-by-claim-no-arm-discharges |
| 6 | verification | tools/unattended/unattended.sh@dcc6b16f:17409 | medium | medium | confirmed | check_hold_decision at tools/unattended/unattended.sh@dcc6b16f:17401-17411 holds a READY ask on `kind == "legacy" && why ~ /veto [23]/`. The only veto parks in the suite are at tools/unattended/unattended.test.sh@b5e5b909:15983, which is a --pick, and 15994, which is --withheld safety. --park now refuses a row with no tail (tools/unattended/unattended.sh@dcc6b16f:18383). The printf plants of untailed rows at test lines 6828, 16474 and 18852 use 'reason untailed', with no veto text and no ask id, and none of them reaches --close's READY-ask hold. So no arm exercises the legacy branch, or the pick that settles it via `delete held[item]`. Deleting line 17409 would leave every arm green, which goes against spec 2 AC9's red-when 'a legacy veto row no longer does'. The function and the rewritten parks are both new in this diff. The defect is a contained test gap: medium. | sound | - | class:rule-stated-with-no-check-that-fails |
| 7 | intent | help/red-fix-lane.md:345 | low | low | confirmed | help/red-fix-lane.md:341-346 lists the parts of the lane that run whatever `bar.inline-red-fixes` says: the limits pass, the join, the `seen red-fix` verb and the close's reading of it. At the base (218167411a) the same paragraph sat at lines 284-289. The diff added the `--pay-leg` section just above it (lines 290-317) and did not extend the paragraph. `grep inline-red-fixes tools/unattended/unattended.sh` finds nothing. So `run_leg_payment` (line 15344), the `is payable here` line from print_red_fixes_seen (line 15238) and `write_red_fix_rows` never read the key. With the key `off` they all still run, and the page does not say so. Only the documentation is affected, so this is low. | sound | off-switch-leaves-new-output-standing | class:off-switch-leaves-new-output-standing |
| 8 | intent | tools/unattended/VERBS.template.md:458 | low | low | confirmed | I read run_leg_payment at tools/unattended/unattended.sh@dcc6b16f:15344-15424. It calls `print_env_failure 37` three times: at :15396 (HEAD or the manifest blob could not be read), at :15402 (RB_HANDLE is empty, so the leg never started) and at :15418 (write_ledger_row failed). print_env_failure (:1032) always exits 2. The block comment above the function says 'a run that never started exits 2', but the function's own signature comment names only 0, 1 and 77. So do VERBS.template.md:458-461 and help/red-fix-lane.md:302-305. The README names only 77 and claims no complete list. A caller reading these pages gets no meaning for exit 2. Only the documentation is affected, so this is low. | sound | usage-exit-list-lags-its-function | class:usage-exit-list-lags-its-function |
