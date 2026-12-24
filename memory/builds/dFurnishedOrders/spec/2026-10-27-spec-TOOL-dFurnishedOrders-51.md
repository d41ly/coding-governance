# TOOL-dFurnishedOrders-51 — unit 49's interrupt probe reads the pid its kill path targets: a Python stub writing `os.getpid()`, that pid read live before the interrupt in the kill's own namespace, and a no-op tree kill that reds the arm

**Status:** CLOSED · rev-4 · 2026-12-23 · node d · Tier-2 · base 84ab3c6f · streams tooling · order 28 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-50-round6-fix-return.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-50-round6-fix-return.md) | research | TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 |
| [2026-10-27-build-TOOL-dFurnishedOrders-51-deviation-511.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-51-deviation-511.md) | deviation | — |
| [2026-10-27-build-TOOL-dFurnishedOrders-51-deviation-512.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-51-deviation-512.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-51-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-51-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-51-widen-64.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-51-widen-64.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-10-27-prompt-TOOL-dFurnishedOrders-50-round6-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dFurnishedOrders-50-round6-fix-brief.md) | research | TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-50-landed-guard.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-50-landed-guard.md) | research | TOOL-dFurnishedOrders-50 |
| [2026-10-27-review-TOOL-dFurnishedOrders-50-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-50-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-5 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-47-spec-audit-round1.md`)
confirmed finding **id 24 at HIGH**, report item **H2**. No other id shares that item.

`TOOL-dFurnishedOrders-49` S6 and AC5, and `TOOL-dFurnishedOrders-46` AC17 before them, were specced with "a
stub that writes its pid" and "the pid is gone within 15 s". They did not say which pid namespace the stub
writes in or the check reads. On this host a Git-Bash stub's `$$` is an MSYS pid. The report measured
`$$` 1803, its `/proc/$$/winpid` 37272, and the Popen pid 20264. A Windows liveness read finds no
process at 1803, reads it as gone at once, and greens the arm even when `run_tree_kill` leaves the
child running. That is a check certifying what it does not check.

Units 46 and 49 built the case `interrupt` of arm 75 with a Python stub and read the child through its own
`Popen` handle, so the finding does not stand in the landed code. One thing is left: a pid file that names
another process and a child already dead before the interrupt fail the case under the same words. This unit
gives each its name, and observes the rest, a no-op tree kill included. It builds one step after unit 49
(order 28).

## 2. Scope (IN)

Each item is read against `c5a6a3a28e`, where units 46, 48 and 49 are landed. "Held" means the item stands
there, so the pass owes its observation alone; "Left" names what is still to build. The case is `interrupt` of
arm 75 in `tools/roles/adopt-roles.test.sh`.

- **S1** — The stub writes the pid the kill path targets. Held: the stub is a Python script run by
  `sys.executable`, it writes `os.getpid()` under another name, renames the file and sleeps 60 s, and the case
  compares that pid with the `pid` of the `Popen` object the runner waits on, which is the one `run_tree_kill`
  hands `taskkill`. A mismatch fails the case.
  Left: the failure's name. A mismatch prints `the pid file named the live child: False`, the words a dead child
  prints too. The pass makes it print `DEAD PROBE: stub pid is not the child's pid`. Observed by AC2.
- **S2** — The liveness read is in the kill's namespace. Held: before the raise and after it the case reads the
  child with `poll()` on the `Popen` object the runner started, on Windows and POSIX alike. That handle is the
  kill's own target. It cannot meet a reused pid, since the system keeps the process entry while the handle, or
  the unreaped child, is there; and it answers running or ended, with no third answer to mistake for ended. S1's
  comparison ties the pid file to it. So `read_process_created` of `tools/run-gates/measure_legs.py`, which this
  item once loaded, would show nothing more, and the case loads nothing (§8 F1). The pass owes the observation
  alone. Observed by AC1 and AC2.
- **S3** — The child is live before the act the case grades. Held: the patched `Popen.wait` acts on its first
  call alone and hands every later one, the kill path's `taskkill` child among them, to the landed wait. The
  first call waits for the pid file, then reads the pid and the child's state, and a child not live there fails
  the case. After the interrupt reaches the caller, the case polls for up to 15 s and passes only on an ended
  child.
  Left: the name of that failure, which today is S1's. The pass makes it print `DEAD PROBE: stub pid <n> not live
  before the interrupt`, `<n>` the pid read. The first call still raises `KeyboardInterrupt` in every branch, so
  the runner's own kill ends whatever runs, and the recorded name is what fails the case. Observed by AC2.
- **S4** — A no-op kill reds the arm. Held: under a `run_tree_kill` that does nothing, the stub is still running after
  15 s, and the case fails printing `ended: False`. The pass owes the observation
  alone, and the suite's own is owed at the close, by the staged break on §7's `New arm:` line. Observed by AC2.
- **S5** — No sleeper outlives a run. Held: once the verdict's reading is taken, the case calls `kill()` on the
  handle, which ends the one process it names on either platform, so no kill is addressed by a pid number. The
  pass owes the observation alone. Observed by AC2.

## 3. Non-goals (OUT)

- The assertion that the kill path ran whole (report id 9) and the early exit for a stub that never
  starts (id 5). The minors batch `TOOL-dFurnishedOrders-52` takes them, over the patched wait this
  unit hands it.
- The name of a stub that never wrote its file. Unit 49 S6 built it, and it stands before both of this unit's.
- Changing `run_tree_kill` or the canonical `run_bounded` block. This unit grades them and edits
  neither.
- A shared pid-liveness library. The case needs none (S2).
- The report's left-shift gate (a checklist entry and a policy check on `$$` pid files): no clause of
  this build names it.
- Any answer in the ledgers of units 46 and 49. Unit 46 AC17 and unit 49 AC5 read true as they answer them.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-46` — AC17's interrupt arm in the roles adopter suite, whose stub, pid and liveness read S1 to S3 pin (id 24)
- **consumes-from** `TOOL-dFurnishedOrders-49` — S6's patched `Popen.wait` and AC5, whose named failure S1 and S3 extend with two more (id 24)
- **hands-off** `TOOL-dFurnishedOrders-52` — the patched wait with its live read and the arm's cleanup, which unit 52 S15 and S20 hold to a whole kill path and an early exit (ids 24, 9 and 5)
- **hands-off** `TOOL-dFurnishedOrders-58` — the stub, the state read, the cleanup and AC2, which unit 58 S1 to S5 settle (ids 1, 30, 2, 29, 33 of the seventh audit)
- **hands-off** `TOOL-dFurnishedOrders-60` — S5's cleanup, which unit 60 S11 makes end the held child on every branch (id 4 of the eighth audit)

## 4. Design

### The interrupt probe, after this unit

```
patched Popen.wait(self, timeout=None), its first call:
    until the pid file exists, or the landed bound is past: sleep 0.05                      held
    record the first that holds:
        the pid file is absent    -> DEAD PROBE: stub never started                         held (unit 49)
        its pid is not self.pid   -> DEAD PROBE: stub pid is not the child's pid            S1
        self.poll() is not None   -> DEAD PROBE: stub pid <pid> not live before the interrupt   S3
        none of them              -> nothing
    raise KeyboardInterrupt                                                                 held
every later call -> the landed Popen.wait                                                   held
after it: poll() up to 15 s, then kill() on the handle                                      held
the case passes: KeyboardInterrupt reached the caller, nothing recorded, the child ended
on a failure it prints: the name recorded, else what was raised and `ended: <bool>`
```

The slice stands in single quotes of the shell, so the apostrophe of S1's name is spelled `\u0027` there.

### What it does not check

- A child the stub itself spawns. The stub spawns none, and `/T`'s reach into a deeper tree is unit
  39's runner's concern, not this arm's.
- The instant between the pre-interrupt read and the raise. A stub that died in it reads as killed; it sleeps
  60 s, so nothing ends it there.

### Inventory

Minted: the printed tokens `DEAD PROBE: stub pid is not the child's pid` and
`DEAD PROBE: stub pid <n> not live before the interrupt`. No function, flag or file.

### Migration

None: one case of a self-test arm, no stored data.

### Rollout

Live at landing, at order 28, after units 46 and 49 and beside unit 50, with which it shares no written path. The
suite is the roles kit's `project-owned` file, withheld from installs, so no shipped byte moves, and the pass
moves no version line. Where the edit adds a code line, the main loop widens the suite's row of the `shell-role`
ledger after the merge, as it did for unit 49.

### Files touched (estimate)

- `tools/roles/adopt-roles.test.sh`

### Alternatives rejected

- **A bash stub writing `/proc/$$/winpid`.** That pid is a descendant of the `Popen` pid (the report
  measured 37272 under 20264). Its death then depends on `/T` reaching it, which the aReapedSpinner
  record measured failing in an MSYS tree. S1's equality check could not hold for it.
- **Read the pid through `read_process_created`.** It opens a pid by number, which the handle already holds, and
  it would couple the roles suite to the run-gates kit's module.
- **`tasklist /FI "PID eq <n>"`.** It parses localized text, and its "no task" answer reads the same
  as a failed call.

## 5. Production-readiness checklist

- security — none moved: a test arm that kills only the child it started, through its handle.
- perf / scale — adds no wait: two comparisons the case already makes, reported apart.
- error / empty / loading states — a stub that never wrote, a stub pid that is not the child's and a child not
  live are three named DEAD PROBE lines.
- observability — a failure prints one name, or what was raised and whether the child ended.
- risks — under an interpreter that starts another process to run the script, the `Popen` pid is not the script's
  and S1's name prints. Unit 58 S4 takes that case.
- testing — AC1 and AC2 by probes; the arm of §7 at the close.
- migration — none.
- user docs — none: a self-test arm.

## 6. Acceptance criteria

- **AC1** — When `python -B -c` runs the body of the case `interrupt` over the canonical `run_bounded` with the
  suite's stub, the pid in the file equals the child's `Popen` pid and `poll()` reads it running before the raise.
  `KeyboardInterrupt` reaches the caller, `poll()` reads it ended within 15 s, and the case passes.
  Red when: the pid the arm checks is not the pid the kill path targets. It observes S1, S2 and S3, held at
  `c5a6a3a28e`.
  fixture: a stub `.py` and a pid file under `%TEMP%`.
- **AC2** — When the same body runs three more times, the case fails each time and prints one line of its own:
  - with `run_tree_kill` replaced by a no-op: `ended: False` after 15 s, and after the case's own `kill()` the
    handle reads the child ended;
  - with a stub that writes the pid of a process it started and reaped, then sleeps: `DEAD PROBE: stub pid is not
    the child's pid`;
  - with a stub that starts a helper and exits, the helper writing the stub's pid two seconds later: `DEAD PROBE:
    stub pid <n> not live before the interrupt`, `<n>` the `Popen` pid.

  Red when: a no-op kill, or a pid no live child carries, passes the case; or the last two print the same words,
  as at `c5a6a3a28e`. The first run observes S4 and S5, held there.
  fixture: three stub scripts and a pid file under `%TEMP%`.
  cost: 15 s for the no-op run, and two for the helper's.

## 7. Gates

`roles adopter self-test` · `govkit selftest` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC2 · no new check: the case `interrupt` of arm 75 names a pid that is not the child's and a child not live before the raise, staged by the two stubs of AC2, and its kill half staged by replacing `run_tree_kill` with a no-op in the roles kit's copy of the canonical block, each after deleting `tools/roles/__pycache__` and running Python with `-B` · none

`govkit selftest` is named because unit 50 keeps `{prefix}/roles/` in that leg's guard.

## 8. Open questions

- **F1 — Which stub and which liveness read?** Options: (a) a Python stub writing `os.getpid()`,
  read by `read_process_created`, picked 2026-10-27; (b) a bash stub writing `/proc/$$/winpid`, read the same
  way; (c) either stub, read by `tasklist`; (d) the Python stub, read by `poll()` on the runner's own `Popen`
  object. (b) names a descendant `/T` may not reach, so a correct kill could red. (c) parses localized text.
  (a) and (d) read the same process, and (d) needs no pid lookup, no second platform branch and no module of
  another kit. Unit 46 built (d). RESOLVED (agent, 2026-12-23, delegated): (d), rung 3, the reuse of a landed
  seam. options: (d) > (a) > (b) > (c) · pick: (d) · admitted-by: principle.p18. widens: none · relaxes: none
- **F2 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F3 — How does this unit meet the units it lands on?** Units 46 and 49 and the canonical `run_bounded`
  of unit 39 are built. RESOLVED (agent, 2026-10-27, delegated): each item is re-grounded on them and records
  what a landed unit already closed, rung 1, the brief's rule, as §2 does over `c5a6a3a28e`. widens: none ·
  relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-5 promotions, id 24
  (HIGH, item H2).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-58, promoted from the spec audit of the round-6 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-50-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-60, promoted from the spec audit of the round-7 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md`); nothing else moved.
