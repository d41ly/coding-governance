# The merge bar measured at d2b98b96e and bde9c36ae on node a

**Serves:** research TOOL-aDietedBar-1
**Made-by:** owner
**Caused-by:** TOOL-aDietedBar-3

Taken 2026-12-02 on node `a` (`DESKTOP-V6FBSJD`, 16 logical cores, 31.9 GB). Every figure names
its source. The per-leg rows are `2026-12-02-build-TOOL-aDietedBar-1-legs.tsv` beside this file,
"the table" below, written by the `-legtable.py` beside it from each run's `gate-ledger.tsv`.

## What was measured, and what was not

| Run | Tip | Shape | Wall | Legs run | Leg-seconds | Red | Source |
|---|---|---|---|---|---|---|---|
| push | `bde9c36a` | `GATE_FULL=1`, self-tests held, width 8 | 1684.6 s | 127 | 5172 | 22 | `gate-profile.jsonl` record 2; table column `push_s` |
| whole | `d2b98b96` | the same, with `HEAD` equal to `origin/main` | 3091.7 s | 127 | 7979 | 21 | `gate-profile.jsonl` record 1; table column `whole_s` |
| full with self-tests | not run | owner opt-in absent for this session | none | none | none | none | `help/slow-suites.md` |

- **The full bar with every self-test was NOT measured.** No grant exists for session `34ab115b`
  under `<git-common-dir>/suite-grants/`, so every slow suite would refuse with exit 77.
- **A push at this tip runs FULL.** The last full green, `4e6ac5f7` stamped 2026-11-18
  (`<git-common-dir>/gate-full-green`), is 101 first-parent landings behind `d2b98b96`
  (`git rev-list --first-parent --count 4e6ac5f7..d2b98b96`), against the hook's bound of 10
  (`.githooks/pre-push:1511`). So the push shape is `GATE_FULL=1` with the self-tests held.
- **The two runs differ in what the history legs grade.** With `HEAD` equal to the remote tip,
  `pass-order history` prints `range whole` and grades all of history; one commit ahead it prints
  `range d6688718..bde9c36a`. No push has `HEAD` equal to the tip, so the push row is the one a
  push pays. The whole row is what a bar run on the default branch itself pays.
- **The whole run's tree moved under it.** This session opened the build folder while that bar
  ran, and the runner printed `(the tree moved while the bar ran)`. Its wall and leg seconds
  stand; two of its reds, `memory hygiene (the pass checks)` and `build README slot contract`,
  were this session's half-written README. The push run's tree did not move
  (`tree_clean yes`, run record `20261202T025122Z-228/header`).
- **Neither run sets what the hook also exports**: `GATE_PUSH_BASE`, `GATE_ATTRIBUTE`,
  `GATE_REUSE_LINEAGE` and the run id (`.githooks/pre-push:2671`, `:2760`, `:2849`). Lineage reuse
  therefore could not fire here, and red attribution did not run.

## The node

| | Value | Source |
|---|---|---|
| Used memory at start | 34.3 % of 31.9 GB | `Win32_OperatingSystem`, read before the whole run |
| CPU load at start | 7 % | `Win32_Processor.LoadPercentage` |
| Other bars | none queued or running | `<git-common-dir>/gate-bar-queue` empty; run record `queued 0` |
| Reaped first | 2 orphan pythons, 15.4 h old | `tools/process-monitor/reap.py` |
| Profile line | `capable`, width 8 uncalibrated: absent, timeout off, ceilings live, wall 21600s | `run-gates.sh --print-profile` (DERIVED) |

Both readings are quiet-node readings. A role agent was reading files during part of the whole
run, which is light load and is stated rather than hidden.

## The regime

