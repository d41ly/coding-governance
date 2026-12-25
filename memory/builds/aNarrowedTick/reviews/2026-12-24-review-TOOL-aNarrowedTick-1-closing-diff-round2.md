**Serves:** diff-review TOOL-aNarrowedTick-1 TOOL-aNarrowedTick-2
**Caused-by:** TOOL-aNarrowedTick-1

# Closing diff review, round 2: aNarrowedTick units 1 and 2, the repair of round 1's eleven items

Node `a` · 2026-12-24 · Tier-2 · on `branch/focused-bell-ce5720` · adversarial fan through `tier2-review.js` (5 finder lenses, then 4 skeptic batches, then this synthesis). The range holds two repair commits, `89f7917d05` for unit 1 and `da842fd765` for unit 2. The review also read `tools/runtime/resume-tick.sh` at `c15b0eade3`, a later commit outside the range that makes the stop report post as this node.

**Reviewed range:** `281f3e208ffa21c9c557dcbc7eb8a9c04bb89b0a...da842fd76508847bf591ca522078f2539f849446`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

**No item should stop the push.** There is no blocker and no HIGH. Two items are MEDIUM and three are LOW.

One item, M1, is wrong shipped behaviour, on a narrow path: a posted owner item can lose its push and be logged as unreported. The other four are two gaps in checks and two specs that describe replaced code.

Ten of round 1's eleven items are closed. Round 1's M2 is closed for the cause it named and open for a second cause, which is M1 below.

`c15b0eade3` adds no defect to shipped behaviour. It leaves one check weaker (M2 below) and one spec out of date (L3 below).

## Review shape

Intensity **full** · raw **7** · confirmed **6** · refuted **0** · merged **1** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 1 | 0 | 1 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated, by item: **0 BLOCKER · 0 HIGH · 2 MEDIUM · 3 LOW** (5 items).

Adjudicated, by raw confirmed finding: **0 BLOCKER · 0 HIGH · 2 MEDIUM · 4 LOW** (6 findings).

The tallies differ because ids 3 and 7 describe one defect and form one item, M2. Every finding keeps its binding grade.

Id 2 is a duplicate of id 1. The appendix shows its row as `refuted`, but the harness counts it as merged, and it is counted nowhere else.

Citations are blob-pinned: the eight characters after `@` are the file's blob. The blob is the one at `da842fd765` unless the item names another commit.

## Run integrity

- Lenses **5/5** returned, **0 DIED**. Skeptic batches **4/4** returned, **0 DIED**.
- **0** contradictory verdicts demoted to unverified, **0** orphaned duplicate refutations demoted to unverified.
- **1** duplicate refutation counted as a merged confirmation (id 2), **0** spurious verdicts discarded, **0** duplicates.
- Fixes on confirmed findings: **2** judged sound (ids 1, 7), **0** judged UNSOUND, **2** judged INSTANCE-ONLY (ids 5, 6), **0** none proposed, **2** NOT JUDGED (ids 3, 4). An unjudged fix is the finder's proposal and nothing more.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **1** RE-GRADED by the skeptic (id 7, low to medium).
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 31 items, acquired by the harness from `--for-diff 281f3e208ffa21c9c557dcbc7eb8a9c04bb89b0a..da842fd76508847bf591ca522078f2539f849446`, each assigned to exactly one of 5 lenses: security 7, correctness 6, seams 6, verification 6, intent 6.
- By design: the caller's byDesign.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: `unclassed` is refuse; 31 class slugs handed; 258 leg names read from `tools/gate-legs.json`.

No lens or batch died and no finding is outstanding. The skeptics judged from source and one small probe, so this review ran no whole tick and no suite.

## Is each round 1 item closed?

The checks named here are the repair's own. The build's ledgers record each one run by hand and seen red. They also say that the two legs, `runtime selftest` and `runtime owner fixtures`, did not run in the fix pass.

