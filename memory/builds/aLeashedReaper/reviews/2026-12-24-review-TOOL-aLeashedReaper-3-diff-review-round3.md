**Serves:** diff-review TOOL-aLeashedReaper-3
**Caused-by:** TOOL-aLeashedReaper-3

# aLeashedReaper — Tier-2 diff review, round 3

*2026-12-24. The range holds the repair of round 2's eight items on TOOL-aLeashedReaper-3: spec rev-2, its records and the fix commit. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 2 spec documents supplied as `specs`, beside the range's commit messages. The checklist had 40 items, acquired by the harness from `--for-diff 48f5d90ed2b64aa600a18424b3b586d4caa70125..58f967155e2704d76908b0d56072202b511c4a0a`, each assigned to exactly one of 5 lenses: security 8, correctness 8, seams 8, verification 8, intent 8. By design: the caller's byDesign.*

**Range reviewed: `48f5d90ed2b64aa600a18424b3b586d4caa70125...58f967155e2704d76908b0d56072202b511c4a0a`**

**Round: 3.**

## Verdict: CLEAN WITH FIXES

**No item should stop the push.**
The review confirmed two defects, one MEDIUM and one LOW, and both can be folded after it.

- **M1** is a missing test for a line that is correct as shipped.
- **L1** is a sentence in the removal steps of the README that still states too short a wait.

No confirmed finding shows a process ended wrongly, or a damaged scan file that stops a watcher.
No self-test suite was run for this review, and the fix commit says its own new cases are "written and not yet run".
So every statement here about a test comes from reading its source.

## Review shape

Intensity full, raw 4, confirmed 4, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 2 items (0 blocker, 0 high, 1 medium, 1 low).
Adjudicated tally by raw confirmed finding: 4 (0 blocker, 0 high, 1 medium, 3 low).
The tallies differ because L1 covers three findings of one defect.
Every confirmed finding keeps its binding grade.
No refuted finding was shown and no same-address pair exists, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdicts: 0 contradictory demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate refutations counted as merged confirmations, 0 spurious discarded, 0 duplicates.
- Fixes on confirmed findings: 1 judged sound, 3 judged unsound, 0 judged instance-only, 0 none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Dispositions: unclassed `refuse`; 40 class slugs and 258 leg names from `tools/gate-legs.json` were handed.

## Is each round 2 item closed?

Seven of the eight are closed in the code and the texts, and round 2's L1 is closed only in part.
This follows the finders' account, checked against the diff; no skeptic was asked to judge a closure.
The item names in this table are round 2's.

| Round 2 item | State | What the repair does |
|---|---|---|
| H1, a damaged scan file stops every watcher | closed | `read_scan` answers None on any exception, so the watcher scans and replaces the file. `run_tick` also falls back to its own read on any exception from the share. A case and a staged guard exist for each. |
| M1, the bound counts from before the wait | closed in the code, tested in part | The three first stamps take `at[0]` and the comparisons stay on `now`. The exit behind the third stamp has no test, which is M1 below. |
| M2, three texts promise a bound that can be missed | closed | The help page, the header of `tether.py` and the template's comment call the bound a target and name both causes of a later end. |
| M3, a row with no start takes another process's identity | closed | `read_identities` drops the scan's entry for such a row and keeps its own `denied` source. |
| M4, no test shows that a tick judges over the shared scan | closed | The stub judge records the scan it gets, a case uses `build_readers`, and three guards are staged. |
| M5, no test checks which processes a scan vouches for | closed | The fixture answers a second table that differs, and `starts = after` is staged. |
| L1, the removal step states too short a wait | closed in part | The new figure is longer and still too short, which is L1 below. |
| L2, "more sessions do not mean more scans" | closed | The help page names the failed scan and the slow one. |

## MEDIUM

### M1 — No test sees the exit of a watcher that cannot read the process table (finding 3)

`tools/process-monitor/selftest.py@d008c569:3425`, over the line `tools/process-monitor/tether.py@7412691c:740`

**Stops the push:** no. The shipped line is correct.

**What is wrong.** A watcher that cannot read the process table for the whole bound must exit with status 1.
The repair moved the first stamp of that condition, `watch["unread"]`, to the clock that goes with the table.
The new case "the table fails after the wait" checks that stamp and drops the status `run_tick` returns.
It is the only case that makes the table fail, and it runs one tick.
So nothing observes `status = 1 if now - watch["unread"] >= last["bound"] else None`.

AC5 of the spec also says it is red when "a comparison with the bound is made on `at[0]`".
`SHARE_TICK_GUARDS` stages that for the watcher's own `gone` comparison alone.
It does not stage it for the `unread` line, nor for the prune in `run_pass`, `tools/process-monitor/tether.py@7412691c:782`.

