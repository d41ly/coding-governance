**Serves:** diff-review TOOL-dTimedGlance-1
**Caused-by:** TOOL-dTimedGlance-1

# dTimedGlance: Tier-2 closing diff review, round 1

Tier-2 · 2026-12-24 · adversarial fan: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds the build's one unit, TOOL-dTimedGlance-1, and its records commits. The unit routes every `ps` that `tools/run-gates/run-gates.sh` starts through one bounded function, `read_ps_table`, and makes each caller report an unread table as unknown. Every line ref in the items is pinned to its blob at the reviewed sha `a8e0631e`.

**Reviewed range:** `1543954c877371ff0bdda8d69f7a42c7b0b9a5cf...a8e0631ed45f20978b762878eb617ffd6c5c96fd`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. Six confirmed findings make five items: one MEDIUM and four LOW.

No item reports a wrong kill or an unread table taken for an empty one in the shipped code. M1 and L3 are missing regression tests over runner code that is correct today. L1 is a diagnostic line that claims a kill nobody checked. L2 is a test case that can go red over a correct runner. L4 is a stale status in the build's README.

No whole suite and no merge bar has run on this branch. The new block of 19 cases was run alone. This synthesis ran no gate, so statements about what would go red come from the skeptics' probes or from reading the source, as each item says.

## Review shape