| Round 1 item | Closed? | What the repair did |
|---|---|---|
| H1, the remote's credential in the health log | yes | The event holds the slug and the exit, and no text of the verb. `stopped-refused` plants a credential in the remote's URL and finds none in the log. The tick's own output still shows the verb's line, as round 1's fix allowed. |
| M1, one long stop raising many items | yes | The reader goes back past its window to the last normal reply. `stopped-cleared` grows one stop past the window and gets one key. |
| M2, a posted item logged as unreported | **partly** | The second scan is gone, a scan timeout is a named refusal, and the tick looks for the posted line before the exit. A driver that times out after posting still loses the line: M1 below. |
| M3, the present-owner check passing with the owner absent | yes | The owner's transcript is dated ahead, and the case asserts that the owner was still present. |
| M4, a refusal hidden behind another prefix | yes | `run_tick` adds a `resume-tick: exited <n>` line with the reason. The `one-build` plant checks it. |
| M5, no non-slug value tried | yes | The plant now tries `../x`, `a/b`, `.x` and `a b`. |
| L1, the help listing only some lines | yes | The paragraph states one rule over all the lines. No check covers a new outcome word; the ledger says so. |
| L2, a timed-out tick described as not run | yes | `run_tick` prints `timed out` and keeps what the tick printed. The plant checks the bound. |
| L3, the `not read` branch unchecked | yes | A run with no transcript now stands in `stopped-refused`. The arm for a missing runtime kit was not built; the ledger gives the reason. |
| L4, one reason for an unread fleet tag | yes | The plant makes the tag unreadable and expects one line. |
| L5, a failed mailbox read passing as empty | yes | `World.read_rows` raises when the read fails. |

## MEDIUM

### M1. A posted owner item loses its push and is logged as unreported when the driver times out after posting (id 1)

- **Stops the push:** no.
- **Where:** `tools/runtime/resume-tick.sh@ea94449f:917`, caused at `tools/runtime/owner_items.py@c5d2b843:140` in `run_kit_verb` and at line 368 in `raise_owner_item`. The code is the same at `c15b0eade3`.
- **What is wrong:** The driver prints `mail — posted <id>` once the item is in the mailbox, and then rings the mail bell with no time limit of its own. If the whole call passes `DRIVER_TIMEOUT_S`, `run_kit_verb` returns exit 124 and drops everything the driver had printed. `raise_owner_item` then finds no posted line and returns before it pushes. The tick finds no posted line either, so it logs `session-stop-unreported`.
- **Consequence:** The item is in the mailbox, but its one push is never sent, because the next tick finds the item already open and stops there. The health log says that the stop was not reported. The repair's comment that a posted item leaves `session-stopped` "whatever the call's exit" is false on this path. The item is neither lost nor repeated, and the path needs a very slow driver call.
- **Evidence:** The finder ran the real `raise_owner_item` over a stub driver that prints a posted line and then sleeps past a shortened bound. It printed the timeout line, returned exit 124 and pushed nothing. A skeptic's probe showed that the timeout exception still holds the printed line.
- **Fix (judged sound):**
  1. In `run_kit_verb`, return the partial output on a timeout: exit 124, the exception's `stdout` decoded as UTF-8 where it is bytes, or an empty string, and the timeout line.
  2. In `raise_owner_item`, test for the posted line before the exit. Where it is present, print it and the item line, then push, whatever the exit.
  3. The tick needs no change: its existing arm then logs `session-stopped`.
- **Left-shift gate:** An arm in the `runtime owner fixtures` leg with a stub driver that prints a posted line and outlasts a shortened `DRIVER_TIMEOUT_S`. It expects one push and the posted line in the output, and it is red on today's code.

### M2. The check that the tick posts as this node can pass on an inherited variable (ids 3, 7)

