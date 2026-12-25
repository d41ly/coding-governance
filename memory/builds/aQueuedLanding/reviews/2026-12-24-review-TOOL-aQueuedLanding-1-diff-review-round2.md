**Serves:** diff-review TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 TOOL-aQueuedLanding-3
**Caused-by:** TOOL-aQueuedLanding-1

# aQueuedLanding — Tier-2 diff review, round 2

*2026-12-24. Subject: the commits that repaired the 13 items round 1 confirmed (`2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md`). The questions were whether each round 1 item is really closed, whether the repair opened a new defect, and what should stop the landing. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `33fcb16d1e59512a55d9a482acb6ed2074cec5f5...97d35e272b8c249bdd2f1314437be722d18b9302`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
One item is HIGH, three are MEDIUM and two are LOW.

**H1 should stop the landing until it is fixed.** An override of the bar can still say that no red is owed when the only whole bar of that commit was RED.
Round 1 item H2 is therefore not closed.

No other item should stop the landing.
M1 is the one new wrong behaviour in the lander: after a ticket's own expiry, failed reads still count it as live, and the landing is refused at exit 6.
M2 says round 1 item M2 is closed for the polling path only.
M3 says the refusal that repaired round 1 item M5 gives advice the backlog check refuses.
L1 and L2 are missing arms over code that is correct today.
No confirmed finding shows a ticket of another build dropped or overwritten, or a push that should be refused and is not.

## Review shape

Intensity full, raw 11, confirmed 7, refuted 3, merged 1, unverified 0 (0 uncertain), precision 0.73.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 1 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 5 | 2 | 3 | 0 | 0 | 0 | 0.40 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 6 items, 0 BLOCKER, 1 HIGH, 3 MEDIUM, 2 LOW.
Adjudicated tally by raw confirmed finding: 7 findings, 0 BLOCKER, 2 HIGH, 3 MEDIUM, 2 LOW.
The tallies differ because H1 holds two findings (2, 9).
Every finding keeps its binding grade.
One binding grade is the skeptic's: finding 6 went from medium to low.

Run integrity:

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- 0 contradictory verdicts and 0 orphaned duplicate refutations were demoted to unverified.
- 1 duplicate refutation was counted as a merged confirmation: finding 3, a duplicate of finding 1. It is in the appendix and in no tally above.
- 0 spurious verdicts were discarded, and there were 0 duplicates.
- Fixes on confirmed findings: 2 judged sound, 2 judged UNSOUND, 3 judged INSTANCE-ONLY (curing the cited instance and leaving its class standing), 0 with none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.

Intent: 4 spec documents were supplied as `specs`, beside the range's commit messages.
Checklist: 59 items, acquired by the harness from `--for-diff 33fcb16d1e..97d35e272b`, each assigned to exactly one lens: security 12, correctness 12, seams 12, verification 12, intent 11.
By design: the caller's byDesign.
Dispositions: unclassed refuse, with 59 class slugs and 258 leg names from `tools/gate-legs.json` handed over.
The harness showed 3 refuted findings and 2 same-address pairs.
Neither pair is a twin: findings 2 and 9 are about a failed leg that goes unsaid, and refuted finding 5 is about legs the bar's own policy holds back.

## Round 1's items

An item with nothing standing against it is one no finder faulted. It is not a separate proof that the item is closed.

| round 1 item | state after this round |
|---|---|
| H1, a merge that reverts another build's landed files | nothing stands against the repair |
| H2, an override says no red is owed | **not closed**, see H1 below |
| M1, the ticket publishes the machine and a path | nothing stands against the repair |
| M2, one failed read ends the wait | closed while polling, open after a lost write, see M2 below; its repair opened M1 below, and L1 below is its missing arm |
| M3, a finished landing leaves its ticket behind | nothing stands against the repair |
| M4, the breach report blames a proper landing | the code is right; a ticket with no `base:` line has no arm, see L2 below |
| M5, a dropped KEEP row | the row is no longer dropped in silence; the refusal's advice is wrong, see M3 below |
| M6 to M9, missing arms | nothing stands against the arms added |
| L1, the `NOT FILED` line | nothing stands against the repair |
| L2, the uncounted plant cases | nothing stands against the repair |

