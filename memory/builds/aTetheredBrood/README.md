---
slug: aTetheredBrood
opened: 2026-11-25
ids: TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10 TOOL-aTetheredBrood-11 TOOL-aTetheredBrood-12 TOOL-aTetheredBrood-13 TOOL-aTetheredBrood-14 TOOL-aTetheredBrood-15 TOOL-aTetheredBrood-16 TOOL-aTetheredBrood-17 TOOL-aTetheredBrood-18 TOOL-aTetheredBrood-19 TOOL-aTetheredBrood-20 TOOL-aTetheredBrood-21 TOOL-aTetheredBrood-22 TOOL-aTetheredBrood-23 TOOL-aTetheredBrood-24 TOOL-aTetheredBrood-25 TOOL-aTetheredBrood-26 TOOL-aTetheredBrood-27 TOOL-aTetheredBrood-28 TOOL-aTetheredBrood-29 TOOL-aTetheredBrood-30 TOOL-aTetheredBrood-31 TOOL-aTetheredBrood-32 TOOL-aTetheredBrood-33 TOOL-aTetheredBrood-34 TOOL-aTetheredBrood-35 TOOL-aTetheredBrood-36 TOOL-aTetheredBrood-37 TOOL-aTetheredBrood-38 TOOL-aTetheredBrood-39 TOOL-aTetheredBrood-40 TOOL-aTetheredBrood-41 TOOL-aTetheredBrood-42 TOOL-aTetheredBrood-43 TOOL-aTetheredBrood-44 TOOL-aTetheredBrood-45 TOOL-aTetheredBrood-46 TOOL-aTetheredBrood-47 TOOL-aTetheredBrood-48 TOOL-aTetheredBrood-49 TOOL-aTetheredBrood-50 TOOL-aTetheredBrood-51
authorized-by: prompt
---

# aTetheredBrood — every process gov-launched work starts is owned, and ends when its owner ends

## The problem this build exists to solve

Agent sessions, role agents, gate bars and hooks working under gov leave processes running after the
work that started them has ended, and the `process-monitor` kit, the session hook, the gate runner's
own cleanup and the guards do not stop it. On node a on 2026-11-25 the monitor reported no orphan
while hundreds of parentless `tail` processes were alive. This build fixes the cause and the class:
gov prevents the idioms that leak, attributes what gov-launched work starts to its owner, ends an
ended owner's tree within a declared bound, and says what it cannot attribute. The prompt and its
brief are in `prompts/`.

## Expected improvements

- A wait loop no longer leaves a process per iteration: it is refused with the replacement named.
- A killed session, stopped task, bar or lander leaves no tree behind past the declared bound.
- A monitor that cannot see reads as blind, never as clean.

## Detriments if this is not built

- Leftovers accumulate by the hundred until somebody notices and stops them by hand.
- The monitor keeps reporting a clean machine over them.

## Build-level rules

- **Classification (M2)**: seven units at open and sixteen after the closing review added 8 to 13 and the close added 18, 21 and 22, MISSING at open, Tier-2 for 2 to 5, which attribute, kill, refuse or launch.
- **Safety outranks cleanup**: a kill needs positive evidence of a gov owner and of that owner's end; when unsure, report and leave it.
- No process of this machine is ended by the work except fixtures the run itself started.
- `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` and the worktree and branch of `dBoundRoles` are not touched; the diff to `tools/hooks/scratch-guard.js` stays small.
- No full bar while another session's bar or lander is running on node a, and no gate ceiling changes.
- No spec audit: not declared; the cue, two or more units, is carried to the wrap-up.

## Parked decisions