- **Stops the push:** no.
- **Where:** `tools/runtime/owner_fixture.py@9dce88e2:332`, in `World.run_tick`. It matters since `c15b0eade3`, where the tick sets the variable at `tools/runtime/resume-tick.sh@ff3def02:908`.
- **What is wrong:** Since `c15b0eade3` the driver accepts the tick's post only because the tick passes `GOV_MAIL_SENDER=node`. The fixture says it starts the tick as a scheduler does, but it removes only `CLAUDE_CODE_SESSION_ID` and the `GIT_` variables. A `GOV_MAIL_SENDER` already in the environment goes through to the tick.
- **Consequence:** Where `GOV_MAIL_SENDER=node` is inherited, `stopped-tick` stays green even if the tick stops setting it. A real scheduled tick would then report no stop, which is the fault `c15b0eade3` repaired. Shipped behaviour is right, and in an ordinary shell the check still goes red.
- **How it is reached:** Both finders named an act under a supervisor, and that route is wrong, because an act's environment is filtered. The real route is a bar that a supervisor runs: its launcher exports the variable (`tools/runtime/resume-tick.sh@ff3def02:1120`), and `run_command_item` in `supervise.py` starts the bar with no filter. The leg is a held self-test leg, so `GATE_SELFTESTS` must be set as well. Any shell that exports the variable also reaches it.
- **Grades:** Id 3 keeps LOW and id 7 keeps MEDIUM, each its binding grade. The item takes the higher.
- **Fix (judged sound on id 7; not judged on id 3, which proposes the same change):** Drop the variable in the same comprehension: `k not in ("CLAUDE_CODE_SESSION_ID", "GOV_MAIL_SENDER")`.
- **Left-shift gate:** The fix restores the check in the `runtime owner fixtures` leg. Prove it once: export `GOV_MAIL_SENDER=node`, remove the assignment at line 908 in a scratch copy, run `--case stopped-tick`, and see AC1 go red. The class is on file as `memory/gotchas/fixture-inherits-ambient-machine-state.md`, so add this instance there.

## LOW

### L1. Two outcomes of the new one-build lease read have no check (id 4)