## Items

### H1 — HIGH — an override still says no red is owed when the whole bar at HEAD was RED (findings 2, 9)

**This item should stop the landing.**

**Where:** `tools/memory-tree/build_records.py@f922985f:833`, in `check_bar_judged`. The false line is printed at `tools/memory-tree/build_records.py@f922985f:748`.

**What is wrong:** The function reads the verdict of a whole bar at HEAD, accepts GREEN, RED or HOST alike, and returns a bare true. Its caller then prints `none` when no ledger row is red. A RED bar can leave a ledger with no red row in two ways:

- **The red row was overwritten (finding 2).** The ledger keeps one row per leg. A GATE_FULL bar at HEAD is RED on leg a. A fix is edited but not committed, and a scoped bar or a pass's quick checks then write leg a's row as `ok` at the same HEAD. The other legs' `full` rows still prove the RED bar.
- **The red leg never got a row (finding 9).** A leg whose worker died is counted in the run's `failed` with `(no result)` (`tools/run-gates/run-gates.sh@f41a8522:4730`). The ledger writer skips it (`tools/run-gates/run-gates.sh@f41a8522:6322`), so the ledger holds no row for it or keeps an older green one.

Both are one defect: the RED verdict is read and thrown away.

**Consequence:** The override prints `owed reds · none, the bar at <sha8> left no leg red` and files no ask, while the run's own record says a leg failed. Where another leg is still red, the ask leaves out the lost leg and `the whole bar is owed`. A skeptic reproduced the first way with stubbed ledger rows, and confirmed the second from the source. The function's note on what it does not check names neither. Each way needs an unusual run before an override, hence HIGH and not BLOCKER.