**Consequence.** That line can be inverted, removed or moved to `at[0]` while both new arms stay green.
Inverted, every watcher exits at its first passing table failure, and cleanup stops for that session.
Removed, a watcher that can never read the table never exits.

**Fix** (judged SOUND by a skeptic).

1. In that case, assert the status of four failing ticks, with the bound of 120 that `SHARE_CONF` holds:

   | Tick starts at | Waits | Expected status |
   |---|---|---|
   | 1000 | 30, on a borrowed scan | None, with `unread == 1030.0` |
   | 1140 | 30, on a borrowed scan | None |
   | 1149 | 0 | None |
   | 1151 | 0 | 1 |

2. Stage two rows in `SHARE_TICK_GUARDS` that must fail the case: the status line changed to `status = None`, and the same line with `at[0] - watch["unread"]`.
3. Stage the `run_pass` comparison too, or narrow the red-when of AC5 to the comparisons that are staged. Every prune case waits 0, so `now` equals `at[0]` there and staging it needs a case that waits.

**Left-shift gate.** The case and the guards above, in `process-monitor census selftest`.
The checklist class is `observed-by-claim-no-arm-discharges`: for each comparison a red-when names, ask which staged guard breaks it.

## LOW

### L1 — The removal step still states too short a wait (findings 1, 2, 4)

`tools/process-monitor/README.md@ebdcec93:96`, `tools/process-monitor/README.md@ebdcec93:97`

**Stops the push:** no. It is wording, and no process is ended wrongly.

**What is wrong.** Step 2 of "Taking it out" now says a watcher's current tick "can take one and a half times `PROCMON_OWNER_TICK_S` plus one scan".
Under mode `reap`, a tick that is ending a leftover takes longer than that:

- `run_judged_end` reads everything again with no shared scan, which is a second full Git Bash scan;
- `run_end` then waits up to `reap.SETTLE_S` for the ended processes to go, and can wait that long before it for each git process it ends.

The tick reads the mode once, at its start, so setting `off` during the tick shortens none of this.
The spec's section 4 table prescribes the same wording, at `memory/builds/aLeashedReaper/spec/2026-12-23-spec-TOOL-aLeashedReaper-3.md` line 258 of the reviewed commit.

**Consequence.** An adopter who waits the stated time and then removes `procmon/` can find a watcher still standing in it.
Windows then refuses the removal, and the adopter has to try again.
It happens only when the tick in progress is ending a leftover.

**Fix.** All three finders' proposals were REJECTED, and this is what the skeptics' three corrections share.

1. In step 2, state no maximum. For example: "Let each watcher exit. It does so when its current tick ends, which can take several ticks on a busy machine, since a tick may wait for another watcher's scan and reads everything again before it ends a leftover."
2. In step 5, add: "If Windows refuses to remove `procmon/`, a watcher still stands in it: wait and try again."
3. Give the matching row of the spec's section 4 table the same wording, with no figure.

Keep the present sentences on why the directory is held and on the hook that starts a watcher again.

The corrections differ on one point, whether step 2 should name a sign in `tether.py status`.
The correction to finding 1 names `mode off` on every heartbeat line, which a watcher writes only in its last heartbeat.
The correction to finding 4 names no status check, and the text above follows it, because step 5 then covers every case.
If a sign is added, it must be `mode off` and never `stale`: a live watcher in a long tick reads `stale` too, and status has no word for "exited".

**Left-shift gate.** No existing leg can judge this sentence.
The checklist class is `fold-text-is-unreviewed-surface`: a fold that replaces a stated limit derives the new one from every wait on the path, or states none.
AC7 can also hold the instance, with `grep -c "plus one scan"` printing 0 over the README.

