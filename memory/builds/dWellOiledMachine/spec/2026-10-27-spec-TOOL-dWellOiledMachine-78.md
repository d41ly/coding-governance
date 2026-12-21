# TOOL-dWellOiledMachine-78 — one supervisor per build: the tick's liveness read with the recorded image and stamp, `unknown` held as live, and the start claimed exclusively

**Status:** CLOSED · rev-3 · 2026-12-13 · node a · Tier-2 · base 0689e7fa · streams tooling · order 29 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-78-deviation-781.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-78-deviation-781.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-78-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-78-acceptance-ledger.md) | journal | — |
| [2026-12-13-build-TOOL-dWellOiledMachine-78-widen-35.md](../build/2026-12-13-build-TOOL-dWellOiledMachine-78-widen-35.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-78-deviation-1577.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-78-deviation-1577.md) | deviation | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-79 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of this build, round 1
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md`),
finding 64, item H15, at HIGH. TOOL-dWellOiledMachine-6 S2 starts a supervisor unless
`check_pid_alive` reads `yes`, without passing the image and start stamp S1 records, without handling
`unknown`, and with no exclusion between overlapping ticks. An `unknown` probe or two overlapping
scheduler ticks start a second supervisor on one epoch, which defeats S7's fence and launches a second
act on the item; a recycled pid reads `yes` and stalls the build. This unit makes the liveness read
exact, treats `unknown` as live, and lets exactly one tick start a supervisor.

## 2. Scope (IN)

- **S1** — The exact read. `run_supervisors` (`resume-tick.sh`, 6 S2) passes the pid file's recorded
  image and start stamp to `check_pid_alive <pid> <image> <stamp>`
  (`tools/unattended/lib-unattended.sh:661`), so a recycled pid reads `no`. Observed by AC2.
- **S2** — `unknown` is live. A read of `unknown` starts nothing and prints
  `supervisor — <slug> · liveness unknown · not started`, so a probe that cannot look never doubles a
  supervisor. Observed by AC3.
- **S3** — The exclusive start. Before it starts a supervisor, the tick claims
  `<git-common-dir>/gov/supervisors/<slug>.starting` with one `mkdir`, an atomic create, writing its
  own pid and UTC stamp inside. A tick that loses the `mkdir` prints
  `supervisor — <slug> · starting elsewhere` and starts nothing. The winner re-reads the pid file under
  its claim, starts nothing when it now reads `yes` or `unknown`, otherwise starts S1 of 6 through
  `run_detached`, waits up to `SUPERVISOR_BEAT_SECONDS` for the pid file to name the new pid, and
  removes its claim. Observed by AC1.
  **Readers:** by name: READER NOT IN TREE — the supervisor and its pid file are TOOL-dWellOiledMachine-6's, unbuilt at HEAD; `tools/unattended/resume-tick.sh` gains the claim. by value: NO VALUE READERS — the claim directory is read only by the ticks that race for it.
- **S4** — A claim left by a dead tick. A `.starting` directory whose recorded tick pid
  `check_pid_alive` reads `no` and whose stamp is older than two `SUPERVISOR_BEAT_SECONDS` is removed
  by renaming it to `<slug>.starting.stale.<own pid>` and deleting that, so of two ticks reaping one
  claim exactly one rename wins, and the tick retries the claim once. Observed by AC4.

  **Readers:** by name: `tools/unattended/resume-tick.sh`, the tick that reaps the claim. by value: NO VALUE READERS — the stale name is deleted by the tick that made it.
## 3. Non-goals (OUT)

- No change to the supervisor's own beat, fence or reconcile: 6 S1, S6 and S7 stand.
- No restart cap: TOOL-dWellOiledMachine-47's `runtime.restarts`.
- No lock in Python: the tick is bash, and `mkdir` is the turnstile's atomic claim.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-6` — `run_supervisors`, the supervisor pid file and its recorded image and stamp, which this unit reads exactly and claims exclusively
- **hands-off** `TOOL-dWellOiledMachine-80` — S4's stale test, named `check_supervisor_claim_stale`, which gains the incomplete-claim arm (finding 1)
- **hands-off** `TOOL-dWellOiledMachine-83` — S3's claim and S4's rename break, which that unit puts behind the lifted guarded lock (finding 30)
- **hands-off** `TOOL-dWellOiledMachine-89` — S3's claim, whose parent that unit makes and whose failure it classifies (finding 63)
- **hands-off** `TOOL-dWellOiledMachine-90` — the claim's recorded pid read as the Windows pid, its `unknown` reading, and the fixture's bash resolver (findings 23, 24, 64)