**Fix for finding 2 (its proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**

- Have `check_bar_judged` collect the verdicts of every accepted whole-bar run that still has a `full` row at HEAD, not the first one met in the set.
- Print `none` only where that collection is not empty, every verdict in it is GREEN, and `red` is empty.
- Where any verdict is RED or HOST, file the ask and state that a whole bar at HEAD was not green, so the whole bar is owed. Do this also when `red` lists some other leg, since a second red row may have been overwritten.
- Add three plant cases, each expecting the ask: leg a `ok` from run-2 with field 7 empty beside leg b `ok` from run-1 with field 7 `1`, run-1 being RED; the same with another leg still red; and one GREEN and one RED whole-bar run, each with a surviving `full` row.
- See them red on the present code where they apply, and raise the suite's case count to match.

The finder's proposal, returning the verdict of the one run that was accepted, cures the cited instance alone. With a GREEN and a RED run both at HEAD it can pick the GREEN one.

**Fix for finding 9 (its proposal was REJECTED; this is the skeptic's corrected fix):**

- For a RED or HOST record, return true only where `failed` parses as a number and equals the count of non-green rows of that same run id at HEAD, leaving out legs the record names in a `held.<n>` line.
- A missing or unparsable `failed` counts as not judged, so the whole bar is owed.
- Change the existing `two red legs` case to the record `verdict\tRED\nfailed\t2\n`.
- Add a case with one `ok` row at HEAD, `full` set and the record `verdict\tRED\nfailed\t1\n`, and a case with one lost leg beside one failed held leg. Each expects `the whole bar is owed`.
- See both red on the present code, raise the asserted case count by two, and state the rule in the docstring.

**How the two fit:** The first rule covers both ways, since a lost leg always makes its run RED. The second rule alone does not cover a GREEN and a RED run at one HEAD. Build the first, and keep the second fix's two new cases as its arms. Under the first rule a RED bar always owes the whole bar, so the existing case `two red legs`, which models a RED bar and today forbids that text, must expect it.

**Left-shift gate:** the new cases of the `override-reds` plant, run by the `memory-hygiene self-test` leg. Add to the bug class `one-row-of-a-partial-run-read-as-the-whole-run` that a closing record must be read for its verdict's value and not only for its presence.

### M1 — MEDIUM — failed reads keep an expired ticket alive until the wait ends, and the landing is then refused (finding 1)

**Where:** `tools/push-main.sh@cfcd0841:1481`, in `run_ticket_take`. The finding cites the read above it, `tools/push-main.sh@cfcd0841:1479`.

**What is wrong:** This is new in the repair of round 1 item M2. Once another holder has been seen, every failed read sets the ticket live and restores the last-seen holder and expiry. It never compares that expiry with the present time.

**Consequence:** A lander that already knows the ticket has expired goes on waiting, then exits 6 and says the dead ticket still `holds it`. A skeptic ran the extracted function with 3 s left on the ticket and a 12 s wait: it was refused 9 s after the expiry (PINNED, 2026-12-24). With the defaults, a holder with one minute left can cost up to three hours. The attended no-flag path calls the same function. It needs reads that keep failing from the expiry to the end of the wait. The wait is bounded, Ctrl-C ends it, a second run recovers and nothing wrong is pushed, hence MEDIUM. It need not stop the landing.

**Fix (judged SOUND by the skeptic):** Count a failed poll as live only while the last-seen expiry is ahead of now:

```bash
if [ -n "$TICKET_UNREAD" ]; then TICKET_HOLDER=${said%|*}; TICKET_UNTIL=${said##*|}; [ "$TICKET_UNTIL" -gt "$now" ] || break; live=1
```

The break reaches the existing `landing without one` line, as a failed first read does. Add an arm beside 76: plant `build:tOne` with a few seconds of life, fail every later `ls-remote` that names the ticket ref, set `GOV_LANDING_TICKET_WAIT=900`, and assert `landing without one` and not exit 6. See it red on the present code. In the function's header, add `until its own expiry` to the sentence on the holder last seen.

**Left-shift gate:** that arm in the `push-main self-test` leg. Add a bug-class entry, `remembered-state-used-past-its-own-expiry`, for a last-read state reused after a failed read without testing the expiry it carries.

### M2 — MEDIUM — one failed read after a lost ticket write still ends the take over a live ticket (finding 10)

**Where:** `tools/push-main.sh@cfcd0841:1479`, reached from the `2) continue` arm at `tools/push-main.sh@cfcd0841:1519`.

**What is wrong:** Round 1 item M2 is closed for the polling path only. Lander B reads the ref as free, and A's ticket reaches the remote first. B's leased push loses, and `write_landing_ticket` reads A's live ticket and returns 2. The loop starts again, but `said`, the variable that records a holder was seen, is set only on the waiting branch and is still empty. If that next read fails, the loop ends. A sibling path exists too: where the push loses and the read inside `write_landing_ticket` (`tools/push-main.sh@cfcd0841:1440`) fails, it returns 1 and the take ends, even after a holder was waited for.

**Consequence:** B prints `landing without one`, returns 0 and can move main under A's prepared merge, so A's bar is wasted. The header's promise that a failed read `is one more poll and never ends the wait` is false here. The window is narrow and the fast-forward rule still guards correctness, hence MEDIUM. It need not stop the landing.

**Fix (the proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** In the `2)` arm, before `continue`, record the holder that `write_landing_ticket` just read when it is another's:

```bash
[ -z "$TICKET_TIP" ] || [ "$TICKET_HOLDER" = "$TICKET_ME" ] || said="$TICKET_HOLDER|$TICKET_UNTIL"
```

Let a separate variable decide whether the `holds it until` line is printed. Also add an arm to the `case` for a failed read inside the write, so that it is one more poll too:

```bash
1) [ -n "$TICKET_UNREAD" ] && [ -n "$said" ] && continue ;;
```

Test both: the read after the lost write fails once, and the read inside `write_landing_ticket` fails once after a wait. The finder's proposal, the `2)` arm alone with arm 81 extended, cures the cited instance alone. Fold M1 with this item, since both change how `said` is used.

**Left-shift gate:** those two arms in the `push-main self-test` leg. Add to the bug class `one-failed-poll-ends-a-bounded-wait` that every path on which a holder is read must record it, a lost write included.

### M3 — MEDIUM — a refused replay of an ask tells the caller to write a row the backlog check refuses (finding 11)

**Where:** `tools/memory-tree/gov_record.py@a1d9c125:297`, in the `exists` branch of `write_new_ask`.

**What is wrong:** When an ask is filed again with other rows, the door refuses and says `write by hand, under <dispositions>, what was not written`, then prints each missing row. The door always wrote a `SEV` row for that ask in the same file. A replay with another `--sev` level or reason is therefore told to add a second one. The same holds for a reworded `--keep`, and for a `--keep` on an ask that already has a `CLOSED`, `BLOCKED` or `DEFERRED` row, since `KEEP` is a status row.

**Consequence:** `tools/memory-tree/backlog.py@5e898b0b:682` raises verdict V4 for two severity rows, or two status rows, on one target in one file. Following the printed advice turns the backlog check red. The plant cases `replay at another level` and `replay for another reason` assert the wrong advice. The call itself is refused, nothing is written, and V4's own text names the cure, hence MEDIUM. It need not stop the landing.

**Fix (the proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Decide by row class, not by verb. For each lost row, look in `before.rows` for a row with the same target and the same `cls`, severity or status. If one exists, print that row and tell the caller to edit it to the new one. Say `write by hand` only when the ask has no row of that class in the file. Test the SEV level, the SEV reason, a reworded KEEP, and a `--keep` on an ask that already has another status row. In each, apply the printed remedy and assert that `backlog.parse_file` returns no V4 verdict. The finder's proposal, which covers the `SEV` row only, cures the cited instance alone.

**Left-shift gate:** those four cases of the `ask-door` plant, run by the `memory-hygiene self-test` leg. The class is already recorded as `remedy-offered-before-the-check-that-refuses-it`. Its checklist line here: a plant that asserts a remedy's text also applies the remedy.

### L1 — LOW — no arm covers reads that keep failing until the wait ends (finding 6)

**Where:** `tools/push-main.sh@cfcd0841:1481`, with the hint at `tools/push-main.sh@cfcd0841:1489`.

**What is wrong:** The repair of round 1 item M2 added an outcome: when reads fail until the wait is over, the lander exits 6 and adds `The last read failed`. Arm 76 fails one poll only, and the next read succeeds. No arm reaches the end of a wait with the read still failing, and nothing in the suite asserts the hint. The acceptance ledger says the outcome was seen `In a probe with no arm`.

**Consequence:** A change that ended the wait on the second failed poll, or that dropped the hint, would leave the suite green. The shipped code gives this outcome correctly while the ticket is unexpired, hence LOW. It need not stop the landing.

**Fix (the proposal was REJECTED; this is the skeptic's corrected fix):** Add an arm beside 76. Plant `build:tOne`, count the polls in `$FX/polls`, let the first `ls-remote` through and make every later one exit 1. Run B with a wait long enough for several polls on a loaded host, such as `GOV_LANDING_TICKET_WAIT=60`. Assert exit 6, `The last read failed`, no `landing without one`, an unchanged ref, and a poll count of at least 3, so that two failed reads in a row are proven. Stage `a second failed read breaks`, then the hint removed, and see each red. Raise `FLOOR_ASSERTIONS` by one. Once M1 is folded, the planted ticket must outlive the wait, or the arm reaches M1's exit.

**Left-shift gate:** that arm in the `push-main self-test` leg. The class is already recorded as `observed-by-claim-no-arm-discharges`.

### L2 — LOW — no arm covers the renewal of a ticket that holds no `base:` line (finding 8)

**Where:** `tools/push-main.sh@cfcd0841:1506`.

**What is wrong:** A renewal keeps a missing base missing, as the code comment and deviation 19 say, so that `--land` then blames no commit. No arm renews such a ticket and then lets main move before `--land`. Arm 80 covers only a ticket that has a base.

**Consequence:** A fallback to the merge's first parent when the base is empty would keep the suite green. A ticket written by a lander from before this change would then again blame a build that landed in its own turn, which is round 1 item M4. The shipped code is right, hence LOW. It need not stop the landing.

**Fix (judged SOUND by the skeptic):** Add an arm. Prepare A, and replace its ticket with a live `write_ticket_plant build:tOne 3600`, which holds no base. Push one commit to main from B with `--no-verify`, then run A's `--land`. Assert exit 1, `renewed by build:tOne` and no `did not wait for the ticket`. Stage the fallback to `$m^1` and see it red.

**Left-shift gate:** that arm in the `push-main self-test` leg. The class is already recorded as `rule-stated-with-no-check-that-fails`.

review-shape kind=diff-review round=2 intensity=full at=synth raw=11 confirmed=7 refuted=3 merged=1 unverified=0 blocker=0 high=2 medium=3 low=2 agents=10 out-tokens=94043 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=2 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/push-main.sh@cfcd0841:1479 | medium | medium | confirmed | Read run_ticket_take at 97d35e272b. Once `said` is set, a failed read takes the TICKET_UNREAD branch, which sets live=1 and restores holder and until from `said` without comparing until with now; only the elif for a ticket that was read tests expiry. I evaluated the extracted function with life=wait=12, a stubbed first read of build:x with 3 s left, and every later read failing. It polled 4 times, printed `build:x holds it until <past time> and the wait of 12s is over, so nothing was pushed (exit 6)` and returned 6, 9 s after that until. The base had `read_landing_ticket \|\| break`, so this diff introduced it. Medium: it needs reads to keep failing from the expiry to the end of the wait; the wait is bounded, Ctrl-C ends it, a rerun recovers and nothing wrong is pushed. It need not stop the landing. The fix is sound: break reaches the existing `landing without one` exit, the trap is re-armed after the loop, TICKET_STATE stays empty, and the exit drop reads again because TICKET_UNREAD is still set. | sound | - | new:remembered-state-used-past-its-own-expiry |
| 2 | correctness | tools/memory-tree/build_records.py@f922985f:833 | high | high | confirmed | Reproduced. BAR_VERDICTS is GREEN, RED, HOST, and check_bar_judged returns a bare True for a RED run found through any surviving full=1 row at HEAD. The run-gates ledger merge replaces a leg's row by name with the newest run's row, dirty or scoped runs included, and leaves field 7 empty. With read_git_file stubbed (leg a ok from run-2, field 7 empty; leg b ok from run-1, field 7 `1`; run-1 verdict RED, failed 1) write_owed_ask printed `owed reds · none, the bar at fe2f66c5 left no leg red` and filed nothing. The base gave the same output for these rows, but this is H2's own class, a partial or dirty run hiding what is owed, left open by the repair: the new function reads the RED verdict and discards it. The function's NOT CHECKED note and deviation 13 disclose only held-back legs and another manifest, not this. High rather than blocker: it needs a RED full bar, then a dirty or scoped rerun of every red leg at the same HEAD, then an override. It should stop the landing, because the override says none is owed while the only whole bar of that commit was RED. The proposed fix cures the cited case. It is instance-only because the function walks a set of runs and returns at the first accepted one: where two whole-bar runs both still have rows at HEAD, one GREEN and one RED, returning `the verdict of the run it accepted` can pick the GREEN one and print none again. | instance | - | class:one-row-of-a-partial-run-read-as-the-whole-run |
| 3 | correctness | tools/push-main.sh@cfcd0841:1481 | medium | - | refuted | duplicate of id=1. It names the same TICKET_UNREAD branch of run_ticket_take, the same missing expiry test and the same exit 6 after the holder's until. The defect is real, as my probe for id=1 shows, and is confirmed there. The fix is the same as id=1's and is sound: it judges the remembered ticket by its remembered expiry and breaks to `landing without one`, never falling through to a write with a blank tip. | sound | - | - |
| 4 | verification | tools/push-main.test.sh@0b929896:292 | high | - | refuted | Pre-existing. The facts cited are accurate: ceiling 580 at both ends, floor raised 140 to 154, and ledger timings of 578 s, 1058 s, 1156 s and 116 s. But the defect, a 580 s ceiling below this suite's cost, stands unchanged at base 33fcb16d. There, tools/run-gates/selftest-budgets.txt already prices this suite by proxy at 2011.2 s, against the same 580. The base also already holds ticket rows 64 to 75 and the ledger line that they took 578 s and 1058 s with `the suite's leg ceiling is unchanged`. By the finder's own rate, those 12 rows (about 468 s) plus the old 120.6 s reading already pass 580 s. The TOOL-aQueuedLanding-1 spec chose this at base: `Its leg keeps its declared ceiling`. The eleven new rows lengthen an overrun that was there; they do not introduce it. No full-suite reading exists, so the timeout is itself an extrapolation. It is still worth a ceiling follow-up outside this fold. The fix edits a rendered file: leg_factory.py writes gate-legs.json from tools/govkit/entries/push-main.kit.toml@8ea8ea5f:85, so a raise made only in the JSON disagrees with its declaration and `--check` names it. | unsound | - | - |
| 5 | verification | tools/memory-tree/build_records.py@f922985f:833 | medium | - | refuted | Pre-existing and by the bar's own design. The evidence is real: run 20261223T210211Z-1759861 has `ran 133`, `held 125`, `held.11 push-main self-test · kit · unrun`, and its 132 ledger rows carry field 7 = 1. At base 33fcb16d, tools/memory-tree/build_records.py@f922985f:738 set `judged` from any row at HEAD whose run was not pass- or pay-, so a run with held legs already counted and already printed `owed reds · none`. This diff only narrowed the rule and left the held case as it was. Kit legs being held is the declared policy of the merge bar (run-gates README, `A leg declaring subject = "kit" is HELD`; such a bar is reported GREEN with its held count), so a bar with held legs is the bar the override set aside. `left no leg red` is literally true of it. The limit is disclosed in the docstring of `check_bar_judged` and in deviation 13. The cited run is RED, so it would not print the all-clear; the harm needs a green one. | sound | - | - |
| 6 | verification | tools/push-main.sh@cfcd0841:1481 | medium | low | confirmed | The diff adds the TICKET_UNREAD branch to run_ticket_take: a failed poll keeps `live=1` with the last holder, and `left -le 0` then exits 6 with `The last read failed: ...`. At base a failed read broke out of the loop, so this outcome is new. Searching the tree at 97d35e272b, `last read failed` appears only in tools/push-main.sh@cfcd0841:1363 and 1489, never in the suite. Arm 76's stub fails only poll 2 and drops the ticket at poll 3, so no arm reaches the end of a wait with the read still failing. The ledger says so: `In a probe with no arm, every read after the first failed: it exited 6`. A regression that broke on the second consecutive failure, or dropped the hint, would pass. The shipped code reads correct, so it does not stop the landing. On the fix: the 5 s wait depends on machine speed. `end` is set before the first read, so on a slow host the wait can end before any poll has failed (the hint is then missing and the arm reds falsely) or after only one failure (the staged break then passes). This suite's header says its arms do not depend on how fast the machine is. | unsound | - | class:observed-by-claim-no-arm-discharges |
| 7 | verification | tools/memory-tree/gov_record.py@a1d9c125:292 | low | - | refuted | Pre-existing, and not a gap in the M5 repair. At base 33fcb16d the same `exists` branch of gov_record.py already printed `exists {rel} {ask.id}` and returned 0 without looking at a.family. This diff only added the SEV/KEEP row comparison above that print, so the family behaviour is unchanged. Round 1's M5 fix lists what to compare: the `--sev` level and reason, and `--keep`. The new code compares exactly those. It is also not dropped in silence: derive_ask_key's docstring states that the ask's id is deliberately not keyed, and the printed id shows the family it was filed under. The override caller cannot reach it, because its text names the unit whose id supplies the family. On the fix alone: comparing the parsed family with a.family would work and breaks no caller I found. | sound | content-key-omits-a-supplied-input | - |
| 8 | verification | tools/push-main.sh@cfcd0841:1506 | low | low | confirmed | The shipped code is right: push-main.sh sets `base=$TICKET_BASE` on a renewal, and print_ticket_breach returns when its first argument is empty. No arm covers the empty case. I read every write_ticket_plant use in push-main.test.sh. The live build:tOne plants that build:tOne itself then meets are arm 68b (a --prepare that conflicts), arm 78 (the ticket's object is unreadable, and the landing succeeds) and arm 84 (the commit is already held). None of them moves main and then reaches the breach branch. Arms 79 and 80 plant an expired ticket, so the next call takes a new one with a base. A fallback to the merge's first parent when the base is empty would therefore keep the suite green and bring M4 back for tickets that hold no base. The other fallback named, to this read's tip, would print nothing in that landing, so only the `$m^1` half has the stated consequence. The proposed arm reaches the branch with state `renewed` and an empty base, and goes red on the `$m^1` fallback. | sound | - | class:rule-stated-with-no-check-that-fails |
| 9 | intent | tools/memory-tree/build_records.py@f922985f:833 | high | high | confirmed | Confirmed from the source; H2 is not fully closed. In run-gates.sh, report_one with no `$i.rc` does `fails+1`, prints `(no result)` and returns. The ledger loop then skips a leg with no `.sec` (`[ -f "$WORK/$i.sec" ] \|\| continue`), and the awk merge carries forward any older row, which may be green. gate_verdict becomes RED because fails is not 0, and the normal verdict writer writes no `wall_breach`. The other legs' rows hold full=1 at HEAD. check_bar_judged tests only the verdict word and the absence of wall_breach, so it returns True. With no red row, write_owed_ask returns `none, the bar at <sha8> left no leg red` and files no ask, although the record says `failed 1`. The new docstring's WHAT IT DOES NOT CHECK does not name this case. It needs a leg worker to die without a result under a GATE_FULL bar on a clean tree, followed by an override, so the path is narrow: high, not blocker. It is one of the outcomes the caller named as worst (an override that says no red is owed when one is), so it should be fixed before landing. The proposed rule cures the cited case but is incomplete in two ways. First, the existing plant case `two red legs` uses the record `verdict\tRED\n` with no `failed` line and forbids the whole-bar text, so it would go red. Second, a held leg that ran outside the verdict and failed gets a non-green ledger row but is not counted in `failed`, so one such row can balance one lost leg and hide it. | unsound | - | class:one-row-of-a-partial-run-read-as-the-whole-run |
| 10 | intent | tools/push-main.sh@cfcd0841:1479 | medium | medium | confirmed | Traced at 97d35e27. In run_ticket_take, `said` starts empty and is set only on the waiting branch (line 1495). When a leased push loses, write_landing_ticket re-reads the ref (1440), sees the other holder's tip and returns 2 (1443). `2) continue` (1519) then goes back to line 1479 with `said` still empty, so a failed ls-remote there breaks to line 1524, prints `landing without one` and returns 0. TICKET_HOLDER held the other landing's live ticket just before. The bare break and the `2) continue` arm were already in the base (its lines 1460 and 1496). It is still in scope: this diff is the repair of M2, it added the `\|\| [ -n "$said" ]` guard, and it added the header sentence `once it was seen, a read that fails is one more poll and never ends the wait`, which is false on this path. Test 81 covers a lost write only with a successful following read, and test 76 covers only the polling path. The window is narrow and the fast-forward rule still holds, so the cost is a wasted bar. It does not stop the landing. The fix cures the cited path but leaves a sibling: when the push loses and the read inside write_landing_ticket (1440) fails, it returns 1 and falls to `break`, even when `said` shows a holder was already waited for. | instance | one-failed-poll-ends-a-bounded-wait | class:one-failed-poll-ends-a-bounded-wait |
| 11 | intent | tools/memory-tree/gov_record.py@a1d9c125:297 | medium | medium | confirmed | Read at 97d35e27. In the `exists` branch, write_new_ask builds `lost` from every row of the would-be file whose (verb, value, why) the filed ask lacks, and always says `write by hand, under <dispositions>, what was not written`. The door requires --sev and always renders a SEV row in this same BACKLOG.md, so a replay with another level or reason prints a second SEV row for the same id. backlog.parse_file (lines 682-693) raises verdict V4 for two severity rows on one target in one file and says to edit the existing row. Following the printed remedy therefore turns the backlog check red. The diff introduced this message, and the new plant cases `replay at another level` and `replay for another reason` assert it. The effect is contained: the call is refused, nothing is written, and V4's own text names the cure. It does not stop the landing. The proposed fix covers SEV only, but the finding is wrong that KEEP is unaffected in general. KEEP is one of STATUS_VERBS (line 84) and parses as class `status`, which the same V4 loop checks. A replay with a reworded --keep, or with --keep on an ask that already has a CLOSED, BLOCKED or DEFERRED row in that file, is also told to add a second row that V4 refuses. | instance | - | class:remedy-offered-before-the-check-that-refuses-it |