| Run | Longest leg (floor) | Work over width 8 | Regime | Packing | Source |
|---|---|---|---|---|---|
| push | `govkit acceptance matrix`, 1587.8 s, 94 % of wall | 646.5 s | floor | 1.06x | `profile_bar.py` summary, record 2 |
| whole | `pass-order history`, 2183.0 s, 71 % of wall | 997.4 s | floor | 1.42x | `profile_bar.py` summary, record 1 |

Both bars are floor-bound: no pool width and no trimming of small legs moves either wall. The
push bar without its longest leg would be bounded by `routed commits name a specced unit` at
707.3 s (the table), which exceeds the 448 s that the remaining 3584 leg-seconds make at width 8. (DERIVED)

## Where the seconds go, push run

Ranked from the table's `push_s` column.

| Leg | Seconds | Share of 5172 | Verdict |
|---|---|---|---|
| `govkit acceptance matrix` | 1587.8 | 30.7 % | fail |
| `routed commits name a specced unit` | 707.3 | 13.7 % | fail |
| `memory hygiene` | 316.3 | 6.1 % | fail |
| `drift-audit records` | 200.1 | 3.9 % | ok |
| `tags (the resolver's checks)` | 199.5 | 3.9 % | fail |
| `leak shapes (every leftover ends within its bound)` | 192.7 | 3.7 % | fail |
| `pass-order history` | 163.0 | 3.2 % | ok |
| `transition-audit arms` | 138.9 | 2.7 % | ok |
| `memory hygiene (the pass checks)` | 129.6 | 2.5 % | fail |
| `spec tokens (a spec's own names resolve)` | 125.8 | 2.4 % | fail |

The first two legs are 44 % of all leg-seconds. By chunk, `declarations` is 4185 s of 5172, (DERIVED)
`records` 515, `product` 394 and `wiring` 79 (the table, summed by `chunk`).

## Against the earlier readings

| Reading | Tip | Shape | Wall | Queue wait | Legs run | Leg-seconds | Source |
|---|---|---|---|---|---|---|---|
| 2026-10-07 | `fa68a767` | full with self-tests, contended at 94 to 96 % memory | 13,324 s | not recorded | 126 | 54,045 | aMeteredSweep `-speed-research.md:15` and its `-legs.tsv` (DERIVED) |
| 2026-11-30 | `a51d2468` | push, self-tests held | about 6617 s of legs | 7202 s | 125 | 19,250 | `<git-common-dir>/gate-ledger.tsv` run `push-17959989488187465968-4049751`; `gate-last-summary.txt` (DERIVED) |
| 2026-12-02 push | `bde9c36a` | push shape, quiet | 1684.6 s | 0 | 127 | 5172 | this record |

**The hours of 2026-11-30 were queue wait and a loaded host, not leg growth.** The 125 legs both (DERIVED)
runs executed cost 19,250 s then and 4980 s now, and the median leg ran 7.3 times longer then (the (DERIVED)
table, `nov30_s` over `push_s`). Two legs joined since, costing 193 s together. The queue added (DERIVED)
7202 s before the first leg. Sixteen legs were retried after a ceiling kill on 2026-11-30 (DERIVED)
(`gate-last-summary.txt`); none was on the push run and one on the whole run.

What that reading does not show is what loaded the host on 2026-11-30. The ledger records no
load figure, so that cause is not attributed here.

## The speed features, in these two runs

| Feature | Fired | Evidence |
|---|---|---|
| Hold of the kit self-tests | yes, 106 legs | the summary line's `106 held: 106 kit` (DERIVED) |
| Bounded pool, width 8 | yes | run record `width 8` |
| Per-leg ceilings and the serial retry | armed; 1 retry on the whole run, 0 on the push run | the two summary lines |
| Guard scoping | no | `GATE_FULL=1` bypasses guards, and 10 of the 127 legs run carry one (the table, `guarded`) (DERIVED) |
| Verdict cache and reuse | no | the runner reuses nothing under `GATE_FULL`; neither summary carries a reuse count |
| Lineage reuse | could not | `GATE_REUSE_LINEAGE` is the hook's export and this run had none |
| Longest-first order from the ledger | not on the whole run, which had no ledger; yes on the push run | packing 1.42x then 1.06x |
| Width calibration | no | profile line `uncalibrated: absent` |
| Paired slots | no | no profile row declares `slots`; run record `queued 0` |
| Doc-only skip | no | `docs_base` is empty in the run record |
| Pass legs | not a bar path | 28 legs carry `pass_leg` and each ran as an ordinary leg (DERIVED) |

