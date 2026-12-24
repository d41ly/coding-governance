**Serves:** diff-review TOOL-aLeashedReaper-3
**Caused-by:** TOOL-aLeashedReaper-3

# aLeashedReaper — Tier-2 diff review, round 2

*2026-12-24. The range holds the spec commit and the build commit of TOOL-aLeashedReaper-3: the session watchers of one repository share one Git Bash scan per tick. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: no spec was supplied to the harness; its `context` was the caller's statement, read beside the range's commit messages. The checklist had 42 items, acquired by the harness from `--for-diff d73dd9016cfb74ac6154fd30c42f78e6bcf5d4f2..48f5d90ed2b64aa600a18424b3b586d4caa70125`, each assigned to exactly one of 5 lenses: security 9, correctness 9, seams 8, verification 8, intent 8. By design: the caller's byDesign.*

**Range reviewed: `d73dd9016cfb74ac6154fd30c42f78e6bcf5d4f2...48f5d90ed2b64aa600a18424b3b586d4caa70125`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER, and one item is HIGH.
The caller asked for three dangers above all.

- **A wrong end:** no confirmed finding shows one. The watcher's own full read before an end contains M3 and the regression M5 describes.
- **One scan counted as two reads a grace apart:** no confirmed finding shows it.
- **A watcher without a reading for long:** H1 is this case. One damaged `scan.json` stops every watcher of the repository, and nothing repairs the file.

I recommend folding H1 before the landing.
M4 and M5 are missing test cases for behaviour that is correct as shipped.
M2, L1 and L2 are sentences the unit made untrue or wrote too broadly.

## Review shape

Intensity full, raw 11, confirmed 11, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 8 items (0 blocker, 1 high, 5 medium, 2 low).
Adjudicated tally by raw confirmed finding: 11 (0 blocker, 1 high, 8 medium, 2 low).
The tallies differ because H1, M1 and M4 each cover two findings of one defect.
Every confirmed finding keeps its binding grade.
No refuted finding was shown and no same-address pair exists, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdicts: 0 contradictory demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate refutations counted as merged confirmations, 0 spurious discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound, 2 judged unsound, 3 judged instance-only, 0 none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Dispositions: unclassed `refuse`; 42 class slugs and 258 leg names from `tools/gate-legs.json` were handed.

The caller asked that no process be ended, no sweep run, no watcher started over this repository, and no bar or self-test suite started.
So no suite result stands behind this report: each claim about a test arm comes from reading its source.

## HIGH

### H1 — One damaged scan file stops every watcher of the repository (findings 1, 4)

`tools/process-monitor/tether.py@48f5d90e:727`

**What is wrong.** `run_tick` guards `read.share` with `except OSError` alone, so any other exception from the shared read leaves the whole tick.
A damaged `scan.json` can raise one.
`json.load` raises `RecursionError` on deeply nested content.
`read_record` catches only `OSError` and `ValueError`, and `read_scan` does not list `RecursionError` and calls `read_record` outside its own `try`.
Before this unit the same read ran inside `run_pass` under `except Exception`, which made the tick blind and kept the watcher going.

**Consequence.** The exception leaves the tick before the process table is read.
No heartbeat and no blind line is written, nothing is judged, and the error goes to a stderr that is DEVNULL.
`gone` is never stamped, so the watcher also outlives its owner's bound.
`read_shared` reads the file before it can scan, even when it holds the lock, so the bad file is never overwritten and each new watcher meets it too.
This breaks section 5 of the spec: "Each file that cannot be used means an own scan."
Nothing is ended wrongly.
The path is narrow, because `write_record` replaces the file whole and only outside damage makes such a file.
Finders and skeptics reproduced the escaping `RecursionError` in memory with a body of 200000 opening brackets. (PINNED 2026-12-24)

**Fix** (judged SOUND by a skeptic for both findings).