- **Stops the push:** no.
- **Where:** `tools/runtime/resume-tick.sh@ea94449f:1015`, for the failed read at lines 1013 to 1015 and the fleet comparison at line 1027.
- **What is wrong:** Under `--build` the tick now reads one lease with `--lease status build <slug>` and parses that row itself. No fixture makes the read fail, and none plants a lease that another node holds. The fixture's driver always exits 0 and both its rows carry tag `a`. The ledger records the failed read as seen by hand only.
- **Consequence:** Two later regressions would leave `one-build` green. If the driver's exit went unread, a remote that did not answer would print that this node holds no lease, which is a false reason. If the fleet comparison were lost, a start could run a supervisor on another node's lease. The shipped code handles both cases correctly. The comparison itself is older than this range and had no check before it either.
- **Fix (not judged; the finder's proposal only):** Add two direct ticks to `run_plant_one_build` in `tools/runtime/run.py`, before any supervisor of the build starts.
  1. Make the fixture driver's `--lease status` exit 2 when a marker file stands beside it. Run `--build fx` and expect exit 0, empty standard output, the one line `resume-tick: supervisor — not checked · --lease status build fx did not answer` on standard error, and no `fx.` file.
  2. Rewrite the build's row in `lease.tsv` with fleet tag `b`. Run `--build fx` and expect only the `holds no live or held build lease of it` line and no `fx.` file. Then restore the row.
- **Left-shift gate:** Those two ticks in the `runtime selftest` leg. Stage the first red by ignoring the driver's exit, and the second by dropping the fleet comparison.

### L2. Unit 1's spec still describes the old reporting of a failed or slow tick (id 5)

- **Stops the push:** no.
- **Where:** `memory/builds/aNarrowedTick/spec/2026-12-23-spec-TOOL-aNarrowedTick-1.md@680e1ddb:134`, the blob at `c15b0eade3`. The same line is `@1d2171ed:119` at `da842fd765`. The code is `tools/runtime/run.py@02dca664:155`.
- **What is wrong:** The repair rebuilt `run_tick`. Output goes to a scratch file, a non-zero exit adds `resume-tick: exited <n>`, and an expired bound adds `resume-tick: timed out`. The spec mentions none of these and still names `resume-tick: not run · TimeoutExpired`, which the code no longer prints. Deviation 2 covers the single lease read only.
- **Consequence:** A reader of the closed spec gets a line that no longer exists and no reason for the scratch file. Behaviour is right. A comment in the code gives the reason, and the plant goes red if the pipe returns.
- **Fix (the skeptic's class-level fix):** Record deviation 3 for unit 1 and fold it into every place that describes this behaviour:
  1. Section 4 `run.py`: the `exited` and `timed out` lines, and the scratch file, used because a surviving child holds a pipe open past the bound.
  2. Section 4 `The fixture`: the bad-conf and past-the-bound cases of `one-build`.
  3. AC5 and its `Red when`: the refusal with another prefix, and the expired bound.
  4. The section 7 `New arm` line for `one-build`: the two added staged breaks.
- **The finder's proposal**, section 4 `run.py` and AC5 alone, cures the cited instance only.
- **Left-shift gate:** No leg compares a spec's prose with the code. Record the instance under the class `amendment-leaves-its-other-half-standing`, so the next fix pass is asked whether each repaired behaviour is folded into its spec.

### L3. Unit 2's spec still describes the sender that `c15b0eade3` replaced (id 6)

- **Stops the push:** no.
- **Where:** `memory/builds/aNarrowedTick/spec/2026-12-23-spec-TOOL-aNarrowedTick-2.md@1d8fcabe:177`, the blob on this branch's tip. The same line is `@f6559736:176` at `c15b0eade3`. The other line numbers below are in `1d8fcabe`.
- **What is wrong:** Step 2 of section 4 `The tick` says that the call runs with `CLAUDE_CODE_SESSION_ID="${CLAUDE_CODE_SESSION_ID:-absent}"`. The tick now passes `GOV_MAIL_SENDER=node` instead (`tools/runtime/resume-tick.sh@ff3def02:908`). The driver now reads `absent` as no session and refuses such a post. Only a red-fix record holds the change; no deviation does.
- **Consequence:** A builder who follows the closed spec would restore a call that reports no stop, and AC1's named break can no longer be staged. The shipped code and the help page are right.
- **Fix (the skeptic's class-level fix):** Record a deviation for unit 2 and fold it into every place that states the old sender:
  1. Step 2 and the paragraph at line 187 name `GOV_MAIL_SENDER=node` (TOOL-dMendedMail-9).
  2. The facts row at line 95 says that a post with no session id is refused unless `GOV_MAIL_SENDER` is `node`.
  3. AC1's first `Red when`, at line 298, and the section 7 `New arm` line for `stopped-tick`, at line 351, stage that variable taken out of the tick's call.
- **The finder's proposal**, step 2, line 187 and AC1 alone, cures the cited instance only.
- **Left-shift gate:** As for L2, no leg reads this. Record the instance under the class `amendment-leaves-its-other-half-standing`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=7 confirmed=6 refuted=0 merged=1 unverified=0 blocker=0 high=0 medium=2 low=4 agents=10 out-tokens=248613 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/runtime/resume-tick.sh@ea94449f:917 | medium | medium | confirmed | Judged by reading da842fd765, plus one small Python probe; no tick or suite was run. `run_kit_verb` catches `subprocess.TimeoutExpired` and returns `124, "", <timeout line>`, so the driver's stdout is dropped. `raise_owner_item` then finds no `mail — posted` line, prints only the timeout line and returns 124 before `push_owner_item`. The reordered case in `run_session_stop` therefore falls to its `*)` arm and logs `session-stop-unreported · exited 124`. In unattended.sh, `write_mail_post` echoes `mail — posted` right after `write_mail_ref` lands, then calls `run_mail_ring`. That runs session_node.py through `run_runtime_tool`, which sets no bound, so a timeout after the post is reachable. The next tick gets `mail — duplicate`, prints `already open` and returns 0 without a push. My probe on this node showed `TimeoutExpired.stdout` holding the line printed before the timeout. Scope: the dropped stdout is older than this diff, and M2's named trigger, the second scan timing out, is closed. I still count this as a gap in the M2 repair, because the diff adds the comment that a newly posted item leaves `session-stopped` 'whatever the call's exit', and that is false on this path. c15b0eade3 changes only the sender, so the gap remains there. It is contained: it needs a driver run over 300 s, and the item is neither lost nor repeated in the mailbox. It should not stop the push. Fix: sound. I read the callers of owner_items.run_kit_verb; those that parse stdout as a result test the exit first, so partial output with exit 124 changes only what they print. Testing the posted line before the exit restores both the push and the health event. | sound | - | gate:runtime owner fixtures |
| 2 | seams | tools/runtime/owner_items.py@c5d2b843:368 | medium | - | refuted | duplicate of id=1. It has the same root cause (`run_kit_verb` drops the captured stdout on TimeoutExpired, so `raise_owner_item` misses the `mail — posted` line), the same consequence (`session-stop-unreported` logged and the only push lost) and the same fix, cited at tools/runtime/owner_items.py@c5d2b843:368 instead of tools/runtime/resume-tick.sh@ea94449f:917. The mechanism is real, as id=1 records. The fix is sound for the same reasons. | sound | - | - |
| 3 | seams | tools/runtime/owner_fixture.py@9dce88e2:332 | low | low | confirmed | True, though the route the finder names is wrong. At c15b0eade3, World.run_tick builds its env by dropping only CLAUDE_CODE_SESSION_ID and GIT_*. World.__init__ removes GIT_*, GOV_DOOR_VERB, GOV_SESSION_KIND and GOV_ACT. So an inherited GOV_MAIL_SENDER reaches the tick and its owner_items.py child. The driver's write_mail_post (tools/unattended/unattended.sh@ad830ba9:3673) accepts a sessionless post on exactly that variable, so stopped-tick would stay green with the assignment removed from run_session_stop. The named route fails: an act session does not inherit the variable, because launch.derive_act_env filters through preflight.LAUNCH_ENV_ALLOW, which has no GOV_ name. Another route works: supervise.py run_command_item starts its command with no env filter, the `bar` adapter in points.toml runs run-gates.sh for test.verdict, and gate-legs.json holds the `runtime owner fixtures` leg. A bar run by a supervisor therefore carries the launcher's export, as does any shell that exports it. This is a test-isolation gap only: shipped behaviour is correct and an ordinary run still catches the regression. It should not stop the push. The fix is sound: run_tick is the one place this fixture starts a tick, and the tick sets the variable itself on each posting call. I read this from source and ran no suite. | - | - | gate:runtime owner fixtures |
| 4 | verification | tools/runtime/resume-tick.sh@ea94449f:1015 | low | low | confirmed | True as a coverage gap. The repair replaced `--claims` under --build with `--lease status build <slug>`, with its own failure branch and row parser. At da842fd765 no fixture in run.py, supervise.py or resume-tick.test.sh asserts the `not checked` or `did not answer` line. FX_DRIVER in run.py answers `--lease status` with `grep ... \|\| echo 'lease — none'`, so it always exits 0. Both planted rows carry tag `a`, and no caller passes set_lease another fleet. The acceptance ledger states the failed read as an observed result, not as a fixture check. If the driver's exit went unread, the loop would match no row and print the false `holds no live or held build lease` reason, with one-build still green. The fleet half is weaker: the line `[ "$fleet" = "$me" ] \|\| continue` is unchanged from the base and was untested there too, so only its use on the newly parsed row is new. The shipped code handles both cases correctly, so this should not stop the push. The fix is sound: both ticks exercise the real branches before any FX supervisor exists, start nothing, and restore what they change. | - | - | gate:runtime selftest |
| 5 | intent | memory/builds/aNarrowedTick/spec/2026-12-23-spec-TOOL-aNarrowedTick-1.md:134 | low | low | confirmed | At da842fd765, run_tick (tools/runtime/run.py@02dca664:155-172) writes to a TemporaryFile, adds `resume-tick: exited <rc> · <line>` on a non-zero exit and `resume-tick: timed out after <bound> s` on an expired bound. At base 281f3e208f it used capture_output and returned `not run · TimeoutExpired`, so this diff introduced the gap. Unit 1's spec at HEAD (rev-3) mentions neither new line nor the scratch file; its only match is line 134, the old `not run · TimeoutExpired`. Deviations 1 and 2 are the only unit 1 deviation records, and deviation 2 covers only the lease read. AC5 names only the missing-conf refusal, while run_plant_one_build grades three AC5 rows. The claimed risk is overstated: line 134 describes what the filter hid 'today', a comment in run_tick says why it is never a pipe, and the plant's 15 s bound row goes red if the pipe returns. This is a records gap with no effect on behaviour and does not stop the push. The fix covers the cited design lines and AC5, but leaves section 4 'The fixture' (one-build described without the bad-conf and slow-tick cases) and the section 7 `New arm` line stale in the same way. | instance | - | class:amendment-leaves-its-other-half-standing |
| 6 | intent | memory/builds/aNarrowedTick/spec/2026-12-23-spec-TOOL-aNarrowedTick-2.md:177 | low | low | confirmed | c15b0eade3 replaced `CLAUDE_CODE_SESSION_ID="${CLAUDE_CODE_SESSION_ID:-absent}"` with `GOV_MAIL_SENDER=node` in run_session_stop, and touched only help/runtime.md, the README and resume-tick.sh. The driver at that commit has `[ "$sid" != absent ] \|\| sid=""` in write_mail_post, then refuses unless GOV_MAIL_SENDER is node, so the specified call would be refused. Unit 2's spec at HEAD still gives the old assignment (line 177), explains `absent` (line 187) and stages AC1's first break by removing that default (line 298). Only red-fix-1 records the change; no deviation does. The shipped code and help are right, so this is a records gap that does not stop the push. The fix names step 2, line 187 and AC1, but leaves the section 7 `New arm` line (351), which still stages 'the session id default taken out', and the facts row at line 95, which says a post with no session id is refused without the GOV_MAIL_SENDER exception. | instance | - | class:amendment-leaves-its-other-half-standing |
| 7 | intent | tools/runtime/owner_fixture.py@9dce88e2:332 | low | medium | confirmed | Judged from source at c15b0eade3; I ran no fixture. World.__init__ deletes only GIT_*, GOV_DOOR_VERB, GOV_SESSION_KIND and GOV_ACT. run_tick at tools/runtime/owner_fixture.py@9dce88e2:332 then drops only CLAUDE_CODE_SESSION_ID and GIT_*, so an inherited GOV_MAIL_SENDER reaches the tick. No code under tools/ removes that name. The driver (tools/unattended/unattended.sh@ad830ba9:3673) posts a sessionless message only where GOV_MAIL_SENDER is `node`. With the assignment at tools/runtime/resume-tick.sh@ea94449f:908 removed, an inherited `node` would therefore still let the post through, and AC1 would stay green. c15b0eade3 made the post depend on this variable, so the gap is new. The finder's example is wrong. An act under a supervisor does not inherit the variable: launch_act builds its environment through preflight.derive_launch_env, whose LAUNCH_ENV_ALLOW has no GOV_* name. Another route does reach it. The supervisor's launcher exports the variable (tools/runtime/resume-tick.sh@ea94449f:1120), and run_command_item (tools/runtime/supervise.py@5f609ef5:323) runs the `test.verdict` bar, run-gates.sh, with no env argument, so the bar inherits it. I found nothing in run-gates.sh that unsets it. The `runtime owner fixtures` leg is a held selftest leg, so this needs GATE_SELFTESTS set as well. The effect is contained: the shipped assignment is present and correct, and only the check's power to catch a later regression is lost, in that one environment. It should not stop the push. | sound | - | gate:runtime owner fixtures |