review-shape kind=diff-review round=3 intensity=full at=synth raw=4 confirmed=4 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=1 low=3 agents=10 out-tokens=145120 trigger=opt-in shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=- count=0 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/process-monitor/README.md:96 | low | low | confirmed | This is a defect in the L1 repair, not the original L1: the diff wrote the new figure at README.md:93-96, 'one and a half times PROCMON_OWNER_TICK_S plus one scan'. I read the code at 58f967155e. run_tick reads the conf once, at its top, so a tick that began under `reap` ends under `reap`. read_shared can wait SCAN_WAIT_TICKS and then take its own scan. With due targets, run_pass calls run_judged_end, whose read_again calls read.judge with no `scan`, so a second full Git Bash read runs (run_shell bound: SHELL_BOUND_S = 20). run_end then settles for up to reap.SETTLE_S = 10 s, and each git target can wait another SETTLE_S before that. The stated maximum is therefore too short whenever a leftover is due. The effect is contained: Windows refuses to remove the registry directory until the watcher exits, and no process is ended wrongly. It should not stop the push. On the fix: dropping the figure is right, but the replacement check is not something `tether.py status` shows. render_status has no 'exited' state; it prints missing, young, covered, stale, blind or fresh. A watcher that exited reads `stale`, and so does a live one whose tick has run past three ticks, which this same long path can reach (30 + 20 + 20 + 10 s against 60 s at a 20 s tick). A reader who takes `stale` as exited meets the same fault. What does tell them apart is `mode off` on the line, which a watcher writes only in its last beat. The fallback figure, 'two scans and the ten seconds', is also too short when several gits are ended. | unsound | - | class:fold-text-is-unreviewed-surface |
| 2 | seams | tools/process-monitor/README.md:97 | low | low | confirmed | Read at 58f967155e. This diff adds the README sentence 'can take one and a half times PROCMON_OWNER_TICK_S plus one scan', so its wording is in scope as a defect in the L1 fix. In tether.py, run_tick reads the mode once at the top. read_shared can then wait SCAN_WAIT_TICKS (1.5) ticks and fall through to add_scan. Under `reap` with targets, run_pass calls run_judged_end, whose read.judge(read.table(), conf) passes no scan, so owner.read_identities calls read_msys_identities() for a second full walk. run_end then polls for up to reap.SETTLE_S (10 s), and before that waits up to SETTLE_S for each git target. The stated maximum therefore leaves out a scan and the settle waits. The effect is wording only: Windows refuses to remove the directory and the reader retries. No process is ended wrongly. It should not stop the push. On the fix: 'plus two scans' still leaves out the settle waits the finding itself names, so that figure is also too short. The `tether.py status` alternative does not work as worded: render_status prints no running or exited state, only 'stale', which check_fresh gives both for a dead watcher and for a live one whose beat is over three ticks old. It also lists only registered owners. | unsound | - | class:fold-text-is-unreviewed-surface |
| 3 | verification | tools/process-monitor/selftest.py@d008c569:3425 | medium | medium | confirmed | Checked at 58f967155e. tools/process-monitor/selftest.py@d008c569:3423-3426 is the only use of the `fault` fixture: one tick, `run_tick`'s return value dropped, only `watch["unread"] == 1030.0` compared. No other case drives an unreadable table to the bound: a grep of selftest.py for `unread`, `run_tick(` and stubbed table reads finds none, and the live watcher test covers only a gone owner. So `status = 1 if now - watch["unread"] >= last["bound"] else None` (tools/process-monitor/tether.py@7412691c:740) can be inverted, dropped or moved to `at[0]` with both share arms still green. SHARE_TICK_GUARDS stages the comparison on `at[0]` for `gone` in run_tick only (3467). The prune comparison in run_pass (tools/process-monitor/tether.py@7412691c:782) is not staged either: every prune case waits 0 s, so `now` equals `at[0]` there and that mutant would survive. In scope: the status line itself is unchanged from the base and was untested there, but this diff moved the stamp to `at[0]`, which made a mixed-clock comparison possible, and it added the AC5 red-when 'a comparison with the bound is made on `at[0]`', which the arm only partly observes. The shipped code is correct, so this does not need to stop the push. Fix: the numbers hold with SHARE_CONF bound 120. The first tick gives None with unread 1030. A start at 1140 with a 30 s wait gives 110, so None, where the `at[0]` mutant gives 140 and exits 1. 1149 gives 119, so None, and 1151 gives 121, so 1, which the `status = None` mutant fails. The staged line occurs once, as build_tether_with requires. The run_pass half is closed by staging it or by narrowing AC5 to what is staged. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 4 | intent | tools/process-monitor/README.md:96 | low | low | confirmed | The claim holds at 58f967155e. README.md:96-97 gives the limit as one and a half ticks plus one scan, and this diff added that text. In tether.py, read_shared can wait SCAN_WAIT_TICKS and then run add_scan, which is the one scan the text counts. If run_pass then has targets under mode reap, it calls run_judged_end. Its read_again calls read.judge(read.table(), conf) with no scan, so owner.read_identities runs read_msys_identities() again, a second full Git Bash scan. run_end can then poll for up to reap.SETTLE_S (10 s), plus up to 10 s for each git target. run_tick reads the conf once at its start, so setting off mid-tick does not shorten the tick. The stated limit can therefore be exceeded, but only when the tick in progress is ending a leftover. The effect is limited to uninstall prose: the registry removal in step 5 may be refused and has to be retried. No process is wrongly ended, so this should not stop the push. The first proposed fix does not work: render_status prints only missing, young, covered, stale, blind or fresh, and never that a watcher exited. A watcher that exited reads as stale, but so does a live one whose beat is over three ticks old, and a watcher whose owner record is gone is not listed. The second proposed fix, plus two scans, still leaves out the settle waits. | unsound | - | class:fold-text-is-unreviewed-surface |