1. In `read_scan`, return None on any `Exception`, so a damaged file always means an own scan. The catch must also cover the `read_record` call, which stands above the present `try`.
2. In `run_tick`, catch `Exception` around `read.share` and fall back to the unshared read, whose failures `run_pass` already turns into a blind line.

Finding 4 proposed a blind line in place of the fallback in step 2, also judged SOUND.
The fallback is preferred here because the tick then still gets a reading.

**Left-shift gate.** Two cases in `process-monitor census selftest`: a deeply nested `scan.json` in `scan_share_faults`, expecting a rescan, and a share that raises `RuntimeError` in `scan_share_tick_faults`, expecting a heartbeat.
Stage each red by narrowing the matching catch again.

## MEDIUM

### M1 — The bound of a gone owner counts from before the wait for the scanner (findings 2, 10)

`tools/process-monitor/tether.py@48f5d90e:740`, `tools/process-monitor/tether.py@48f5d90e:778`, `tools/process-monitor/tether.py@48f5d90e:735`

**What is wrong.** `run_tick` reads `now` at its top.
`read.share` can then wait up to 1.5 ticks for a scanner, 30 s at the shipped tick of 20 s, before the process table is read. (PINNED 2026-12-24)
Lines 740 and 778 still stamp the first sight of a gone owner with that early `now`.
Line 735 stamps the first unreadable process table the same way.
The unit corrected this drift for the grace, through `at`, and not for the bound.

**Consequence.** An owner that ends during the wait is recorded as gone up to about 30 s before it ended. (PINNED 2026-12-24)
The watcher then exits, and another gone owner's record can be pruned, that much before the 120 s bound has passed. (PINNED 2026-12-24)
The exit with status 1 for an unreadable table can come early too.
The help page says a watcher goes on for the full bound.
The effect is contained: the watch is shorter, no process is ended wrongly, and the record of an owner a verdict still names is kept.

**Fix.** Change the three stamps and nothing else:

- `watch["gone"].setdefault(who, at[0])` in `run_tick`;
- `watch["gone"].setdefault(one, at[0])` in `run_pass`;
- `at[0]` for the first `watch["unread"]` in `run_tick`.

Keep every comparison, and the check before `read.share`, on `now`.
A first difference that is negative is simply under the bound.

This joins two skeptic corrections.
Finding 2's proposal was judged INSTANCE-ONLY: it cures the two `gone` stamps alone, and the class-level fix adds `unread`.
Finding 10's proposal was REJECTED, and the skeptic's correction, above, leaves the comparisons on `now`.
Moving them to `at[0]` would let a tick that borrowed become the last tick, which would leave the watcher's own record and heartbeat behind.

**Left-shift gate.** Three tick cases in `process-monitor census selftest`:

- the owner disappears during a 30 s wait, and the stamp is not earlier than the clock read that goes with the table; (PINNED 2026-12-24)
- the table first fails to read after the wait, with the same assertion on `unread`;
- a tick starts under the bound and waits past it, and does not exit on a borrowed scan.

### M2 — Three texts promise a bound the shared scan can miss (finding 3)

`help/process-cleanup.md@48f5d90e:54`, `tools/process-monitor/tether.py@48f5d90e:60`, `tools/process-monitor/process-monitor.template.conf@48f5d90e:87`

**What is wrong.** The help page says everything an ended owner left "is gone within `PROCMON_OWNER_BOUND_S` of the end".
The unit added its shared-scan paragraph directly under that sentence and left the promise as it was.
Section 5 of the spec says a borrowed scan can be two ticks old, and that the worst case passes the bound.
The LIMITS in the header of `tether.py` name a later end only for a step of the wall clock.
The conf template makes the same promise and justifies the bound by one grace and two ticks.

**Consequence.** `read_owner_conf` accepts any bound just above the grace plus two ticks, such as grace 40, tick 20 and bound 81.
That leaves no room for the age of a scan or the wait for a scanner.
An operator who trusts the texts and that check can choose a bound that is missed, and nothing says so.
The effect is a late end, not a wrong one.