## 4. Design

### Evidence

- `check_pid_alive <pid> [image] [not-after]` answers `no` for a pid held by another image or by a
  process started after the stamp, and `unknown` when the probe cannot look
  (`tools/unattended/lib-unattended.sh:645-669`).
- 6 S1 records pid, image and start stamp (`spec-6.md:30-36`); 6 S2 starts on anything but `yes` and
  passes neither (`spec-6.md:38-46`).
- `grep -n "lock\|overlap" tools/unattended/resume-tick.sh` names no tick lock at this base, and 6 adds
  none.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `<slug>.starting` | directory claim under `gov/supervisors/` | none |
| `double-tick`, `unknown-probe`, `recycled-pid`, `stale-claim` | `supervise.py --fixture` plants | none |

### Files touched (estimate)

- `tools/unattended/resume-tick.sh` (or `tools/runtime/resume-tick.sh` once TOOL-dWellOiledMachine-28
  moves it): S1 to S4
- `tools/runtime/supervise.py`: the fixture plants

### Alternatives rejected

- **`locks.py hold_lock` per slug.** It waits, where a tick that loses should start nothing, and it
  needs a Python spawn on every tick for a claim bash makes with one `mkdir`.

## 5. Production-readiness checklist

- security — none beyond exactly one act session per item, which the fence relies on.
- perf / scale — one `mkdir` and one `rmdir` per start, none on a live supervisor.
- error / empty / loading states — S2 and S3 each print why nothing started.
- observability — every tick decision is one `supervisor —` line.
- risks — a persistently `unknown` probe starts no supervisor at all; the line repeats every tick, so
  the stall is visible.
- testing — AC1 to AC4 and the arm in §7.
- migration — none.
- user docs — `help/runtime.md`'s supervisor section names the claim.

## 6. Acceptance criteria

- **AC1** — When `python supervise.py --fixture --plant double-tick` starts two ticks together twenty
  times over one build lease with no supervisor running, every run ends with exactly one supervisor
  process and one `started` line.
  Red when: two supervisors run on one epoch.
- **AC2** — When `--plant recycled-pid` plants a pid file whose pid now belongs to another image, the
  tick reads `no` and starts one supervisor.
  Red when: the recycled pid reads `yes` and no supervisor starts.
- **AC3** — When `--plant unknown-probe` makes the image probe fail, the tick prints
  `liveness unknown · not started` and starts nothing.
  Red when: an `unknown` read starts a supervisor.
- **AC4** — When `--plant stale-claim` leaves a `.starting` directory from a dead tick older than two
  beats, the next tick removes it and starts one supervisor.
  Red when: a dead tick's claim blocks every later start.

## 7. Gates

`unattended kit gate` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `runtime selftest`

The unattended kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/runtime/supervise.py · covers AC1 AC2 AC3 AC4 · the four plants staged against 6 S2's start-unless-`yes` with no claim · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit round 1, finding 64 (H15).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-80, TOOL-dWellOiledMachine-83, TOOL-dWellOiledMachine-89, TOOL-dWellOiledMachine-90.
- rev-3 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.

## 10. Reuse audit

The seams reused are `check_pid_alive`'s image and stamp arguments
(`tools/unattended/lib-unattended.sh:661`), unused by 6 S2, and the turnstile's `mkdir` claim
(`resolve_free_slot`, `tools/run-gates/run-gates.sh:1626`). The probe
`python tools/codebase-map/reuse_lookup.py "exclude two ticks starting one supervisor"` ranked
`read_tick_registration`, `derive_run_starts` and `ts_tick_start`, the last being the turnstile's tick
start, which this unit's claim mirrors; no supervisor-start exclusion exists.

Recall terms used: `python tools/memory-recall/query.py "how does the node tick decide a supervisor is
alive" --terms "supervisor pid file check_pid_alive image start stamp unknown overlapping tick
exclusive create"`