## The reds of the push run

Twenty-two legs, from `gate-last-summary.txt` of run `20261202T025122Z-228`. Four are this build's
own records at `bde9c36a`, fixed in the commit that carries this record: `memory hygiene`,
`memory hygiene (the pass checks)`, `build README slot contract` and
`edges (every declared edge parses, is registered and resolves)`. `record causes` carries two rows
of the same cause beside older ones.

| Leg | What its log says | Class |
|---|---|---|
| `govkit acceptance matrix` | its scratch install's `check-microformats.test.sh` printed `owner opt-in absent` | caused by the absent opt-in |
| `spawn budget (forks per hot entrypoint)` | `check-unattended` measured 0 forks against a ceiling of 809 | probably the same refusal; unproven |
| `slow suites carry the opt-in block` | `module 'resolve_bash_lib' has no attribute 'resolve_bash'` | a bug: the function was renamed `scan_bash` |
| `encoding posture (JavaScript text IO names its encoding)` | `tools/hooks/scratch-guard.js@04ccaa3b:2943`, `appendFileSync` names no encoding | a bug |
| `gate-leg conformance` | one leg's purpose is 70 characters, bound 60 | a bug |
| `loop stage coverage` | self-test arms `tree` and `role-derived` fail | undiagnosed |
| `leak shapes (every leftover ends within its bound)` | 4 red of 33 shapes and 14 cases | undiagnosed |
| `encoding posture (an entry point writes stdout as UTF-8)` | 5 registry rows the scan no longer finds | stale rows to delete |
| `portability (shell lines only shrink)` | 6 suites grew past their rows | the inlined opt-in block; owner decision |
| `shell hygiene (a quoting hazard)` | 8 files measure one `tab-ifs-read` site above their rows | the inlined opt-in block; owner decision (DERIVED) |
| `routed commits name a specced unit` | `2257751b`, a Red-fix commit that edited three specs | history; owner decision |
| `roles catalogue` | 47 prompt records carry no `item=` in their marker | record debt |
| `writing practice (records and units)` | 38 unpinned facts and one stale row | record debt |
| `positional (the citation check alone)` | 39 unlisted citations | record debt |
| `tags (the resolver's checks)` | the same 39 | record debt |
| `record causes (causes and orphans over the legacy population)` | causeless and orphan records | record debt |
| `spec tokens (a spec's own names resolve)` | dTotalRecall's packet differs from a fresh render | record debt |
| `instruction envelopes` | `memory/guides/BUILD-METHOD.md` fits its row, so its hold must end | record debt |

`brief-recorded` was red on its serial retry in the whole run and green in the push run, where it
graded a narrower range. That is a different population, not a flake, and it is not proven either
way here.

## After the push run: fixes and two diagnoses

Taken after the table above was written, on the same quiet node. Each fixed leg was run alone
with its manifest command and read green; no bar has re-run them together yet.