**Fix** (the skeptic's class-level fix). Correct all three texts: `help/process-cleanup.md` lines 50 to 51, the LIMITS of `tether.py`, and the `PROCMON_OWNER_BOUND_S` comment in the template, lines 87 to 90.
Each should say that the bound is the target, and that a shared scan up to two ticks old, or a wait for a slow scanner, can make an end later than it.
The finder's proposal was judged INSTANCE-ONLY: it cures the help page and LIMITS and leaves the template's promise standing.

**Left-shift gate.** No existing leg can judge this sentence, so it goes to the checklist under `amendment-leaves-its-other-half-standing`: when a unit loosens a timing guarantee, search every shipped text for the conf key that names it.

### M3 — A process with no readable start can take an ended process's identity (finding 5)

`tools/process-monitor/owner.py@48f5d90e:797`

**What is wrong.** `read_identities` resets a row to unread when `starts.get(pid) != row["start"]`.
`add_scan` leaves a process whose start was refused out of `starts`.
For such a row the test compares None with None and passes, so the row takes whatever identity the older scan held for that pid.
The docstring and section 4 of the spec, under "The read", say such a row is unread.

**Consequence.** It needs a pid reused, within the two-tick age of a borrowed scan, by a process whose start and environment are refused, such as an elevated one.
That process then carries the ended process's session, owner and msys parent links.
It is counted and named under the wrong owner, and its false parent links can hold back a real leftover for that tick.
Nothing is ended wrongly: a row with no start becomes UNSURE and never a leftover, and the read before an end uses no shared scan.

**Fix.** The finder's proposal was REJECTED, and this is the skeptic's correction.
Keep the present condition.
For a row whose start is None, drop only the scan's entry and keep its Windows identity and its `denied` source.
After the `continue` of that guard, add:

```python
if starts is not None and row["start"] is None:
    seen = None
```

Do not reset such rows to unread.
The skeptic ran that form over the live table, and it turned 61 system processes from FOREIGN to UNSURE, on a watcher's own scans too. (PINNED 2026-12-24)

**Left-shift gate.** A case in `check_reused` of `process-monitor census selftest`: a row with no start, absent from `starts`, with a stale `listed` entry.
Assert that it takes no `session`, `owner_pid` or `msys_pid` from the scan and that its source stays `denied`.
See it red without the new lines.

### M4 — No test shows that a tick judges over the shared scan (findings 8, 11)

`tools/process-monitor/selftest.py@48f5d90e:3126`

**What is wrong.** `ShareFixture.run_tick` stubs the judge with a lambda that takes `scan` and ignores it.
The fixture also injects its own `share`, and `build_share` hands out None as the scan.
No arm uses `build_readers`, and no staged guard cuts one of the places where the scan is passed on.
The refused-scan case calls the returned `scan()` by hand, so no arm runs a whole tick over a refused scan.

**Consequence.** Three one-line regressions would keep both new arms green, and the live watcher arm too:

- `run_pass` judging without `scan`;
- `read_verdicts` calling `owner.read_identities(rows)`;
- `share=None` in `build_readers`.

With either of the first two, every watcher walks Git Bash again on top of the shared scan, and a refused scan no longer makes the tick blind.
With the third, nothing is shared at all.
The purpose of the unit would be lost with no red.
Only the hand-run bench of AC1 covers this, and it is not a gate.
The shipped wiring is correct today, and losing it costs load and not a wrong end.

**Fix** (judged SOUND by a skeptic for both findings).

1. Let the stub judge record the `scan` it receives, and assert that it is the one `share` returned, for a borrowed scan and for an own one.
2. Add a case that takes its readers from `build_readers`, with `owner.read_msys_text`, `read_process_table` and `read_msys_identities` stubbed. Assert that a borrowed tick starts no shell, and that a refused scan gives a heartbeat with a `git-bash:` blind line and an empty `seen`.
3. Stage three guards that must fail those cases: `conf, scan)` to `conf)`, `read_identities(rows, scan)` to `read_identities(rows)`, and `share=None`.

**Left-shift gate.** The cases and guards above, in `process-monitor census selftest`.
For the class `observed-by-claim-no-arm-discharges`, the checklist question is whether each stub in a fixture records the argument that the scope item is about.

### M5 — No test checks which processes a scan vouches for (finding 9)

`tools/process-monitor/selftest.py@48f5d90e:3078`

**What is wrong.** `add_scan` writes `starts`, the map from pid to start that keeps a reused pid from getting another process's identity.
It keeps only processes whose start is the same in the table before the scan and the table after it.
`ShareFixture.read_table` returns the same rows both times, so that comparison never sees a difference.
`check_keys` compares only the key names of the file, the other cases use a hand-made `starts`, and no staged guard touches the line.

**Consequence.** If `starts` came from the second table alone, both new arms would stay green.
A pid reused between the walk and the second table would then be published with the new process's start beside the old process's owner.
Every borrower would judge the new process as the old one's, possibly as a leftover of a dead owner.
The shipped line is correct, and the watcher's own read before an end contains the consequence.

**Fix** (judged SOUND by a skeptic). Let the fixture answer a different second table: pid 9 with start 5 before the shell and start 6 after it, and one more pid only in the second table.
Assert that the written `starts` holds this process alone.
Add a `SHARE_GUARDS` entry that replaces the comprehension with `starts = after` and must fail that case.

**Left-shift gate.** That case and its staged guard, in `process-monitor census selftest`.
It is an instance of `fixture-passes-by-finding-nothing`: a check that compares two reads needs a fixture whose two reads differ.

## LOW

### L1 — The removal step states a wait that is now too short (finding 6)

`tools/process-monitor/README.md@48f5d90e:95`

**What is wrong.** The README says a watcher exits at its next tick, "`PROCMON_OWNER_TICK_S` seconds at most".
A tick can now wait 1.5 ticks for a scanner and then take its own scan before the next tick reads mode `off`.

**Consequence.** Behind a slow or hung scanner that is more than 30 s at the shipped tick of 20 s. (PINNED 2026-12-24)
An adopter who waits 20 s and deletes the registry can do so while a watcher still stands in it, and Windows refuses the removal. (PINNED 2026-12-24)

**Fix** (judged SOUND by a skeptic). Say that the watcher exits when its current tick ends, which can take one and a half ticks plus one scan.
Or tell the reader to wait until `tether.py status` shows that every watcher has exited.
The other two texts that say "next tick" give no seconds and stay true.

**Left-shift gate.** No existing leg can judge this sentence. The checklist class is `amendment-leaves-its-other-half-standing`, with the same search as M2: every text that turns the tick key into a time.

### L2 — "More sessions do not mean more scans" holds only in normal load (finding 7)

`help/process-cleanup.md@48f5d90e:55`

**What is wrong.** The new help paragraph says this with no condition.
The build's research record measured otherwise on a loaded machine: 0.7 scans per tick with 5 watchers and 3.5 with 15. (PINNED 2026-12-24)

**Consequence.** A reader who sees several scans per tick on a busy machine takes it for a fault, though the design allows it.

**Fix** (the skeptic's class-level fix). Name both causes, for example: "normally about one scan runs per tick however many sessions are open. When a scan fails, or takes longer than one and a half ticks, other watchers scan for themselves, so a busy machine can show several per tick."
The finder's proposal was judged INSTANCE-ONLY: it covers the slow scan and omits the failed one.

**Left-shift gate.** No existing leg can judge this sentence. The checklist class is `rate-quoted-without-its-denominator`: a rate in a shipped text names the load it was measured under.

review-shape kind=diff-review round=2 intensity=full at=synth raw=11 confirmed=11 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=8 low=2 agents=10 out-tokens=79805 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=1 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/process-monitor/tether.py@05c5b394:727 | high | high | confirmed | run_tick wraps read.share in `except OSError` only (tools/process-monitor/tether.py@05c5b394:725-728). read_scan's except list (591) and read_record's (198) both omit RecursionError. I ran json.loads('['*200000) on Python 3.12.10 and it raised RecursionError, whose bases are RuntimeError and Exception, so neither handler catches it. read_shared calls read_scan (623) before it can call add_scan, even when it holds the lock, so a file damaged this way is never overwritten. The exception reaches run_watch (790), which writes to stderr (DEVNULL in run_detached) and goes on: no heartbeat, no ends, and no stamp in `gone`, so the watcher never reaches its exit bound. At the base the same read ran inside run_pass under `except Exception` and gave a blind beat, so this diff introduced it. It also breaks spec section 5, which says each file that cannot be used means an own scan. The path is narrow because write_record renames whole files, hence high and not blocker. The fix cures both the damaged file and any other exception from the share, and the fallback read is already guarded. | sound | - | gate:process-monitor census selftest |
| 2 | correctness | tools/process-monitor/tether.py@05c5b394:740 | medium | medium | confirmed | `now` is read at line 709. read.share (726) can then wait SCAN_WAIT_TICKS * tick, 30 s at the shipped tick of 20, before read.table() runs at 731. Lines 740 and 778 still stamp the first sight of a gone owner with `now`. At the base only the record check and the conf read stood between the clock and the table. An owner that ends during the wait is therefore dated up to about 30 s early, and the watcher exit and remove_spent come that much before the real bound. The effect is contained: a shorter tail after the owner ends, and no wrong process ended. The proposed fix cures both `gone` stamps, but line 735 stamps `unread`, the same bound clock for an unreadable process table, with the same stale `now`, so the status 1 exit can also come early. | instance | - | gate:process-monitor census selftest (PINNED 2026-12-24) |
| 3 | correctness | help/process-cleanup.md:54 | medium | medium | confirmed | help/process-cleanup.md:50-51 still says everything an ended owner left `is gone within PROCMON_OWNER_BOUND_S of the end`, and the diff added the shared-scan paragraph directly under it. Spec section 5 (risks) says a borrowed scan can be two ticks old and `In the worst case that passes PROCMON_OWNER_BOUND_S`. The LIMITS in tether.py name later ends only for a wall-clock step. read_owner_conf (137) only requires grace + 2*tick < bound, so 40/20/81 is accepted with no room for the scan's age or the wait. The diff made the promise less true and told the user nothing. The effect is a late end, not a wrong one. The proposed text fix covers the help page and LIMITS, but process-monitor.template.conf:87-90 makes the same promise (`What an ended owner left is ended inside this`) and justifies the bound by one grace and two ticks. That is the comment an operator reads when choosing the value. | instance | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 4 | seams | tools/process-monitor/tether.py@05c5b394:727 | medium | medium | confirmed | Re-run in memory on Python 3.12.10: read_scan over '{"taken":' plus 200000 '[' raises RecursionError, which is neither OSError nor ValueError. read_record (tools/process-monitor/tether.py@05c5b394:190-199) catches only those two, and read_scan calls it outside its own try. run_tick guards read.share with `except OSError` alone (tools/process-monitor/tether.py@05c5b394:725-728), so the exception leaves before the table read, before `gone` is set and before write_heartbeat. run_watch (784-796) only writes it to stderr, which run_detached sends to DEVNULL, and loops. add_scan is never reached, so the bad file stays. The path is new in this diff. Reach is narrow, since write_record replaces the file whole, and nothing is ended wrongly. The fix is sound if the catch in read_scan also covers the read_record call, which stands above the present try; the run_tick half covers any other exception. | sound | - | gate:process-monitor census selftest |
| 5 | seams | tools/process-monitor/owner.py@ae99a1c3:797 | medium | medium | confirmed | Re-run in memory over the live table: with `starts` lacking the start-None pids and `listed` holding a stale entry for each, 59 start-None rows came back with source git-bash, session oldsession-x and msys_pid 77. At tools/process-monitor/owner.py@ae99a1c3:797 `starts.get(pid)` is None and row['start'] is None, so the guard passes, against the docstring and spec section 1. It is reachable when the listed process ended before add_scan's second table, or itself had no readable start, and its pid was then reused by a start-refused process. It is contained: derive_missing names the missing start, and run_judged_end judges with no shared scan. The proposed fix is unsound: it resets every start-None row to build_identity(), whose source is `unread`. I ran derive_ownership both ways over the live table with an empty registry: the present line gives 61 start-None rows FOREIGN/denied, the proposed line gives the same 61 UNSURE/unread by rule 8a. derive_counts counts ownerless UNSURE rows once aged, so every watcher would report some 60 system processes as unsure, on its own scans too, since those also pass `starts`. | unsound | - | gate:process-monitor census selftest |
| 6 | seams | tools/process-monitor/README.md:95 | low | low | confirmed | README.md:95 still says a watcher exits at its next tick, `PROCMON_OWNER_TICK_S` seconds at most. run_tick reads the conf once at its start, and read_shared can then wait SCAN_WAIT_TICKS = 1.5 ticks for the lock before add_scan runs its own scan, so mode `off` is next read only after that. At the 20 s tick that is over 30 s. At the base there was no such wait, so this diff made the stated bound wrong. It needs a slow or hung scanner, and the effect is a removal step that Windows refuses while a watcher stands in the registry directory, so it is a documentation defect. The other mentions (process-monitor.template.conf:84, help/process-cleanup.md:147) say `next tick` with no seconds and stay true, so correcting this one line covers the class. | sound | - | class:amendment-leaves-its-other-half-standing (PINNED 2026-12-24) |
| 7 | seams | help/process-cleanup.md:55 | low | low | confirmed | help/process-cleanup.md:54-55, added by this diff, says 'so more sessions do not mean more scans' with no condition. The build's research record (table of 2026-12-24, machine at 100%) shows the third prototype at 0.7 scans per tick with 5 watchers and 3.5 with 15. tether.py read_shared confirms the path: a watcher that waited SCAN_WAIT_TICKS (1.5) runs add_scan without the lock. In normal load the acceptance ledger shows 1.5 shells per tick at 1, 5 and 15 watchers, so only the loaded case is misdescribed. The accepted item covers the behaviour, not this sentence. It is documentation only. The proposed wording covers the slow scan but omits the other cause: a refused scan leaves no file (add_scan raises before write_record), so the next watcher to get the lock scans too, and the record says a third of the scans in the 3.5 run passed their limit. | instance | rate-quoted-without-its-denominator | class:rate-quoted-without-its-denominator |
| 8 | verification | tools/process-monitor/selftest.py@d4ac18ae:3126 | medium | medium | confirmed | Read from source, no suite run. ShareFixture.run_tick's judge stub takes scan=None and discards it, and every share is injected by the fixture. A grep of selftest.py finds no build_readers or run_pass, and read_shared only as the function called through the fixture. The only assertion on a scan reaching a judge is check_reread, which covers run_judged_end and wants None. So dropping scan in run_pass, dropping it in read_verdicts, or setting share=None in build_readers leaves both new arms green. The live arm test_tether_watcher_outlives_its_owner asserts only ended and spared processes, exit status and leftover records, which own reads satisfy equally. check_refused calls scan() by hand, so no arm runs a tick over a refused scan. The shipped wiring is correct today and losing it costs load, not a wrong end, so the effect is contained. That the arms are owed and unrun does not cover this gap in their content. The fix is workable: the strings 'conf, scan)' and 'read_identities(rows, scan)' each occur once in tether.py, as build_tether_with requires, and the owner functions are looked up at call time so they can be stubbed. | sound | - | class:observed-by-claim-no-arm-discharges |
| 9 | verification | tools/process-monitor/selftest.py@d4ac18ae:3078 | medium | medium | confirmed | add_scan builds starts from rows whose start equals the one in the second table. ShareFixture.read_table returns the same self.rows on every call, so that comparison never differs. check_keys compares key names only, check_reused passes a hand-made starts, check_rescanned uses literals, and 'the order of the reads' checks only the call log and the returned rows. No SHARE_GUARDS or SHARE_TICK_GUARDS entry touches the comprehension. With starts = after, all cases stay green, and a pid reused between the walk and the second table would be published with the new start beside the old owner's row; read_identities line 797 would then accept it for a borrower. The shipped code is correct, and the watcher's own read before an end contains the consequence. This is distinct from id 8, which is about wiring. The fix makes the two tables differ for a reused pid and a late pid, checks the written contents, and stages the exact regression. | sound | - | class:fixture-passes-by-finding-nothing |
| 10 | intent | tools/process-monitor/tether.py@05c5b394:740 | medium | medium | confirmed | Read at 48f5d90e. run_tick reads `now` first, then `read.share` can sleep in 0.5 s steps for up to SCAN_WAIT_TICKS (1.5) * tick = 30 s. Only then is the table read: by `read.table()` after a borrow, or by add_scan after the wait. Both `watch["gone"].setdefault(who, now)` in run_tick and `setdefault(one, now)` in run_pass stamp the value from before the wait. An owner that ends during the wait is therefore recorded as gone up to about 30 s before it ended, and the watcher exits that much short of a full bound after the end. help/process-cleanup.md:51-52 says it goes on for that bound. At the base, `read.clock()` was followed almost directly by `read.table()`, so this diff opened the gap. Spec section 3 says `now` keeps its present uses, but it does not note that `now` and the table are now apart, and the listed by-design items do not cover it. The effect is contained: the watch is shortened, never a wrong end, and named owners' records are kept. The proposed fix is unsound because it also moves the comparisons to `at[0]` while the gate before `read.share` stays on `now`. With `now - gone` = 100 the gate lets the tick borrow. After a 30 s wait `at[0] - gone` = 130, so status becomes 0 on a borrowed scan with own False. That last tick prunes nothing and leaves its own record and heartbeat behind, which is the fault section 4 and S6 rule out ('its last tick borrows nothing'). | unsound | - | gate:process-monitor census selftest (PINNED 2026-12-24) |
| 11 | intent | tools/process-monitor/selftest.py@d4ac18ae:3126 | medium | medium | confirmed | Read selftest.py at 48f5d90e. The stub judge in ShareFixture.run_tick is `lambda rows, conf, scan=None: (verdicts, self.registry, {})`, which drops `scan`, and build_share hands out None as the scan. A grep finds run_tick driven only through this fixture, and no use of build_readers anywhere in the suite. The nearby cases miss the hand-over: check_refused calls the scan returned by read_shared directly, check_reread covers only run_judged_end, and check_reused calls owner.read_identities directly. None of the SHARE_GUARDS or SHARE_TICK_GUARDS entries cuts `list(table.values()), conf, scan)` or `owner.read_identities(rows, scan)`. Dropping `scan` at either place makes read_identities fall back to read_msys_identities(), a second full walk for each watcher, and both new arms stay green. The shipped code does pass the scan on, so this is a coverage gap and not a live fault. Its effect would be lost sharing (S2), and a refused scan would be read again instead of blinding the tick. The fix is sound: each of the two staged strings occurs exactly once in tether.py, as build_tether_with requires. Recording the scan in the stub covers the run_tick to run_pass to judge hops, and driving the build_readers judge covers the last one. | sound | staged-break-substitutes-a-synthetic-value | class:observed-by-claim-no-arm-discharges |
