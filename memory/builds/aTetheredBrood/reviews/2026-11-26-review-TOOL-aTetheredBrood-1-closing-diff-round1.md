**Serves:** diff-review TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8
**Caused-by:** TOOL-aTetheredBrood-1

# aTetheredBrood — closing diff review, round 1

*2026-11-26. A Tier-2 adversarial review of the aTetheredBrood build. The build makes gov end the processes its own work leaves behind, using owner.py's owner rules, tether.py's registry and per-session watcher, leak-rows.js's idiom refusals, the launcher shims and the leak_shapes gate leg. Five finder lenses ran, then four skeptic batches prompted to refute, then this synthesis. The security model was the review's first concern. Roles: finders gov-diff-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

Range: `78ea7efdc7032950ded3d26b43c6c6da661f6d94...0a8c61518a7d7053fa8fed39230520b4048b1092`. **Round: 1.**

## Verdict: CLEAN WITH FIXES

There are 8 items from 8 raw confirmed findings, one item per finding: 0 blocker, 1 high, 5 medium, 2 low.
That tally is the same whether it is counted by item or by raw confirmed finding.
No confirmed finding says the build ends a process it must not end.
The security lens returned 0 findings.
The worst item is a verification gap: two of rule 2's three protections, the caller's own chain and a live registered owner, have no check that can fail.
Three items are watcher or monitoring defects that leave leftovers standing longer than they should, or misreport their counts.
One item is a record that says CLOSED while three of its acceptance criteria are still owed.

