# aLoweredFloor — the closing measurement: two push-shaped bars through the profiler

**Serves:** journal TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7
**Caused-by:** TOOL-aLoweredFloor-3

Each bar was run by the main loop on node a as `python tools/run-gates/profile_bar.py`, self-tests held, on a clean tree. Every figure below is PINNED from the profiler's own record in the worktree's `gate-profile.jsonl`, or from the leg log it names.

## The first bar, at `82cc5a2e3`, run `82cc5a2e-20261202T235648Z-w8`

It earned the ledger rows a later bar can reuse. No reuse mode was asked for.

| Reading | This bar | aDietedBar's baseline |
|---|---|---|
| wall | 2295.1 s (PINNED) | 1684.6 s (PINNED, aDietedBar's measurement record) |
| longest leg | `govkit acceptance matrix`, 2173.5 s (PINNED) | the same leg, 1587.8 s (PINNED, aDietedBar's leg table) |
| regime | floor-bound | floor-bound |
| legs | 126 executed, 2 skipped, 106 held, 19 failed (PINNED) | — |

The node was not quiet: the processor read 52 % (PINNED, `Win32_Processor.LoadPercentage` at the start) with two other sessions working, and no other bar held the turnstile. The wall is slower than the baseline because the matrix leg ran slower, and this branch does not carry the design session's fix for it.

What fired, read from the run's own output:

- **Unit 6, the scope skip.** `positional (the citation check alone)` and `memory hygiene (the pass checks)` each read `skip`, while their parents `tags (the resolver's checks)` and `memory hygiene` executed. 2 legs skipped (PINNED).
- **Unit 4, `leak shapes`.** The leg read `ok` in a bar the profiler started: `14 case(s), 14 break(s)`, `0 red`, 229 s (PINNED), with the `members-only limits` row `ok`. It was red in every earlier bar the profiler started.
- **Unit 5, `spawn budget`.** The counter measured its `check-unattended` row at 834 forks against a ceiling of 809 (PINNED) and the leg read red. Before the unit it read 0 forks for that row.
- **Units 3 and 7, verdict reuse.** Nothing fired, and nothing could: no reuse mode was asked for, and the ledger held no full row under the new key scheme.

The 19 red legs are listed in the profiler's record. Those carrying a row of this build are in the wrap-up's open items.

## The second bar, at `e5e16aaad`, run `e5e16aaa-20261203T003710Z-w8`

Run with `GATE_REUSE_LINEAGE=1` exported, as the pre-push hook exports it on a full decision. Between the two bars the branch gained one fix commit under `tools/run-gates/` and `help/`, and one records commit.

| Reading | This bar | The first bar | aDietedBar's baseline |
|---|---|---|---|
| wall | 1965.7 s (PINNED) | 2295.1 s (PINNED) | 1684.6 s (PINNED) |
| longest leg | `govkit acceptance matrix`, 1854.5 s (PINNED) | 2173.5 s (PINNED) | 1587.8 s (PINNED) |
| regime | floor-bound | floor-bound | floor-bound |
| legs | 102 ok, 7 reused, 2 skipped, 106 held, 17 failed (PINNED) | 107 ok, 2 skipped, 19 failed (PINNED) | — |

The processor read 27 % (PINNED) at the start, and no other bar held the turnstile.

- **Unit 3, verdict reuse.** 7 legs read `reuse` (PINNED): `transition-audit arms`, `straggler-guard arms`, `code record`, `kit/dogfood doc parity`, `govkit refusal join`, `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` and `codebase-map gate coverage`. Their seconds on the first bar sum to 295.3 (DERIVED from the first bar's record), which is 36.9 s of work-bound wall at width 8 (DERIVED). The spec's bound was 310.5 leg-seconds and 38.8 s. The baseline reused 0 legs.
- **Unit 7, path sets.** 0 legs (PINNED), as no leg declares a set.
- **Unit 6, the scope skip.** The same 2 children read `skip`.
- **Units 4 and 5.** `leak shapes` read `ok` again, and `spawn budget` read red at the same count.
- **The red set.** No leg failed here that passed on the first bar. `help page commands` and `cleanup posture (a tree removal that swallows its error)` failed there and pass here, after `7865feb19`.

## What the two bars say

The wall did not fall below the baseline, and it could not: both bars are bound by `govkit acceptance matrix`, which this branch does not change, and that leg ran slower on this node today than in the baseline run. Reuse and the scope skip remove work from under the floor, so they show in the leg counts and in the work total, 6921.9 s on the first bar and 6484.4 s on the second (PINNED), and not in the wall.

## What these do not show

A quiet node. The effect of levers 1 and 2, which are on `refs/heads/branch/two-leg-speed-design-d51d7c`. Any suite arm this build added, since each sits in a held slow suite.

## The third bar, at `ffa5a4486`, run `ffa5a448-20261203T021448Z-w8`

Taken after the owner asked for `refs/heads/branch/two-leg-speed-design-d51d7c` to be merged here, so it is the first reading with levers 1 and 2 beside this build's. Same command, lineage reuse exported.

| Reading | This bar | The second bar | aDietedBar's baseline |
|---|---|---|---|
| wall | 1082.7 s (PINNED) | 1965.7 s (PINNED) | 1684.6 s (PINNED) |
| `govkit acceptance matrix` | 979.0 s (PINNED) | 1854.5 s (PINNED) | 1587.8 s (PINNED) |
| `routed commits name a specced unit` | 196.9 s (PINNED) | 881.1 s (PINNED) | 707.3 s (PINNED) |
| total leg work | 4855.8 s (PINNED) | 6484.4 s (PINNED) | — |
| regime | floor-bound, on the matrix leg | floor-bound | floor-bound |
| legs | 106 ok, 3 reused, 2 skipped, 106 held, 17 failed (PINNED) | 102 ok, 7 reused, 2 skipped, 17 failed (PINNED) | — |

The wall is 601.9 s under the baseline (DERIVED), 36 % (DERIVED).

The bar waited 4189 s (PINNED) in the turnstile queue behind another session's bar and then held the turnstile alone. The profiler still marks the run not quiet: it saw 6 run-gates processes of another tree (PINNED) when it read the process table. The processor read 7 % (PINNED) before the wait.

- **Reuse fell from 7 legs (PINNED) to 3.** The merge changed files under `tools/memory-tree/` and `tools/playbook/`, which sit inside the guards of four of the seven, so their keys moved and they ran. That is the invalidation rule working, read from a real bar.
- **The red set is the same 17 legs (PINNED).** No leg failed here that passed on the second bar, and none that failed there passes here. Both legs the merge sped up are still red.
- **The scope skip, `leak shapes` and `spawn budget`** read as on the second bar.

## The fourth bar, at `18ba23293`, run `18ba2329-20261203T145601Z-w8`

Taken at the branch tip on the owner's ask, after the fix for the closing review's item H1 (`d3b8898e0`) and two records commits. Same command, lineage reuse exported.

| Reading | This bar | The third bar | aDietedBar's baseline |
|---|---|---|---|
| wall | 1125.4 s (PINNED) | 1082.7 s (PINNED) | 1684.6 s (PINNED) |
| `govkit acceptance matrix` | 1014.9 s (PINNED) | 979.0 s (PINNED) | 1587.8 s (PINNED) |
| `routed commits name a specced unit` | 195.8 s (PINNED) | 196.9 s (PINNED) | 707.3 s (PINNED) |
| total leg work | 5136.3 s (PINNED) | 4855.8 s (PINNED) | — |
| regime | floor-bound, on the matrix leg | floor-bound, on the matrix leg | floor-bound |
| legs | 102 ok, 7 reused, 2 skipped, 106 held, 17 failed (PINNED) | 106 ok, 3 reused, 2 skipped, 106 held, 17 failed (PINNED) | — |

The wall is 559.2 s under the baseline (DERIVED), 33 % (DERIVED).

The bar waited 0 s (PINNED) in the queue, and the profiler marks the run quiet: no run-gates process of another tree was in the process table it read. This is the first quiet reading of the four.

- **Reuse rose from 3 legs (PINNED) to 7.** The four legs whose keys the merge moved ran on the third bar and cached at their new keys; nothing under their guards changed since, so they reused here.
- **The red set is the same 17 legs (PINNED) as the third bar's.** No leg failed here that passed there, and none that failed there passes here.
- **The scope skip** passed over the same two children, `positional (the citation check alone)` and `memory hygiene (the pass checks)`.
- **`leak shapes (every leftover ends within its bound)`** passed, in 216.5 s (PINNED).
- **`spawn budget (forks per hot entrypoint)`** failed, as on every bar since unit 5 made it honest; its ceiling is the owner's decision.
- **The matrix leg ran 35.9 s slower** (DERIVED) than on the third bar on a quieter node; one reading each does not separate that from run-to-run spread.

## The fifth bar, at `3154c5765`, run `3154c576-20261203T210841Z-w8`

Taken at the branch tip after units 8, 9, 10 and 12, the red fix `19a8ea1ce` and the records pass `3154c5765`. Same command, lineage reuse exported.

| Reading | This bar | The fourth bar | aDietedBar's baseline |
|---|---|---|---|
| wall | 1544.0 s (PINNED) | 1125.4 s (PINNED) | 1684.6 s (PINNED) |
| `govkit acceptance matrix` | 1333.3 s (PINNED) | 1014.9 s (PINNED) | 1587.8 s (PINNED) |
| `routed commits name a specced unit` | 211.2 s (PINNED) | 195.8 s (PINNED) | 707.3 s (PINNED) |
| total leg work | 6435.4 s (PINNED) | 5136.3 s (PINNED) | — |
| regime | floor-bound, on the matrix leg | floor-bound, on the matrix leg | floor-bound |
| legs | 104 ok, 5 reused, 2 scoped, 106 held, 17 failed (PINNED) | 102 ok, 7 reused, 2 skipped, 106 held, 17 failed (PINNED) | — |

The wall is 140.6 s under the baseline (DERIVED), 8 % (DERIVED).

The bar waited 90 s (PINNED) in the queue, and the profiler marks the run not quiet: 6 foreign run-gates processes (PINNED) were in the process table it read, and the turnstile's beacon named another worktree before it started. Every leg's time here is a loaded machine's, so this wall does not compare with the fourth bar's quiet one.

- **Reuse fell from 7 legs to 5 (PINNED).** `transition-audit arms` and `straggler-guard arms` ran: units 8 to 12 changed files under their guards.
- **The scope skip** passed over the same two children, and the runner's closing line now counts them as `(2 scoped)`, unit 10's key.
- **`spawn budget (forks per hot entrypoint)`** passed, in 394.3 s (PINNED), on the owner's raised ceiling.
- **`leak shapes (every leftover ends within its bound)`** passed, in 234.4 s (PINNED).
- **The red set is 17 legs (PINNED) again, with one swap.** `spawn budget` left it. `drift-audit records` joined it: `non_terminal_specs_cited_by_product_source` names units 3, 5, 6 and 7, which the owner's ruling of 2026-12-03 put back to INPROGRESS until their suite arms run. The leg clears when those units close, and the set is shrink-only, so they are not listed.
- **The other 16 reds are the fourth bar's**, among them `portability (shell lines only shrink)`, where the runner (3939 against 3802, DERIVED) and `.githooks/pre-push.test.sh` (2666 against 2623, DERIVED) stay above their rows, and `shell hygiene (a fork spent on builtin work)`, which reds on `tools/unattended/unattended.test.sh` measuring under its row, not on this build's suites.