Intensity full, raw 8, confirmed 6, refuted 2, merged 0, unverified 0 (0 uncertain), precision 0.75.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 4 | 3 | 1 | 0 | 0 | 0 | 0.75 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 5 items, 0 BLOCKER, 0 HIGH, 1 MEDIUM, 4 LOW.
Adjudicated tally by raw confirmed finding: 6 findings, 0 blocker, 0 high, 1 medium (id 4), 5 low (ids 2, 3, 5, 7, 8).
The tallies differ because item L2 holds findings 3 and 5, which two lenses raised on one defect.
Every finding keeps its binding grade.
Neither refuted finding describes the same defect as a confirmed one, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 4 judged sound, 1 judged UNSOUND (finding 2), 1 judged INSTANCE-ONLY (finding 7; it cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: supplied for verification, correctness and seams.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 2 spec documents were supplied as `specs`, beside the range's commit messages.
- Checklist: 49 items acquired by the harness from `--for-diff 1543954c877371ff0bdda8d69f7a42c7b0b9a5cf..a8e0631ed45f20978b762878eb617ffd6c5c96fd`, each assigned to exactly one of 5 lenses: security 10, correctness 10, seams 10, verification 10, intent 9.
- By design: the caller's byDesign, and 1 invariant from the checklist's by-design block.
- Refuted findings shown: 2. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 49 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died, and no finding is outstanding. Two of the finders' proposed fixes did not stand as written, so L1 and L3 carry the skeptics' fixes instead.

## Items

### M1 (MEDIUM, finding 4): the `live` cases stay green when the live-worker half of `check_residue_gone` breaks

**Where:**

- `tools/run-gates/run-gates.evidence.test.sh@42cbd8b9:1539`: the `live` case.
- `tools/run-gates/run-gates.sh@865e2c66:5284`: the branch it does not cover.

**What is wrong:** `check_residue_gone` judges what a timed-out leg left behind, in two halves. The first half takes the worker's pid from `1.pid` and lists its descendants from `ps -ef`. The second half takes the group id from `1.tpid` and lists the group through `scan_group`. The `live` case writes both files with the same root, so the second half gives the expected answer whatever the first half does. No other case that calls the function writes a `.pid` file.

The skeptic ran the sliced functions from the pinned head:

| Change to the first half | Files present | Result | Case |
|---|---|---|---|
| line 5284's assignment replaced by `:`, table unread | both | rc 1, one "did not answer" line | `sleep:live` stays green |
| the same | `1.pid` only | rc 0, empty `RESIDUE` | no such case |
| the `scan_descendants` assignment removed, table readable | both | root and child listed | `steady:live` stays green |
| the same | `1.pid` only | rc 0, empty `RESIDUE` | no such case |

`asked=1` does not separate them either. The first read still happens, and the breach memory skips the second.

**Consequence:** Scope item S5 says an unread table must leave `RESIDUE` non-empty, and names AC1, AC3 and AC9 as its observers. For this half, a later edit could make an unread table beside a live worker read as clear, and the 19 cases would stay green. That is the failure this unit exists to prevent. The shipped code is correct today.

**Fix (judged sound):** Add a case that writes only `1.pid`, with no `1.tpid`, under the `sleep`, `steady` and `failrows` stubs. Want `rc=1 ... said=unknown1` under `sleep` and `failrows`, and `rc=1 ... said=listed` under `steady`. Keep `live` for its shared-breach `asked=1` check, or have it count occurrences with `grep -o 'did not answer' | wc -l` and want 2. Raise `FLOOR_ASSERTIONS` by the number of new cases. See the new cases red twice: once with line 5284's assignment replaced by `:`, and once with the `scan_descendants` assignment removed.

**Left-shift:** The new cases run in the `run-gates evidence` leg. The class is already recorded as `observed-by-claim-no-arm-discharges`. Add this instance to it: a function with two halves needs one fixture per half, where only that half can give the answer.

**Disposition:** `class:observed-by-claim-no-arm-discharges`

### L1 (LOW, finding 2): on an unread table, `remove_descendants` says the pid was killed without checking

**Where:** `tools/run-gates/run-gates.sh@865e2c66:1343`, with the kill at `:1341`.

**What is wrong:** When the process table cannot be read, the function kills only the pid it was given and prints `so only <pid> was killed and its descendants are unknown`. It prints that whether or not anything was killed:

- The status of `kill -9` is dropped by `|| true`.
- A non-numeric pid skips the kill and still gets the line.
- The branch returns before the `kill -0` survivor loop that ends the normal path.

**Consequence:** The operator can read a kill that did not happen. The runner reaches this at teardown after a wall breach. The workers the wall killed have a `.pid` and no `.rc`, so `run_outstanding_reap` visits them again and reports each dead root as killed now. A root that survived its kill would also read as killed. The skeptic observed the line for a root that was already dead; the base printed nothing in the same probe, so the diff introduced it. Only the text is wrong. The kill is still attempted, and the descendants are still called unknown.

**Fix (the skeptic's; the finder's proposal was rejected):** Word the line from the kill's own status, and never from a `kill -0` run after a successful kill, because `kill -0` still succeeds on a killed process its parent has not reaped. For a numeric pid:

- `kill -9 "$1" 2>/dev/null` succeeds: say `was sent KILL`.
- It fails and `kill -0 "$1"` also fails: say `was already gone or cannot be signalled`.
- It fails and `kill -0 "$1"` succeeds: say `could not be killed`.

For a non-numeric pid, say that nothing was killed. Keep `the process table did not answer` and `its descendants are unknown` in every form, because the evidence cases match on `did not answer`. Add a `failrows` case over an already-dead root and raise `FLOOR_ASSERTIONS` by one.

**Left-shift:** That case belongs to the `run-gates evidence` leg. It must assert the `already gone` wording, because the block's existing `said` match reads only `did not answer` and passes over a false claim beside it.

**Disposition:** `gate:run-gates evidence`

### L2 (LOW, findings 3 and 5): the `wall` case waits for the roots to die, then counts lines written after that

**Where:** `tools/run-gates/run-gates.evidence.test.sh@42cbd8b9:1544`, with the fixed pause at `:1548`.

**What is wrong:** The case starts `arm_wall`, whose detached watcher kills three roots under a `ps` that never answers. It polls until no root is alive, sleeps 0.3 s, and counts the `did not answer` lines. For each root the watcher runs `kill -9`, then forks `rm -f`, then prints the line (`tools/run-gates/run-gates.sh@865e2c66:1341` to `:1343`). So the last root is dead before its line is written.

**Consequence:** When that one `rm` takes longer than about 0.3 s, `sleep:wall` reads `said=unknown2` against the wanted `unknown3`, and the suite goes red over a correct runner. A skeptic saw the count of 2 with an `rm` stub that sleeps 1 s (PINNED, 2026-12-24), and 3 once the watcher had exited. No one saw it red with the real `rm`: 60 forks under 60 parallel `ps` loops each took under 200 ms. The repo has recorded one MSYS process start at 818 ms under a neighbouring bar, so a loaded Windows host can exceed the margin. The race cannot give a false green.

**Fix (judged sound on both findings):** Wait for the watcher itself. After `arm_wall`, loop until `kill -0 "$WALL_PID"` fails, then read `$d/said`. `arm_wall` runs in the case's own shell, so `WALL_PID` is set there, and the block's outer 60 s wait (PINNED, 2026-12-24) already bounds a watcher that hangs. To see the defect first, put an `rm` stub that sleeps 1 s on the case's `PATH`: the present text should read `unknown2`.

**Left-shift:** No leg fits, because the timing depends on the host. Add a checklist class: a test that reads a detached process's output waits for that process to exit, not for an earlier effect of it plus a fixed pause. `memory/gotchas/fixed-sleep-does-not-place-a-signal.md` is the nearest entry in the tree, but it covers a signal's timing and was not among the classes this run was handed. The entry could be a section of that file.

**Disposition:** `new:waits-for-one-event-and-reads-a-later-one` for findings 3 and 5.

### L3 (LOW, finding 7): no test covers the `unset PS_BREACHED` guard

**Where:** `tools/run-gates/run-gates.sh@865e2c66:1314`

**What is wrong:** `read_ps_table` skips its read when `PS_BREACHED` is set. That is how one pass remembers a breach. The `unset PS_BREACHED` on the line after the function keeps an exported variable of that name from switching the reads off. Every test slice takes function bodies only, so this line is in no fixture, and no suite sets the variable.

**Consequence:** If the line is deleted, or moved below the first use, all 19 cases stay green. A bar started with `PS_BREACHED=1` in its environment would then get "unknown" in `measure_foreign`, the worker's `remove_group_residue` and `resolve_procmon_scope`, which keep no breach memory of their own. The reap of a timed-out leg would kill nothing. The shipped line is correct today. The consequence is from reading the code, not from a run.

**Fix (the skeptic's class-level fix; the finder's was judged instance-only):** Export `PS_BREACHED=1` to the `steady` cases. Have the awk that builds `tg-fns.sh` (`tools/run-gates/run-gates.evidence.test.sh@42cbd8b9:1521`) take the `unset` only from the line directly after `read_ps_table`'s closing brace:

```awk
/^read_ps_table\(\) \{/ {b=1} b && /^}/ {e=NR; b=0} e && NR==e+1 && /^unset PS_BREACHED$/
```

A deleted line and a moved line then both leave the fixture without it, and the `steady` cases go red. The finder's proposal, a bare `/^unset PS_BREACHED$/` pattern, cures the cited instance alone: it catches a deleted line, but still collects a moved one.

**Left-shift:** The change makes the `run-gates evidence` leg the guard for this line. See it red once with the line deleted and once with it moved below the start-up lookup.

**Disposition:** `gate:run-gates evidence`

### L4 (LOW, finding 8): the build README's roster still says `MISSING` for the closed unit

**Where:** `memory/builds/dTimedGlance/README.md@fba277a6:41`

**What is wrong:** The hand-written roster row reads `| 1 | TOOL-dTimedGlance-1 | MISSING |`. The generated region below it reads `Build status: CLOSED` and lists the unit as CLOSED rev-1. The row was true at the base, when the unit had no spec. The diff closed the unit and re-rendered the region, and left the row.

**Consequence:** One README gives two answers about the unit, and a reader who trusts the roster sees it as unbuilt. No runner behaviour is affected.

**Fix (judged sound):** Drop the Status column from the `roster:units` table, as `memory/gotchas/two-answers-to-one-question.md` directs, or set the row to CLOSED as `memory/builds/dSteadyBar/README.md` does. Then re-render the index.

**Left-shift:** The gotcha's roster form records this exact shape and why it is not gated: refusing the column would red READMEs already landed. A check that needs no such refusal is a warning from `build README slot contract` when a roster row reads `MISSING` for a unit the generated table lists as CLOSED. The finder's scan found 2 closed builds with that word in the roster and 220 without it.

**Disposition:** `class:two-answers-to-one-question`

## Fix order

L2 before the other test changes, so the block does not go red by timing while they are observed. M1, L1 and L3 all edit the same block of the evidence suite, and M1 and L1 both raise `FLOOR_ASSERTIONS`, so set the floor once, from the final count.

review-shape kind=diff-review round=1 intensity=full at=synth raw=8 confirmed=6 refuted=2 merged=0 unverified=0 blocker=0 high=0 medium=1 low=5 agents=10 out-tokens=63234 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=3 prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/run-gates/run-gates.sh@865e2c66:1308 | medium | - | refuted | PRE-EXISTING, unchanged by this diff. The mechanism is real: at a8e0631e, with a ps stub that prints only its header and exits 0, check_residue_gone gave rc=0 residue=[] while the group's root was alive, and remove_descendants returned 0 with no message while the child was alive. I ran the same probe on the functions sliced from the base 1543954c, and the output was identical. The base code trusted exit 0 in the same way: `ps -ef > "$snap" 2>/dev/null \|\| : > "$snap"` in remove_descendants and check_residue_gone, and `snap=$(ps -e -o pid,pgid) \|\| snap=""` in scan_group. The diff turned non-zero exits and hangs into 'unknown'. It neither introduced the exit-0 gap nor widened its reach. The acceptance ledger already discloses the 2 of 399 cases and says their cause was not established. Fix: requiring the runner's own row catches the header-only table, but by the finding's own words a table that lists the runner and drops another row still passes, so the class stands. | instance | - | - |
| 2 | correctness | tools/run-gates/run-gates.sh@865e2c66:1343 | low | low | confirmed | Observed. In the unread-table branch (tools/run-gates/run-gates.sh@865e2c66:1340-1345) the status of `kill -9` is dropped by `\|\| true`, a non-numeric pid skips the kill, and the printf runs unconditionally before `return 0`, so the `kill -0` survivor loop is never reached. Probe at a8e0631e with `ps(){ return 1; }` and a root already dead by `kill -0`: it printed 'so only 1373147 was killed and its descendants are unknown'. The base printed nothing in the same probe, so the diff introduced the line. It is reachable: arm_wall and run_outstanding_reap both walk every `.pid` that has no `.rc`, through run_leg_reap, so a root the wall killed is visited again at teardown. Only the diagnostic text is wrong; the kill is still attempted and the descendants are still called unknown. Fix: it offers `kill -0 "$1"` after the kill as an equal alternative to the kill's status. `kill -0` still succeeds on a just-killed process that its parent has not reaped, so a root that was killed could print 'could not be killed', which is a new false line. Keeping the kill's status avoids that. | unsound | - | gate:run-gates evidence |
| 3 | correctness | tools/run-gates/run-gates.evidence.test.sh@42cbd8b9:1544 | low | low | confirmed | The block is new in this diff. In the unread branch of remove_descendants the order is `kill -9`, then a forked `rm -f`, then the printf. The `wall` case polls only for dead roots, then sleeps 0.3 s and counts lines. I ran the sliced arm_wall, run_leg_reap and remove_descendants with read_ps_table stubbed to answer 3 and three pid files. With an `rm` stub that sleeps 1 s, the present wait counted 2 lines, and 3 once WALL_PID had exited. With the normal `rm` it counted 3 both ways. So the race is real and gives a false red over a correct runner, but only when one fork takes longer than about 0.3 s. It can never give a false green, hence low. Fix: arm_wall runs in the case's own shell, so WALL_PID is set there. My run of that wait ended correctly after the watcher exited, and the outer 600-tick bound still covers a watcher that hangs. `wall` is the only case that reads the output of a detached process; the others call their function synchronously. | sound | - | new:waits-for-one-event-and-reads-a-later-one |
| 4 | verification | tools/run-gates/run-gates.evidence.test.sh@42cbd8b9:1539 | medium | medium | confirmed | The `live` case writes both 1.pid and 1.tpid with the same root, and no other case that calls check_residue_gone writes a .pid. I ran the sliced functions from the pinned head. With the unread-table RESIDUE assignment replaced by `:` and the read answering 3, both files present still gave rc=1 and one 'did not answer' line, which is what sleep:live wants. With only 1.pid the mutant gave rc=0 and an empty RESIDUE, while the real code gave rc=1 and one line. With the scan_descendants assignment removed and a readable table, both files present still listed root and kid, so steady:live would read `listed`; with only 1.pid it gave rc=0 and empty. So the new arms cannot red when this changed branch breaks, although spec S5 is about that read. The shipped code is correct today, so the effect is contained to lost regression cover: medium. Fix: a case with only 1.pid separates the mutant from the real code in both directions, as the runs above show, and keeping `live` preserves the shared-breach `asked=1` check. | sound | - | class:observed-by-claim-no-arm-discharges |
| 5 | verification | tools/run-gates/run-gates.evidence.test.sh@42cbd8b9:1544 | low | low | confirmed | The ordering holds in the code at the pinned head. In the unread branch, remove_descendants does kill -9 "$1" (tools/run-gates/run-gates.sh@865e2c66:1341), then forks rm -f "$snap" (1342), then prints the 'did not answer' line (1343). arm_wall runs this in a detached, disowned subshell. The wall case polls only until no root is alive, sleeps a fixed 0.3 s, then counts the lines, so a third line delayed by that rm gives unknown2 against the wanted unknown3. The other callers run synchronously. I did not reproduce a red: with 60 parallel ps loops on this 32-CPU host, 60 rm forks all took under 200 ms. The margin can still be exceeded, because the repo's own record (memory/builds/aMeteredSweep/build/2026-10-09-build-TOOL-aMeteredSweep-1-research2-wsl.md:14) has an MSYS spawn at 818 ms under a neighbouring bar. The effect is an unlikely false red in one test case. The fix is sound: arm_wall is called with only a redirect, so WALL_PID is set in the case's own shell. The watcher exits after its last reap, and the outer 60 s wait bounds a hang. This is the only case that reads a detached writer's output. | sound | - | new:waits-for-one-event-and-reads-a-later-one |
| 6 | verification | tools/run-gates/run-gates.evidence.test.sh@42cbd8b9:1577 | low | - | refuted | The code is as described: tg_start comes from one bare `ps -W`, while the case reads through ps-steady. The failure it needs is not established. I ran `ps -W` 840 times on this MINGW64 host under 20 and then 60 parallel ps loops, and every call returned 0. The build's records (deviation-2, the acceptance ledger) document the MSYS abort only for `ps -ef`, and the finder's own six calls also returned 0. No cause was shown for any other nonzero exit of `ps -W` on an MSYS host. On Linux `ps` has no -W, so `other` is the expected answer there by design. The finding is graded low and its failure could not be established, so it is refuted. The proposed fix would do no harm: it decides by host and gives the no-winpid line its own word. | sound | - | - |
| 7 | verification | tools/run-gates/run-gates.sh@865e2c66:1314 | low | low | confirmed | At a8e0631ed4, `git grep PS_BREACHED -- tools` matches only run-gates.sh, at lines 1293, 1300, 1311, 1314, 2649, 5028 and 5277. The slices tg-fns.sh and cn-measure.sh, and the one in measure_legs.py, take function bodies only (plus GATE_REAP_BOUND), so line 1314 is in no fixture. No suite sets the variable either, so deleting the line reds nothing. The consequence holds by reading. With PS_BREACHED=1 inherited, read_ps_table skips its read, rc stays empty and it returns 3. The callers that declare no memory of their own are measure_foreign, the worker's remove_group_residue through scan_group, and resolve_procmon_scope, and each would then read unknown. The shipped line is correct today, so this is a missing regression arm and nothing misbehaves now. On the fix: the exported variable and the sliced line do red the steady cases when the line is deleted. The claim also names the line being moved below the first use (line 3448). A bare pattern still collects a moved line, and the fixture sources it before any case runs, so that half stays green. | instance | - | gate:run-gates evidence |
| 8 | intent | memory/builds/dTimedGlance/README.md:41 | low | low | confirmed | In the README at a8e0631ed4 the authored roster row reads `\| 1 \| TOOL-dTimedGlance-1 \| MISSING \|`. The generated region below it reads `Build status: CLOSED` and lists the unit CLOSED rev-1. The row is unchanged from the base, but there it was true: the base region read OPEN with 0 units and no spec. The diff closed the unit and re-rendered the region, so the diff introduced the contradiction. The roster form in memory/gotchas/two-answers-to-one-question.md records this exact shape and says to write no status into an authored roster. dSteadyBar's roster rows do read CLOSED. The effect is on a reader of the record only. On the fix: dropping the column follows the gotcha, which counted 31 of 144 rosters carrying a Status header, so a roster without one is the common form. Setting the row to CLOSED also ends the disagreement. This is the only such roster in the subject. | sound | amendment-leaves-its-other-half-standing | class:two-answers-to-one-question |