Review shape: intensity full, raw 8, confirmed 8, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdict handling: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound, 1 judged UNSOUND, 1 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- The INSTANCE-ONLY fix cures the cited instance and leaves its class standing.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic (ids 5 and 6, both from high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 11 spec documents were supplied as `specs`, beside the range's commit messages.
- Checklist: 71 items were acquired from `--for-diff 78ea7efdc7032950ded3d26b43c6c6da661f6d94..HEAD`, split across the lenses as security 15, correctness 14, seams 14, verification 14, intent 14.
- By design: the caller's byDesign list.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twins were flagged.
- Every count above is zero where zero is required, so this run is complete. The security lens's zero is evidence from a lens that returned, but it is not proof of absence.

## HIGH

### H1. Two of rule 2's protections have no check that can fail (id 4)

- **Where:** `tools/process-monitor/owner.py@bec8c1cb:810`.
- **What is wrong:** Rule 2 keeps a process when any of three things holds: `pid in owners_alive` (a live registered owner, such as the harness), `pid in named`, or `pid in own_chain` (`repo["self"]` and its ancestry).
- Only the `named` part has a check that can fail. `test_every_owner_rule_decides_its_row` deletes the whole `# rule 2` line, and fixture row 104 is kept by `named` alone.
- An in-memory copy of owner.py with `pid in owners_alive or ` removed gave `selftest.scan_owner_mismatch` an empty mismatch list. The copy with ` or pid in own_chain` removed did the same.
- Every selftest function about owners, rules, trees, kept rows or chains also passed against both copies.
- No leak_shapes.py case targets either part.
- As a control, removing each of rule 5's three parts turned the table red, so the gap is specific to rule 2.
- **Consequence:** A change could drop the protection of the sweeping process's own ancestry, or of a live registered owner, and the selftest and all 14 leak_shapes cases would stay green. Both protections are security-model guarantees: never end the caller's own chain, and never end the harness. Nothing is wrongly ended today. The arm's name says every rule is decided, which misleads the next change that touches these guarantees.
- **Fix (skeptic judged it SOUND):**
  - In `build_owner_fixture` (`tools/process-monitor/selftest.py@4170cfd1:1444`), add a row that carries a gone session's identity and is an ancestor of `OWNED_REPO["self"]` (900). Expect it KEPT by rule 2.
  - Add a second row whose pid is an ALIVE registered `owner_pid` that no identity names. Expect it KEPT by rule 2.
  - Add one break per part (`or pid in own_chain` -> ``, and `pid in owners_alive or ` -> ``), and assert that each broken copy gets its own row wrong.
  - The build must run the in-memory probe again and see a non-empty mismatch for both.
- **Left-shift gate:** Extend the owner-rule arm from deleting whole tagged lines to removing one part at a time, for every rule that combines conditions with `or`. Each part then needs a fixture row that only it decides. This is the `rule-stated-with-no-check-that-fails` class.

## MEDIUM

### M1. A hung watcher that is still alive blocks every replacement, while the hook prints "started again" (id 1)

- **Where:** `tools/process-monitor/tether.py@3ea9988b:570`, with the hook's line at `tools/process-monitor/procmon-hook.js@13e59057:264-272`.
- **What is wrong:** `check_watch_held` (lines 566-574) treats an older watcher as holding the slot whenever its pid and start time are alive. It never calls `check_fresh`.
- The hook (tools/process-monitor/procmon-hook.js@13e59057:194) reads a heartbeat older than 3 ticks as `stale` and runs `register --watch`, which exits 0 (tools/process-monitor/tether.py@3ea9988b:749-751).
- The new watcher finds that the slot is held. `write_heartbeat` returns False, `run_tick` returns 0 (line 637), and the new watcher exits at its first tick.
- `renderHeartbeat` (line 207) still prints `; started again`.
- A probe confirmed it: a heartbeat with this process's own pid and start time and `at=0` gave `check_fresh=False` and `check_watch_held=True`.
- **Consequence:** This happens when a watcher stays alive but stops writing its heartbeat, for example a tick stuck in `read.table` or `judge`, or a `write_record` that keeps failing. The session's leftovers are never cleaned up, and every throttle window prints a false recovery line. Nothing wrong is ended.
- **Fix (skeptic judged it SOUND):**
  - Have `check_watch_held` also require `check_fresh(beat, table, time.time())`, so that only a fresh older watcher holds the slot.
  - Optionally, have the hook read the heartbeat again after registering, before it prints "started again".
  - Probe: a live pid whose heartbeat `at` is more than 3 ticks old must not hold the slot, and a newer watcher must then write its heartbeat.
- **Left-shift gate:** Add a census selftest case that asserts the hook's stale test and the watcher's held test give the same answer for every pair of fresh/stale and alive/dead. Better still, derive both from one function. This is the `two-answers-to-one-question` class.

### M2. An `off` heartbeat outlives its mode, so the watcher is never started again (id 3)

- **Where:** `tools/process-monitor/procmon-hook.js@13e59057:193`.
- **What is wrong:** `readHeartbeat` tests `hb.mode === 'off'` before the staleness test (`age > 3*hb.tick || !checkAlive(hb.pid)`).
- When the mode is off, the watcher writes an `off` heartbeat with `exiting=true` (tether.py `run_tick` lines 609 and 636) and exits. Nothing removes that file.
- After the owner sets the conf back to reap, the hook still reads that dead, hours-old heartbeat as `off`.
- `runOwnerHalf`'s `lost` covers only missing, unreadable and stale heartbeats, so the hook never runs `register --watch` again.
- Probe: an `off` heartbeat with pid 999999, two hours old, gave `off 7200` where `stale` was expected.
- **Consequence:** The README's "Taking it out" section and `.process-monitor.conf` both tell the owner to switch the mode off. After switching it back, every session already running keeps printing "the owner cleanup is off" against a conf that says reap. Under rule 7d no other session's watcher may end that session's cut-off calls while the session lives, so its leftovers stay until it ends. No process is wrongly ended.
- **Fix (skeptic judged it SOUND):**
  - In `readHeartbeat`, run the staleness test before the `off` test, or report `off` only while the heartbeat is fresh.
  - A dead watcher's `off` heartbeat then reads as stale and is registered again. If the conf is still off, the new watcher simply exits.
  - Alternatively, have the watcher delete its own heartbeat when it exits for mode off.
  - Add a suite case: an `off` heartbeat with a dead pid, older than 3 ticks, must read as stale and must trigger registration again.
- **Left-shift gate:** Add a hook selftest table that crosses every heartbeat mode with fresh/stale and alive/dead and asserts the classification of each, so that a mode test above the staleness fallback reds. This is the `guard-above-a-fold-makes-its-fallback-dead` class.

### M3. The launcher shim's acceptance test and its 30 s bound are unchecked (id 5) (PINNED)

- **Where:** `tools/lib/launcher-owner.sh@0b6d904d:22`. The same code is copied byte for byte into push-main.sh, `.githooks/pre-push` and post-merge.sh. The only failure stub is at `tools/push-main.test.sh@747266ac:2244`.
- **What is wrong:** Before it exports the answer, the shim tests two things: the answer matches the chain grammar `^$el(;$el)*$`, and it contains `"$1:$pid:"`. The `timeout 30` bound is applied when `type -P timeout` finds it.
- Case 57's stub has two modes only: a well-formed chain that names the launcher, or exit 3 (`LO_FAIL`).
- Spec 5 AC5 requires four replacements: exit 3, an `x:y` answer, a valid chain without this launcher, and a 60 s sleep. The ledger records all four as observed, but only exit 3 was committed as an arm. (PINNED)
- With the test replaced by `[ -n "$out" ]`, the mutant exported both `x:y` and `push-main:1:2`, and every committed arm still passed.
- Removing `timeout 30` fails no gate.
- **Consequence:** A regression could export a malformed chain, or one that names another launcher, to the bar's children, or let a hung registration hold a push, and no gate would fail. The skeptic graded it medium, not high: the real tether.py builds the chain itself, and the shim fails open, so the worst effect is UNSURE or FOREIGN judgments.
- **Fix (skeptic judged it SOUND):**
  - In push-main.test.sh case 57, add the three missing AC5 stub modes: `LO_FAIL=shape` (prints `x:y`), `LO_FAIL=other` (a valid chain without `push-main:<pid>:`) and `LO_FAIL=hang` (sleeps 60).
  - For each, assert rc 0, exactly one not-registered line, and `lo_env = "unset "`. For the hang mode, also assert that the landing finishes well under 60 s plus the stub's run time. (PINNED)
  - Watch each arm go red against the `[ -n "$out" ]` mutant, and with `b=(timeout 30)` removed.
- **Left-shift gate:** Make the acceptance ledger's "observed" rows name the committed arm that discharges them, and have a check refuse an observed row with no arm. This is the `observed-by-claim-no-arm-discharges` class.

### M4. Unit 7 and the build say CLOSED while AC9, AC10 and AC13 are owed (id 6)

- **Where:** `memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md@0f7c8d92:3`, and `memory/builds/aTetheredBrood/README.md@c0fa3d83:62`.
- **What is wrong:** The spec reads `Status: CLOSED`, and the README reads `Build status: CLOSED`.
- The acceptance ledger (`2026-11-25-build-TOOL-aTetheredBrood-7-1-acceptance-ledger.md@b440abba:9-11`) lists three criteria as "OWED AT THE CLOSE": the AC9 30-minute soak (T6), the AC10 cost bound (T5) and the AC13 TOOL-aReapedSpinner-13 probe.
- AC10's only timing figures are -82.1 ms in one run and +261.8 ms (exit 1) in another, so the 50 ms bound has never been shown to hold.
- BACKLOG.md:6 keeps TOOL-aReapedSpinner-13 as "KEEP, owed". Spec 7 section 4 allows only two outcomes: CLOSED on the probe, or KEEP with the measured wait. "KEEP, owed" is neither.
- RUN.md shows the phase as REVIEWING.
- **Consequence:** The intent's D1 requires G1 to G4 to be evidenced by T1 to T8. A reader of the status, or the next change, will take T5, T6 and the re-judged row as proven. The skeptic graded it medium, not high: the owed items are written down in three records and no shipped code is affected.
- **Fix (skeptic judged it SOUND):**
  - Keep TOOL-aTetheredBrood-7 open, and the build not CLOSED, until the main loop runs the three.
  - Run `soak.py` with its defaults (AC9) and `cost.py --base 3d6c1702` at 60 rounds (AC10), and write their figures into the measurements record.
  - Run the signal-9 turnstile probe, and write either CLOSED or KEEP with the measured wait for TOOL-aReapedSpinner-13.
  - Alternatively, set the status back to IN-PROGRESS and name the owed list.
- **Left-shift gate:** Add a memory-hygiene check that refuses `Status: CLOSED` on a unit whose acceptance ledger still lists any criterion as OWED. This is the `rule-stated-with-no-check-that-fails` class.

### M5. The leak rows miss any idiom inside a double-quoted command substitution (id 7)

- **Where:** `tools/hooks/leak-rows.js@dbb36783:35`.
- **What is wrong:** `buildLeakView` calls `sg.buildCommandView`, which blanks double-quoted text. A `$(...)` inside double quotes is still a command in bash, but `scanSegments` and `scanSubstitutions` never see it.
- `scanLeaks` returns `[]` for each of these:
  - `x="$(tail -f log | grep -m1 READY)"`
  - `read -t 5 <<< "$(tail -f /dev/null)"`
  - `echo "$(read -t 5 < <(tail -f /dev/null))"`, which is the observed 911-process idiom itself.
- The unquoted forms are caught: `x=$(tail -f x | head -1)` gives R2, and `cat <(tail -f x)` gives R1 and R2.
- Neither the leak-rows.js header's "does not see" list, nor help/process-cleanup.md:114, nor BY-DESIGN item 7 names this limit.
- **Consequence:** The brief's G1 promises that the known leaking idioms are refused before they run. The commonest wait shape, a following tail piped to `grep -m1` and captured in a quoted variable, runs unrefused and leaves its tail behind. Rule 7c reads that tail as UNSURE, so it stays until its session ends. The catalogue leg's `--scan` mode uses the same predicate, so gov's own scripts get the same miss. The effect is contained: the rows are hygiene, and the tail is ended when its session ends.
- **Fix (the skeptic judged the finder's fix INSTANCE-ONLY; this is the skeptic's class-level fix):**
  - Scan the body of every `$(...)` and backtick substitution in every context where bash runs it as a command: inside double quotes, and inside the body of a heredoc whose delimiter is unquoted (`<<EOF`).
  - Pass each body through `scanLevel` at the enclosing depth and timed state, the way process-substitution bodies are scanned.
  - Add red twins to AC1's hit table for the quoted forms and for the unquoted-heredoc form.
  - The finder proposed scanning substitutions inside double quotes only. That cures the cited instance alone, because the unquoted-heredoc context is left standing.
- **Left-shift gate:** Make the AC1 hit table cross every leak idiom with every context where bash runs a substitution (unquoted, double-quoted, unquoted heredoc, process substitution). The table reds when a context is missing. Recorded as `new:quoted-view-blanks-a-substitution-bash-runs`.

## LOW

### L1. A rule-2 process that step 3 keeps is counted as a kept leftover (id 2)

- **Where:** `tools/process-monitor/tether.py@3ea9988b:65`.
- **What is wrong:** `PROTECTED_REASON` recognises rule 2 only by a reason that starts with `2 `, optionally after `8 its native child N: `.
- owner.py's step 3 (lines 934-935) keeps both rule-2 and rule-5 rows under one reason, `step 3 under leftover N, kept by rule 2 or 5`, and the regex never matches it.
- `derive_counts` (line 298) therefore counts an owner process, or a process in the reader's own chain, as found and kept.
- **Consequence:** The harness or an owner process shows up in found/kept in the heartbeat and in `tether.py sweep`, which is what the regex was written to prevent. KEPT is never a kill target, so only the figures are wrong, and only on a narrow path: a protected process with no evidence of its own, standing below a LEFTOVER.
- **Fix (the skeptic judged the finder's fix UNSOUND; this is the skeptic's corrected fix):**
  - Split owner.py's step-3 KEPT branch into two reasons: `step 3 under leftover %d, 2 an owner process, or this reader's own chain` for rule 2, and `step 3 under leftover %d, 5 ...` for rule 5.
  - Widen `PROTECTED_REASON` to `r"(?:8 its native child [0-9]+: )?(?:step 3 under leftover [0-9]+, )?2 "`.
  - Add a `derive_counts` case where a step-3 rule-2 row must not be counted and a step-3 rule-5 row still is.
- **Left-shift gate:** Add a selftest that runs every reason string owner.py can emit through `PROTECTED_REASON` and asserts the rule it names, so that a reason spelled outside the regex reds. This is the `a-spelling-change-strands-its-readers` class.

### L2. The build README's roster misnames unit 5's launchers and the unit count (id 8)

- **Where:** `memory/builds/aTetheredBrood/README.md@c0fa3d83:55`, and line 36.
- **What is wrong:** Roster row 5 says "the gate runner, the lander and the unattended driver publish an owner token". The unit actually built the lander, the pre-push hook and post-merge.sh, and spec 5 rules out any edit to run-gates.sh and unattended.sh. Line 36 says "seven units", while the roster lists eight and the build index says `8 unit(s)`.
- **Consequence:** A reader of the README will believe the runner and the unattended driver carry PROCMON_OWNERS. In fact only the session's call or the hook owns their trees. There is no effect on behaviour.
- **Fix (skeptic judged it SOUND):**
  - Reword row 5 to match spec 5's title: "the lander, the pre-push hook and the post-merge bar each declare themselves an owner; the runner and the unattended driver are owned by the call or hook that started them".
  - Change "seven units" to "eight units, the eighth adopted at the build".
- **Left-shift gate:** When a spec's scope is amended, re-read the build README row that restates it, and have the build-README slot contract compare the stated unit count with the roster. This is the `amendment-leaves-its-other-half-standing` class.

review-shape kind=diff-review round=1 intensity=full at=synth raw=8 confirmed=8 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=5 low=2 agents=10 out-tokens=119851 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/process-monitor/tether.py@3ea9988b:570 | medium | medium | confirmed | Checked against the code. check_watch_held (tools/process-monitor/tether.py@3ea9988b:566-574) checks only exiting, the owner, that the other watcher is older and that its pid/start is ALIVE. It never calls check_fresh. write_heartbeat (577-587) returns False when any heartbeat path is held, and run_tick then returns 0 (line 637), so the new watcher exits at its first tick. The hook (tools/process-monitor/procmon-hook.js@13e59057:194) marks the beat 'stale' when age > 3*tick even though the pid is alive. It then calls runRegister, `register --watch` exits 0 (tools/process-monitor/tether.py@3ea9988b:749-751), and renderHeartbeat line 207 prints '; started again'. The path needs a watcher that is alive but not writing: a tick blocked inside read.table or judge, or a write_record that keeps failing, which write_heartbeat ignores. That path is narrow. Its effect is that the session's leftovers are not cleaned up and a false recovery line is printed. Nothing wrong is ended, so this is medium. | sound | - | class:two-answers-to-one-question |
| 2 | correctness | tools/process-monitor/tether.py@3ea9988b:65 | low | low | confirmed | tools/process-monitor/owner.py@bec8c1cb:934-935 gives a FOREIGN row that step 3 reaches under a leftover the verdict KEPT with the reason 'step 3 under leftover N, kept by rule 2 or 5', whether check_protected_row (rule 2: an owner process, a named owner pid or the reader's own chain) or check_elsewhere (rule 5) matched. PROTECTED_REASON (tools/process-monitor/tether.py@3ea9988b:65) is anchored by .match at '2 ' or '8 its native child N: 2 ', so it never matches that reason. derive_counts (298) therefore counts the rule-2 row as found and kept. The path is narrow: the protected process has to carry no evidence of its own (rule 1 FOREIGN) and stand below a LEFTOVER. KEPT is never a target, so only the figures are wrong. | unsound | - | class:a-spelling-change-strands-its-readers |
| 3 | seams | tools/process-monitor/procmon-hook.js@13e59057:193 | medium | medium | confirmed | I confirmed this in the code. In procmon-hook.js, readHeartbeat checks `hb.mode === 'off'` on the line before the staleness test (`age > 3*hb.tick \|\| !checkAlive(hb.pid)`), so an 'off' heartbeat reads as 'off' whatever its age or pid. In tether.py run_tick, line 609 sets status=0 when the mode is off, and line 636 writes the heartbeat with exiting=true. The watcher then exits, and nothing removes the file. In runOwnerHalf, `lost` covers only missing, unreadable and stale, and register runs on its own only at SessionStart. So within a session that is already running, setting the mode back to reap never restarts the watcher, and the hook keeps printing 'the owner cleanup is off'. The effect is contained: the leftovers are not ended until the session ends or a new session starts. No process is wrongly ended. | sound | - | class:guard-above-a-fold-makes-its-fallback-dead |
| 4 | verification | tools/process-monitor/owner.py@bec8c1cb:810 | high | high | confirmed | I re-ran the probe. I loaded owner.py in memory with `pid in owners_alive or ` removed, then with ` or pid in own_chain` removed, and called selftest.scan_owner_mismatch on each copy. Both returned []. Only removing ` or pid in named` produced a mismatch, on row 104. I also ran every selftest function whose name mentions owner, rule, tree, kept or chain against both copies, with check intercepted: none failed. A grep of leak_shapes.py finds no case that targets own_chain or owners_alive. test_every_owner_rule_decides_its_row removes only whole tagged lines, so it reports rule 2 as decided while two of its three protections, the caller's own chain and a live registered owner, have no check that can fail. As a control, I removed each of rule 5's three disjuncts in check_elsewhere, and each one turned the table red. So the gap is specific to rule 2. Nothing is wrongly ended today, but the test misleads the next change that touches a security guarantee, which is high under the rubric. | sound | - | class:rule-stated-with-no-check-that-fails |
| 5 | verification | tools/lib/launcher-owner.sh@0b6d904d:22 | high | medium | confirmed | I read tools/lib/launcher-owner.sh@0b6d904d:16-22. The acceptance test is the `^$el(;$el)*$` grammar match together with the `*"$1:$pid:"*` membership check, and `timeout 30` is added only when `type -P timeout` finds it. In tools/push-main.test.sh, case 57 (lines 2190-2250) has a stub tether.py with exactly two modes: it prints a well-formed chain naming the launcher, or it exits 3 when LO_FAIL is set. No arm stubs an `x:y` answer, a valid chain without this launcher, or a hang. A grep over tools/ and .githooks found no other suite that drives write_launcher_owner. Spec 5 AC5 (lines 280-284) requires all four replacements and is red when a failed registration exports its answer or holds past 30 s. So a mutant that accepts any non-empty output, or one with the timeout removed, passes every committed arm, as the finder says. I graded it medium, not high. It is a gap in test coverage. The real tether.py emits the chain itself, and the shim fails open in every case, so a regression has a contained effect: the wrong owner chain would be exported, which leads only to UNSURE/FOREIGN judgments. | sound | - | class:observed-by-claim-no-arm-discharges | (PINNED)
| 6 | intent | memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md:3 | high | medium | confirmed | Spec 7 line 3 reads `Status: CLOSED`, and README.md line 62 says `Build status: CLOSED`. The acceptance ledger at line 11 lists AC9's and AC10's long forms and AC13's TOOL-aReapedSpinner-13 probe as 'OWED AT THE CLOSE'. Ledger line 27 records AC9 as owed. Ledger line 28 and measurements line 23 record AC10's time half at -82.1 ms in one run and +261.8 ms (exit 1) in another, so the 50 ms bound has not been shown to hold. memory/builds/aTetheredBrood/BACKLOG.md:6 and the rejudged-rows file both keep the row as 'KEEP, owed'. That matches neither verb in spec 7's section 4 table: CLOSED by the probe, or KEEP with the measured wait. RUN.md shows the phase as REVIEWING, so the close that owes these runs has not happened, yet the status already says CLOSED. I graded it medium. The owed items are written down in three records and no shipped code is affected, but the status line misstates what was proven. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 7 | intent | tools/hooks/leak-rows.js@dbb36783:35 | medium | medium | confirmed | I ran scanLeaks from tools/hooks/leak-rows.js with node. It returns [] for `x="$(tail -f log \| grep -m1 READY)"`, for `read -t 5 <<< "$(tail -f /dev/null)"` and for `echo "$(read -t 5 < <(tail -f /dev/null))"`. It returns R2 for the unquoted `x=$(tail -f x \| head -1)`, and R1 plus R2 for `cat <(tail -f x)`. The cause is buildLeakView (line 34). It calls sg.buildCommandView, which blanks double-quoted text, so scanSegments and scanSubstitutions never see a `$(...)` inside quotes. The leak-rows.js header's 'does not see' list names run time, eval, scripts, heredocs fed to a shell, and the quoted view misreading text because of an apostrophe. help/process-cleanup.md:114 names run time, eval and scripts. BY-DESIGN item 7 names the same three. None of them covers a command substitution inside double quotes, and bash runs that substitution as a command. The effect is contained: the rows are hygiene, and the tail left behind is ended when its session ends. That makes it medium, not blocker. | instance | - | new:quoted-view-blanks-a-substitution-bash-runs |
| 8 | intent | memory/builds/aTetheredBrood/README.md:55 | low | low | confirmed | I read memory/builds/aTetheredBrood/README.md. Line 55, roster row 5, says 'the gate runner, the lander and the unattended driver publish an owner token'. The spec 5 title says 'the lander, the pre-push hook and the post-merge bar each declare themselves an owner', and spec 5 line 64 rules out any edit to run-gates.sh and unattended.sh. Line 36 says 'seven units' while the roster lists eight, and the build index says '8 unit(s)'. This is wrong prose in a build record with no effect on behaviour, so it is low. | sound | - | class:amendment-leaves-its-other-half-standing |