None.

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aTetheredBrood-1` | a leak catalogue: one minimal fixture per leak shape, run against the live process table, with the idiom scan over gov's own scripts; one gate leg |
| 2 | `TOOL-aTetheredBrood-2` | owner attribution: a process names its owner (session, call, gate bar, lander, driver) from what it inherited, after its parent died and whatever its command line says |
| 3 | `TOOL-aTetheredBrood-3` | end-of-owner cleanup: a dead owner's tree ends within the declared bound, each member re-identified by pid and start time through the handle that kills it, and a watcher that outlives the owner runs it |
| 4 | `TOOL-aTetheredBrood-4` | the refusal and the replacement: a bounded wait helper, and the leaking idioms refused before they run for the main loop and every agent |
| 5 | `TOOL-aTetheredBrood-5` | gov's launchers own what they launch: the lander, the pre-push hook and the post-merge bar declare an owner, so a stopped bar or lander is cleaned up like a session |
| 6 | `TOOL-aTetheredBrood-6` | the truth a session reads: found, reaped and named unattributable counts add up, and a blind or failing monitor says so |
| 7 | `TOOL-aTetheredBrood-7` | adoption, docs and the re-judged backlog rows: help pages, kit READMEs, adopter steps and fragments, the soak, and the open rows of aReapedSpinner and aReapedTicket about process cleanup |
| 8 | `TOOL-aTetheredBrood-8` | repairs the builders reported: the Git Bash read survives SIGHUP, an already-ending target reads as gone, two leg guards name what their arms read (adopted at the build) |
| 9 | `TOOL-aTetheredBrood-9` | rule 2's protections each have a check that can fail (closing review round 1: H1) |
| 10 | `TOOL-aTetheredBrood-10` | the closing review's mediums and lows: a hung watcher, an off heartbeat, the launcher shim's checks, the owed measurements, a quoted substitution, the kept count, the roster (closing review round 1: M1 to M5, L1, L2) |
| 11 | `TOOL-aTetheredBrood-11` | a substitution opened inside a heredoc body stays inside it, and every recursive walk of the leak rows has a cost and depth row (closing review round 2: H1) |
| 12 | `TOOL-aTetheredBrood-12` | the comment skip of the leak rows' walk has a row that fails without it (closing review round 2: H2) |
| 13 | `TOOL-aTetheredBrood-13` | a here-string or a shift opens no heredoc span, the opener is carried, every disjunct and guard has a row that fails, and the restatements of the off heartbeat agree (closing review round 2: M1 to M4, L1, L2) |
| 18 | `TOOL-aTetheredBrood-18` | the adopter's clean arm is silent of the owner half by construction, and a leak shape's blind verdict is re-read within its bound before it is judged (the held suites at the close) |
| 21 | `TOOL-aTetheredBrood-21` | the Git Bash identity reader survives the bar's own load, so the leak shapes leg reads its verdicts under load as it does alone (the owner's ruling, fix reader first) |
| 22 | `TOOL-aTetheredBrood-22` | unit 21's moved-start and refused-start branches have an arm that fails without each, and the ended-row rule names the Windows read it holds for (TOOL-aTetheredBrood-21's review: one medium, one low) |
| 23 | `TOOL-aTetheredBrood-23` | the shape check judges the member an exec handed on to when every member it was handed ended during the read (AC7 of unit 21 under load) |
| 24 | `TOOL-aTetheredBrood-24` | an empty hand stays red, and the hand-off arm stages every guard of the re-take (closing review of units 22 and 23) |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 23 unit(s) · node a · opened 2026-11-25 · streams tooling
ids TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10 TOOL-aTetheredBrood-11 TOOL-aTetheredBrood-12 TOOL-aTetheredBrood-13
ids TOOL-aTetheredBrood-14 TOOL-aTetheredBrood-15 TOOL-aTetheredBrood-16 TOOL-aTetheredBrood-17 TOOL-aTetheredBrood-18 TOOL-aTetheredBrood-19 TOOL-aTetheredBrood-20 TOOL-aTetheredBrood-21 TOOL-aTetheredBrood-22 TOOL-aTetheredBrood-23 TOOL-aTetheredBrood-24 TOOL-aTetheredBrood-25
ids TOOL-aTetheredBrood-26 TOOL-aTetheredBrood-27 TOOL-aTetheredBrood-28 TOOL-aTetheredBrood-29 TOOL-aTetheredBrood-30 TOOL-aTetheredBrood-31 TOOL-aTetheredBrood-32 TOOL-aTetheredBrood-33 TOOL-aTetheredBrood-34 TOOL-aTetheredBrood-35 TOOL-aTetheredBrood-36 TOOL-aTetheredBrood-37
ids TOOL-aTetheredBrood-38 TOOL-aTetheredBrood-39 TOOL-aTetheredBrood-40 TOOL-aTetheredBrood-41 TOOL-aTetheredBrood-42 TOOL-aTetheredBrood-43 TOOL-aTetheredBrood-44 TOOL-aTetheredBrood-45 TOOL-aTetheredBrood-46 TOOL-aTetheredBrood-47 TOOL-aTetheredBrood-48 TOOL-aTetheredBrood-49
ids TOOL-aTetheredBrood-50 TOOL-aTetheredBrood-51

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aTetheredBrood-2 — the identity reader: every process names its owner from what it inherited, and one pure function judges it](spec/2026-11-25-spec-TOOL-aTetheredBrood-2.md) | 1 | 2 | CLOSED | rev-1 | 2026-11-25 |
| [TOOL-aTetheredBrood-4 — the refusal and the replacement: two leaking idioms are refused before they run, and a bounded wait takes their place](spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md) | 1 | 2 | CLOSED | rev-2 | 2026-11-25 |
| [TOOL-aTetheredBrood-3 — end-of-owner cleanup: a watcher that outlives its owner ends what the owner left, through handles that cannot name another process](spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md) | 2 | 2 | CLOSED | rev-2 | 2026-11-25 |
| [TOOL-aTetheredBrood-5 — gov's launchers own what they launch: the lander, the pre-push hook and the post-merge bar each declare themselves an owner](spec/2026-11-25-spec-TOOL-aTetheredBrood-5.md) | 3 | 2 | CLOSED | rev-2 | 2026-11-25 |
| [TOOL-aTetheredBrood-6 — the truth a session reads: the hook starts the watcher, reports its heartbeat, and the unattributable count is the population its documents describe](spec/2026-11-25-spec-TOOL-aTetheredBrood-6.md) | 3 | 1 | CLOSED | rev-2 | 2026-11-25 |
| [TOOL-aTetheredBrood-1 — the leak catalogue: every leak shape as one fixture, run live under an independent oracle, on one gate leg](spec/2026-11-25-spec-TOOL-aTetheredBrood-1.md) | 4 | 1 | CLOSED | rev-3 | 2026-11-26 |
| [TOOL-aTetheredBrood-8 — four repairs the builders reported: the Git Bash read survives SIGHUP, an already-ending target reads as gone, and two leg guards name what their arms read](spec/2026-11-26-spec-TOOL-aTetheredBrood-8.md) | 4 | 1 | CLOSED | rev-1 | 2026-11-26 |
| [TOOL-aTetheredBrood-7 — adoption, docs, the measurements and the re-judged rows of the process-cleanup work](spec/2026-11-25-spec-TOOL-aTetheredBrood-7.md) | 5 | 2 | CLOSED | rev-2 | 2026-11-26 |
| [TOOL-aTetheredBrood-9 — every part of a keeping predicate has a fixture row that only it decides, and the owner-rule arm breaks each part alone](spec/2026-11-26-spec-TOOL-aTetheredBrood-9.md) | 6 | 1 | CLOSED | rev-1 | 2026-11-26 |
| [TOOL-aTetheredBrood-10 — the closing review's mediums and lows: a stale watcher yields its slot, an old off heartbeat reads stale, the shim's checks fail when removed, a quoted substitution is read, a protected row is not counted, and the owed figures are measured](spec/2026-11-26-spec-TOOL-aTetheredBrood-10.md) | 7 | 2 | CLOSED | rev-1 | 2026-11-26 |
| [TOOL-aTetheredBrood-11 — a substitution opened inside a heredoc body stays inside it, and every recursive walk of the leak rows has a cost and depth row](spec/2026-11-26-spec-TOOL-aTetheredBrood-11.md) | 8 | 1 | CLOSED | rev-1 | 2026-11-26 |
| [TOOL-aTetheredBrood-12 — the comment skip of the leak rows' walk has a row that fails without it, and a twin that removes it](spec/2026-11-26-spec-TOOL-aTetheredBrood-12.md) | 9 | 1 | CLOSED | rev-2 | 2026-11-26 |
| [TOOL-aTetheredBrood-13 — a here-string or a shift opens no heredoc span, the opener is carried, every disjunct and guard has a row that fails, and the restatements of the off heartbeat agree](spec/2026-11-26-spec-TOOL-aTetheredBrood-13.md) | 10 | 2 | CLOSED | rev-1 | 2026-11-26 |
| [TOOL-aTetheredBrood-18 — the adopter's clean arm is silent of the owner half by construction, and a leak shape's blind verdict is re-read within its bound before it is judged](spec/2026-11-26-spec-TOOL-aTetheredBrood-18.md) | 11 | 1 | CLOSED | rev-1 | 2026-11-26 |
| [TOOL-aTetheredBrood-21 — the Git Bash identity reader survives the bar's own load: a row that ended during the read has no verdict, an unanswering one is unsure, and one hangup is read again](spec/2026-11-27-spec-TOOL-aTetheredBrood-21.md) | 12 | 2 | CLOSED | rev-1 | 2026-11-27 |
| [TOOL-aTetheredBrood-22 — unit 21's moved-start and refused-start branches each have a row that fails without them, and the ended-row rule names the Windows read it holds for](spec/2026-11-27-spec-TOOL-aTetheredBrood-22.md) | 13 | 1 | CLOSED | rev-1 | 2026-11-27 |
| [TOOL-aTetheredBrood-23 — the nohup shape judges the member its exec handed on to](spec/2026-11-27-spec-TOOL-aTetheredBrood-23.md) | 14 | 1 | CLOSED | rev-2 | 2026-11-27 |
| [TOOL-aTetheredBrood-24 — an empty hand is not re-taken, and every guard, filter and bound of the re-take has a row that fails without it](spec/2026-11-27-spec-TOOL-aTetheredBrood-24.md) | 15 | 1 | CLOSED | rev-1 | 2026-11-27 |
| [TOOL-aTetheredBrood-40 — who sends SIGHUP to the Git Bash identity read inside the full bar](spec/2026-11-28-spec-TOOL-aTetheredBrood-40.md) | 15 | 1 | CLOSED | rev-1 | 2026-11-29 |
| [TOOL-aTetheredBrood-42 — each run of the leak shapes pool makes a top directory of its own](spec/2026-11-28-spec-TOOL-aTetheredBrood-42.md) | 16 | 1 | CLOSED | rev-1 | 2026-11-28 |
| [TOOL-aTetheredBrood-41 — a Git Bash read that dies part-way resumes after its last whole record, and the row it died on reads unread](spec/2026-11-28-spec-TOOL-aTetheredBrood-41.md) | 17 | 2 | CLOSED | rev-2 | 2026-11-28 |
| [TOOL-aTetheredBrood-43 — a resumed start that dies before its first row keeps its resume point, and the count refusal prints the figures its check compares](spec/2026-11-28-spec-TOOL-aTetheredBrood-43.md) | 18 | 1 | CLOSED | rev-1 | 2026-11-28 |
| [TOOL-aTetheredBrood-46 — the leak shapes leg waits to a deadline, so the full bar's load cannot red it](spec/2026-11-30-spec-TOOL-aTetheredBrood-46.md) | 19 | 1 | CLOSED | rev-3 | 2026-11-30 |
<!-- /gen:build-units -->

Records: 183 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-10 TOOL-aTetheredBrood-11 TOOL-aTetheredBrood-12 TOOL-aTetheredBrood-13
TOOL-aTetheredBrood-18 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-21 TOOL-aTetheredBrood-22 TOOL-aTetheredBrood-23 TOOL-aTetheredBrood-24 TOOL-aTetheredBrood-40 TOOL-aTetheredBrood-41 TOOL-aTetheredBrood-42 TOOL-aTetheredBrood-43 TOOL-aTetheredBrood-46.

Ids whose spec moved past its audited revision: none — 0 of 23 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aTetheredBrood-2`, `TOOL-aTetheredBrood-4` | no |
| 2 | `TOOL-aTetheredBrood-3` | no |
| 3 | `TOOL-aTetheredBrood-5`, `TOOL-aTetheredBrood-6` | no |
| 4 | `TOOL-aTetheredBrood-1`, `TOOL-aTetheredBrood-8` | no |
| 5 | `TOOL-aTetheredBrood-7` | no |
| 6 | `TOOL-aTetheredBrood-9` | no |
| 7 | `TOOL-aTetheredBrood-10` | no |
| 8 | `TOOL-aTetheredBrood-11` | no |
| 9 | `TOOL-aTetheredBrood-12` | no |
| 10 | `TOOL-aTetheredBrood-13` | no |
| 11 | `TOOL-aTetheredBrood-18` | no |
| 12 | `TOOL-aTetheredBrood-21` | no |
| 13 | `TOOL-aTetheredBrood-22` | no |
| 14 | `TOOL-aTetheredBrood-23` | no |
| 15 | `TOOL-aTetheredBrood-24`, `TOOL-aTetheredBrood-40` | no |
| 16 | `TOOL-aTetheredBrood-42` | no |
| 17 | `TOOL-aTetheredBrood-41` | no |
| 18 | `TOOL-aTetheredBrood-43` | no |
| 19 | `TOOL-aTetheredBrood-46` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| run state | `RUN.md` |
| the units | the units table above |
| briefs | `2026-11-30-prompt-TOOL-aTetheredBrood-46-brief.md`, `2026-11-30-prompt-TOOL-aTetheredBrood-46-5-builder.md` and 72 more under prompts/ |
| reviews | `2026-11-28-review-TOOL-aTetheredBrood-41-42-diff-round1.md` (CLEAN WITH FIXES), `2026-11-27-review-TOOL-aTetheredBrood-23-closing-diff-round1.md` (CLEAN WITH FIXES) and 3 more under reviews/ |
| override | `2026-12-01-build-TOOL-aTetheredBrood-46-override-2.md`, `2026-11-29-build-TOOL-aTetheredBrood-43-override-1.md` |
| change | `2026-11-28-build-TOOL-aTetheredBrood-43-change-2.md`, `2026-11-28-build-TOOL-aTetheredBrood-43-change-1.md` |
| red-fix | `2026-11-30-build-TOOL-aTetheredBrood-43-red-fix-11.md`, `2026-11-29-build-TOOL-aTetheredBrood-40-red-fix-10.md` and 9 more under build/ |
| disposition | `2026-11-27-build-TOOL-aTetheredBrood-1-disposition-2.md`, `2026-11-25-build-TOOL-aTetheredBrood-1-disposition-1.md` |
| widen | `2026-12-01-build-TOOL-aTetheredBrood-7-widen-20.md`, `2026-12-01-build-TOOL-aTetheredBrood-5-widen-17.md` and 19 more under build/ |
| leg-tail | `2026-11-27-build-TOOL-aTetheredBrood-1-leg-tail-9.md`, `2026-11-27-build-TOOL-aTetheredBrood-1-leg-tail-17.md` and 15 more under build/ |
| flake | `2026-11-27-build-TOOL-aTetheredBrood-1-flake-3.md`, `2026-11-26-build-TOOL-aTetheredBrood-1-flake-2.md` and 1 more under build/ |
| research | `2026-11-28-build-TOOL-aTetheredBrood-40-targets.py`, `2026-11-28-build-TOOL-aTetheredBrood-40-probe.py` and 15 more under build/ |
| logs | `2026-11-30-build-TOOL-aTetheredBrood-46-1-acceptance-ledger.md`, `2026-11-28-build-TOOL-aTetheredBrood-43-1-acceptance-ledger.md` and 27 more under build/ |
| open asks | `BACKLOG.md`, 27 open |
| card ref | `refs/gov/builds/aTetheredBrood/card` |
<!-- /gen:build-routes -->