| Leg | State now | Evidence |
|---|---|---|
| `encoding posture (JavaScript text IO names its encoding)` | fixed here, green alone; the fix landed as main's 7c41fb494 | this build's commit dropped in the 2026-12-03 rebuild |
| `encoding posture (an entry point writes stdout as UTF-8)` | fixed here, green alone; the rows landed as main's d24d32e83 | dropped in the rebuild |
| `gate-leg conformance` | fixed here, green alone; the fix landed as main's 8558a3da7 | dropped in the rebuild |
| `loop stage coverage` | fixed, green alone: the `UserPromptSubmit` hook had no `[[hook]]` row in `tools/loop/loop.toml`; the fix landed as main's 7c41fb494 | dropped in the rebuild |
| `positional (the citation check alone)` and `tags (the resolver's checks)` | fixed, green alone | `positional.py pin` over three aWarnedSuite records and this build's own |
| `record causes (causes and orphans over the legacy population)` | fixed, green alone | `record_causes.py --backfill` over nine aWarnedSuite records |
| `spec tokens (a spec's own names resolve)` | its packet arm fixed; the leg itself not re-run | `chain-packet.py --check dTotalRecall` reads byte compare green |
| `build README slot contract` | fixed, green alone | two `bound` rows in `memory/project/readme-contract.txt` |
| `memory hygiene`, `memory hygiene (the pass checks)`, `edges (…)` | this build's own records; the pass checks and edges green alone, the whole hygiene leg not re-run | `check-memory-hygiene.sh --only 9,21,23` exit 0; `edge_grammar.py --check` green |