- rev-4 · 2026-12-23 · §1 to §8, §10 · re-grounded on units 46 and 49 at `c5a6a3a28e`: S2, S4 and S5 read held; S1 and S3 owe one failure name each, over the landed comparison and wait; the read is `poll()` on the runner's own handle, so no module is loaded and F1 is resolved again; AC2's reaped-child stub meets S1's name, and a third stub meets S3's; `measure-legs selftest` leaves the leg line; no ledger owes an answer; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-50-landed-guard.

## 10. Reuse audit

The seams extended, each read at `c5a6a3a28e`:

- The case `interrupt` of arm 75 in `tools/roles/adopt-roles.test.sh`, which unit 46 built and unit 49 gave its
  first named failure, for S1 to S5.
- `run_bounded` and `run_tree_kill` of `tools/run-gates/regen.py`, inlined in `tools/roles/roles_lib.py`, read
  as the target namespace for S1 and graded by S4's break.
- The aReapedSpinner signal-namespace record
  (`memory/builds/aReapedSpinner/build/2026-09-08-build-TOOL-aReapedSpinner-4-signal-namespace-measured.md`), for
  the bash stub §4 rejects.

gov's reader of a pid by number, `tools/run-gates/measure_legs.py#read_process_created`, was found and is not
used (S2). For the two names no existing seam fits but the record the landed case already keeps. The recall probe,
run again 2026-12-23, returned TOOL-aReapedSpinner-10 (the kill signal is chosen per row, and a native process
ignores MSYS `kill`) and spec TOOL-aReapedSpinner-4, beside this build's own specs. Neither disagrees with source.

Recall terms used: `python tools/memory-recall/query.py "how does a self-test read whether a killed child ended"
--terms "Popen handle poll pid reuse liveness interrupt stub taskkill GetExitCodeProcess"`