**`leak shapes` passes alone and fails beside other legs.** Run alone with
`python tools/process-monitor/leak_shapes.py --check` it exited 0 and printed 14 breaks of 14 cases
and 0 red (DERIVED from that run's last line). In the push run it printed 3 red, each
`the broken copy spares` a list of process ids, in the cases `sibling-session`, `owner-alive` and
`reused-owner-pid` (its leg log). One solo run is one reading: it shows the leg can pass on this
tree, and it does not show which neighbour in the pool it collides with.

**`spawn budget` reads 0 forks because the entry point it measures refuses.** Its red row is
`check-unattended`, measured 0 against a ceiling of 809 (DERIVED from its leg log). The command of
that row in `memory/project/fork-ceilings.txt` runs `tools/unattended/check-unattended.sh`, and
that script calls `check_suite_grant` at tools/unattended/check-unattended.sh@ad70958a:114, which exits 77
under an agent with no grant. No run with a grant has been seen, so the leg going green with one
is expected and not observed.

Still red and not fixed here: `govkit acceptance matrix` and `spawn budget` (the absent opt-in),
`leak shapes` (above), and seven legs that close only by an owner decision: `routed commits name a
specced unit`, `portability (shell lines only shrink)`, `shell hygiene (a quoting hazard)`,
`slow suites carry the opt-in block`, `roles catalogue`, `writing practice (records and units)`
and `instruction envelopes`.

## The final push-shaped bar, at a9625df1

Run after the fixes above, the tree untouched, the same shape and node. Its rows are the table's
`final_s` and `final_verdict` columns.

| | Value | Source |
|---|---|---|
| Wall | 2309.9 s, queue wait 0 (DERIVED) | `gate-profile.jsonl` record 3 |
| Legs | 127 run, 106 held, 12 red, 0 retried (DERIVED) | the run's summary line |
| Leg-seconds | 5145.4 (DERIVED) | the same record |
| Floor | `govkit acceptance matrix`, 1620.3 s (DERIVED) | the same record |
| Packing | 1.43x, against 1.06x on the push run (DERIVED) | the two records |

The wall is 625 s longer than the push run's on almost the same leg-seconds (DERIVED), and the packing
ratio says the pool was fed in a worse order. Why the order differed is not established here.

Twelve red. Ten are the legs the section above leaves open. Two were new, both from this
build's own commits, and both are fixed in the commit that carries this section and read green
alone, with no bar re-run over them:

- `kickoff-manifest ratchet`: `tools/gate-legs.json` moved in 762b2570 and the manifest's
  `last-audit` was not re-stamped. It is re-stamped, the manifest's claims about that file
  being unchanged.
- `memory hygiene`, check 27: this build's first decision row near-matched TOOL-aWarnedSuite-3
  with no relation named. The row now carries `coexists-with`.

`writing practice (records and units)` also gained two findings from this build: the planner's two
prompt records quote a figure with its unit from the question they were handed, and a rendered
prompt cannot be edited without breaking its task hash. They join that leg's owner decision.

No wall is recorded in `tools/run-gates/bar-wall-evidence.txt`: every run here was red, and the
full bar below did not complete.

## The full bar with every self-test, at d10208f4

Run `20261202T105051Z-330`, `GATE_FULL=1 GATE_SELFTESTS=1`, the owner's slow-suite grant live, the
tree untouched. Its rows are the table's `full_s` and `full_verdict` columns. A first attempt, run
`20261202T090059Z-1854`, died with the session after 19 legs (DERIVED) and counts for nothing.

| | Value | Source |
|---|---|---|
| Verdict | RED, killed: the runner's 21600 s wall fired during the serial retries (DERIVED) | the run's summary |
| Wall | 22499.6 s, queue wait 0 (DERIVED) | `gate-profile.jsonl` record 4 |
| Legs | 233 run, 0 held, 0 skipped, 66 red at the kill, 2 passed on retry (DERIVED) | the run record's leg rows |
| Red by kind | 27 timeouts, 39 fails (DERIVED) | the same rows |
| Leg-seconds | 73855.1, so the bar is bound by total work at 9231.9 s of perfect packing (DERIVED) | the profile record |
| Floor | `foreign-prefix parity`, killed at its 7500 s ceiling (DERIVED) | the same record |
| Packing | 2.44x (DERIVED) | the same record |

The reading is contended for about two minutes by a sibling session's `leak shapes` probe, by that
session's own report.

`govkit acceptance matrix` passes under the grant, so its earlier red was the missing opt-in
alone. It took 5885.3 s here against 1620.3 s with the self-tests held (DERIVED).

Nine legs each took more than 2000 s (DERIVED): `foreign-prefix parity`, `manifest-check
self-test`, `govkit acceptance matrix`, `run-gates canary`, `unattended kit gate`, `memory-hygiene
self-test`, `run-gates evidence`, `policy fixtures` and `run-gates turnstile`. Three shapes
explain them, none of them the size of the repository:

- A suite that runs other suites. `foreign-prefix parity` runs every self-test at three prefixes;
  the canary, evidence and unattended-gate legs run bars or suites inside themselves.
- Process count. The sibling design session counted 621 process starts in one self-test of the
  matrix (DERIVED, its report), each expensive under Git-Bash on Windows and starved at width 8.
- Whole-history rescans, as `routed commits name a specced unit` does on every push.

The owner's ruling, typed on 2026-12-02: a test that needs thousands of seconds in this repository
is itself broken. This record adopts it as the reading of those nine legs.

### The reds, re-run alone

The owner stopped measurement here; the unattended kit suites were stopped after 2 of 29 and are
not measured. The 47 red legs under 1000 s (DERIVED) that are no owner decision yet were re-run
alone, serially, each at its own ceiling, while another session's bar held the node (DERIVED).
Rows: `2026-12-02-build-TOOL-aDietedBar-1-alone.tsv`, by the `-alone.py` beside it.

- 5 pass alone: `leak shapes`, `loop adapt fixtures`, `loop composition fixtures`, `loop scenario
  fixtures` and `tags positional selftest`. Their bar red was load.
- 12 still reach their ceiling alone, on a loaded node. Load is not ruled out for them.
- 30 fail alone on named assertions. They are defects, in the suite or in what it tests.

One of the 30, the python-resolver leg, carries fourteen unrelated failing rows on its own: four
drifted inline copies, a coverage population, a feed-writer census and two idiom bans. The held
tier has rotted across most kits, because no boundary runs it: it reddens unseen, and the next
landing builds on the red.

None of the 30 is fixed here. Each needs its own diagnosis in its own kit, several span more than
the red-fix lane's three paths, and the fix may not loosen the assertion. That is a repair build,
and its scope is this section's table.
