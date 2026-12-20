# TOOL-dWellOiledMachine-18 — event waits woken by their record, and one sweep raising each wait past its declared deadline once

**Status:** CLOSED · rev-4 · 2026-12-15 · node a · Tier-2 · base 0689e7fa · streams tooling · order 44 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0296@6f945b2c whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-61 |
| [2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-8-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-59 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-12-06-build-TOOL-dWellOiledMachine-18-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-18-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-18-deviation-1337.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-18-deviation-1337.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-18-deviation-1338.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-18-deviation-1338.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-18-deviation-1339.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-18-deviation-1339.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Every wait gov holds today is `--hold` with a resume schedule, and it waits for a person
(`tools/unattended/unattended.sh:1191-1215`): one weekly-limit stall woke a session 115 times over 4.8
days, and eight run records still read HELD after their work landed (gap-rt-38). This unit gives a
wait a record of its own, keyed by the waited record's id and the build, woken when that record
arrives on the change feed, an owner request on a build no lease holds woken the same way, and one
sweep at the node tick, generic over each wait's declared deadline, that raises each wait past its
deadline exactly once (layer-runtime `[schedule]` and `[supervise]`, the stall-and-loop record's item
6). The release ceiling's arm is dShippedRelease's (the owner's FK-2-3).

## 2. Scope (IN)

- **S1** — The wait record (I29), `refs/gov/waits/<build>/<wait id>`, the wait id the first 12 hex of
  SHA-256 over `<kind> <record id> <build>`. Each state is one commit built by `build_gov_commit` and
  written by `write_gov_ref` (TOOL-dPlacedRequest-11 S1, S2), parented on the tip read, its message the
  header `gov-wait <build>/<wait id>`, a blank line and the keys `kind`, `record`, `build`, `on`,
  `after`, `deadline-seconds`, `outcome`, `state`, `fleet-tag` and `session`; `state` is `open`,
  `woken`, `raised` or `closed`, and a `woken`, `raised` or `closed` commit adds `by`, the commit that
  woke it, the sweep's session or the closing waiter's. Observed by AC1, AC2.
- **S2** — The declaration, `declare_wait(kind, record, build, on, seconds, outcome)` in
  `tools/runtime/waits.py` and
  `python waits.py declare <kind> <record id> <build> --on <ref> --seconds <n> [--outcome <name>]`:
  `on` is the ref the awaited record arrives at, every ref under a prefix when it ends in `/`, or
  `-` for a timed wait no record ends, and `after` its tip at the declaration, or `-` when no ref is
  there; a prefix's tip is the first 12 hex of SHA-256 over the sorted `<ref> <tip>` lines under it.
  A declaration on a key whose wait is not `open` appends a fresh `open` commit. A waiter that ends
  its own wait runs `python waits.py close <kind> <record id> <build>`, which writes `closed`. It
  prints the I29 line `wait — <kind> · <record id> · <build> · deadline <utc>`, the deadline the
  declaration's time plus the seconds. A second declaration of an `open` key prints
  `wait — already open · <wait id>` and exits 0; a kind outside `WAIT_KINDS` or an outcome outside
  `WAIT_OUTCOMES` is refused, exit 2, before any write. Observed by AC1, AC8.
- **S3** — The wake, in `sweep_waits(repo)` and `python waits.py sweep`: one bounded fetch of
  `refs/gov/waits/*` and of each open wait's `on` ref into the cache, then `add_feed_sightings`
  (TOOL-dPlacedRequest-13 S4); an `open` wait whose `on` tip differs from its `after` is written
  `woken` with `by` that tip, through a compare-and-swap on the tip read, and printed `wait — woken ·
  <kind> · <record id> · <build>`. A lost compare-and-swap re-reads and changes nothing. Observed by
  AC2, AC3.
- **S4** — The wake of a build no lease holds. A woken wait whose build lease, read through
  `unattended.sh --claims`, is absent, `released` or terminal runs its kind's `wake` from `WAIT_KINDS`
  once, under the cadence lease `refs/gov/leases/run/wake/<wait id>` (TOOL-dPlacedRequest-1 S1, the
  cadence `wake` a tag-grammar segment by TOOL-dPlacedRequest-18 S1) taken through `--lease acquire run
  wake <wait id>` and closed `--as landed` after it; a lease another node holds skips it. A build whose
  lease is live is its holder's: the position engine's `awaiting` answer reads the woken state.
  Observed by AC3.
- **S5** — The deadline, in the same sweep: each `open` wait whose declaration commit
  `check_deadline_passed <wait ref> <commit> <deadline-seconds>` (TOOL-dPlacedRequest-17 S4) reads
  passed, rc 0, is written `raised` through a compare-and-swap, and only the writer that wins runs the
  outcome. rc 1 and rc 2 leave it open, so a wait no feed has sighted is never raised. A `woken`,
  `raised` or `closed` wait is never raised again. An outcome `WAIT_OUTCOMES` marks `holder-only` is
  raised only by a sweep on the node whose fleet tag the wait names, since only its holder may write
  that build's leases. Observed by AC4, AC5, AC8.
- **S6** — The outcomes, `WAIT_OUTCOMES`, one row per name with its `holder-only` flag, shipping
  `owner-item` and `default`, neither holder-only: `owner-item` raises
  `raise_owner_item("wait-deadline", build, ["keep-waiting", "default"], "default", key=<wait id>)`
  (TOOL-dWellOiledMachine-48 S1), the kind `wait-deadline` joining `OWNER_ITEM_KINDS` in this unit;
  `default` writes the `raised` state only, which the waiter reads as its declared default taken.
  The sweep prints `wait — raised · <kind> · <record id> · <build> · <outcome>`. Observed by AC4.
- **S7** — The kinds, `WAIT_KINDS` in `waits.py`, one row per kind naming its default outcome and its
  `wake`, a function of the runtime kit or none. This unit ships `owner-request`, outcome
  `owner-item`, wake none until TOOL-dWellOiledMachine-3 sets it; each later kind joins in its own
  unit. Observed by AC1, AC3.
- **S8** — The node tick: `tools/unattended/resume-tick.sh` runs `waits.py sweep` once per tick after
  `owner_items.py decide`, so a wait raised in one tick has its item decided no earlier than the next;
  `--dry-run` prints what it would wake or raise and writes nothing; a failed sweep prints one line and
  leaves the tick's exit unchanged. Observed by AC6.
- **S9** — `help/runtime.md` gains a waits section: the record, the key, the wake, the one sweep, the
  outcomes and the release ceiling's arm left to dShippedRelease. Observed by AC7.
- **S10** — The fixture, `tools/runtime/waits_fixture.py --case <name>`: a bare remote and two clones
  under `%TEMP%` with short names, two fleet tags, the unattended kit resolved through
  `resolve_kit_dir`, and a recording `wake` registered for the case. It prints the verbs' last lines,
  the wait refs' states and the owner items posted. Observed by AC1 to AC6, AC8.

## 3. Non-goals (OUT)

- No release-ceiling arm: dShippedRelease declares `deploy.released`'s wait kind, its deadline
  `build.release-ceiling`, and its keep-waiting count.
- No owner item's own deadline: an owner item is the outcome a wait raises, and its decision past
  `run.owner-deadline` is TOOL-dWellOiledMachine-48 S4's.
- No pause, hold, dependency or mailbox wait of its own: TOOL-dWellOiledMachine-3 and -47 declare
  theirs, and KICK-dKeptSession-24 keeps the mailbox's.
- No journal line: a node-tick sweep carries neither the `act` nor the `session` key
  TOOL-dWellOiledMachine-16 S3 requires, and the `raised` commit on the wait ref is the record.
- No record-door verdict on `refs/gov/waits/`: TOOL-dWellOiledMachine-58's door covers four
  coordination namespaces, and a wait carries no authority beyond raising one item.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-48` — `raise_owner_item`, the `owner-item` outcome S6 runs once per wait past its deadline
- **hands-off** `TOOL-dWellOiledMachine-3` — `wait —`, the declared wait a pause is, and the `owner-request` kind's wake that unit sets
- **hands-off** `TOOL-dWellOiledMachine-47` — `wait —`, the declared wait the session-limit hold is, whose outcome at `runtime.hold-ceiling` that unit adds
- **hands-off** `TOOL-dWellOiledMachine-50` — `wait —`, the open waits whose half-deadline builds the wait graph
- **hands-off** `TOOL-dWellOiledMachine-46` — `wait —`, an open wait inside its deadline, which the progress ledger exempts and lets renew the lease
- **consumes-from** external — TOOL-dPlacedRequest-11's `write_gov_ref` and `build_gov_commit`, -13's `add_feed_sightings`, -17's `check_deadline_passed`, -1's `--lease` and `--claims`, and -18's cadence segment
- **hands-off** external — dShippedRelease's `deploy.released` wait kind and its release-ceiling arm

## 4. Design

### Evidence

- The waits today are holds: `run_hold` (`tools/unattended/unattended.sh:6848`) files each under
  `resume_schedule_name` (:1191), whose fire rule (:1200-1215) wakes a session at an instant or after a
  delay, never on a record and never with a deadline past which anything else happens.
- No sweep over waits exists: `git grep -n "deadline" -- tools/unattended/resume-tick.sh` finds
  nothing, and the tick's jobs are the worktree scan (`resume-tick.sh:419`) and the resume.
- The layer names the wake's key and lease: "keyed by (event, the exit record's id, build)", run "under
  its instance's cadence lease, so it needs no build lease", and an owner request on a build whose
  lease is gone "is an event too" (layer-runtime.md:812-820).

### Data model

```
gov-wait fx/3f9a0c11d2e4

kind: owner-request
record: 7c1d02aa9b3e
build: fx
on: refs/gov/life/fx
after: 4e1f…
deadline-seconds: 259200
outcome: owner-item
state: open
fleet-tag: a
session: s1
```

The deadline is judged on the observer clock from the declaration commit's first sighting, so a
node that fetched the wait late judges it later, never earlier.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `declare_wait` | function | `declare`, none |
| `sweep_waits` | function | `sweep`, none |
| `WAIT_KINDS`, `WAIT_OUTCOMES` | constants | none |
| `refs/gov/waits/` | ref namespace | none |
| `wait-deadline` | owner-item kind | none |
| `declare`, `close`, `sweep`, `show` | `waits.py` verbs | none |
| `waits_fixture.py` | fixture script | none |

`python waits.py show <build>` prints one I29 line per wait of the build with its state, the reader
TOOL-dWellOiledMachine-3, -47 and -50 read through.

### Files touched (estimate)

- `tools/runtime/waits.py`: the record, the four verbs, `WAIT_KINDS` and `WAIT_OUTCOMES`
- `tools/runtime/owner_items.py`: `wait-deadline` in `OWNER_ITEM_KINDS`
- `tools/runtime/waits_fixture.py`: the fixture
- `tools/unattended/resume-tick.sh`: the sweep at the tick
- `help/runtime.md`: the waits section

### Alternatives rejected

- **A node-local wait file.** A take-over on another node would not see the wait, and an owner request
  on a build no lease holds has no node to keep it.
- **A sweep per wait kind.** Each kind's ceiling would be one more loop at the tick, and the clause
  asks for one generic over each wait's declared deadline.
- **An outcome named as an argv in the record.** A ref any session can write would then name a
  command the tick runs; the outcome and the wake are names the kit's own tables map to code.

## 5. Production-readiness checklist

- security — the record carries names only: its outcome and wake resolve through the kit's closed
  tables, so no ref content becomes a command; writes go through the one ref writer.
- perf / scale — one bounded fetch per tick, one `check_deadline_passed` per open wait.
- error / empty / loading states — an unsighted wait is never raised; a lost compare-and-swap changes
  nothing; a fetch failure prints one line and leaves the tick's exit unchanged.
- observability — the `wait —` lines and the states on the ref, which the change feed carries.
- risks — a wait whose `on` ref moves for an unrelated reason wakes early; its waiter re-reads and may
  declare again.
- testing — the fixture cases under AC1 to AC6 and the arm in §7.
- migration — none: no wait record exists today; holds keep their schedules until
  TOOL-dWellOiledMachine-28 dissolves them.
- user docs — `help/runtime.md`.

## 6. Acceptance criteria

Each case runs `python waits_fixture.py --case <name>` in its scratch clones.

- **AC1** — When `--case declare` declares an `owner-request` wait twice for one record and build, the
  first prints `wait — owner-request · <record id> · fx · deadline <utc>`, the second `wait — already
  open`, and the remote holds one ref under `refs/gov/waits/fx/`; an unknown kind exits 2 and writes
  nothing.
  Red when: a second ref is written for one key.
- **AC2** — When `--case wake` writes a commit at the wait's `on` ref and runs `waits.py sweep`, the
  wait reads `woken` with `by` that commit; a sweep with `on` unchanged leaves it `open`.
  Red when: a wait is woken with its record unchanged, or stays open after it arrives.
- **AC3** — When `--case unleased-request` declares an `owner-request` wait on a build with no build
  lease and writes the request at `on`, the first sweep runs the recording wake once under
  `refs/gov/leases/run/wake/<wait id>` and the second runs nothing; with the build lease live on
  another node, no wake runs.
  Red when: the wake runs twice, never, or under a held build.
- **AC4** — When `--case owner-request-past` plants an `owner-request` wait with `--seconds 1`, sleeps
  past it and runs `waits.py sweep` three times, exactly one owner item `owner item wait-deadline fx
  <wait id>` is posted and the wait reads `raised`.
  Red when: the planted owner-request wait past its deadline is raised twice, as a sweep with its
  `raised` check removed and its item keyed by the run's time shows, or never.
- **AC5** — When `--case two-nodes` runs the sweep from both clones at once over one wait past its
  deadline, one wins the compare-and-swap, one item is posted, and the loser prints nothing raised.
  Red when: both nodes raise the wait.
- **AC6** — When `bash tools/unattended/resume-tick.sh --dry-run` runs in the fixture clone with one
  wait past its deadline, it prints `wait — raised` as a would-be line and the ref still reads `open`.
  Red when: the dry run writes the state, or the tick runs no sweep.
- **AC7** — When `grep -n "refs/gov/waits" runtime.md` runs over the help page, it names the record,
  and the page names `waits.py sweep` and the release ceiling's arm as dShippedRelease's.
  Red when: the record, the sweep or the hand-over is absent.
- **AC8** — When `--case closed-and-holder` closes one timed wait (`--on -`) before its deadline and
  plants a second past it whose outcome the case marks `holder-only` with fleet tag `b`, a sweep from
  tag `a` leaves both as they are and a sweep from tag `b` raises only the second.
  Red when: a closed wait is raised, or a holder-only outcome runs on another node.

## 7. Gates

`unattended kit gate` · `memory hygiene` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `runtime selftest` · `runtime points registry`

The broad guard `{prefix}/` leaves the line by the checker's floor. The unattended kit's self-test
suites are waived for this build's landing (README rule 8).

New arm: tools/runtime/waits_fixture.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC8 · each planted case staged against a sweep with its compare-and-swap and `raised` check removed · none

## 8. Open questions

- **F1 — Where does a wait live?** (a) A gov ref per wait, written by `write_gov_ref`; (b) a node-local
  file; (c) a mailbox message. (b) is lost at a take-over and has no node for a build no lease holds,
  and (c) would add a kind to KICK-dKeptSession-5 S3's closed twelve, a parent change. Rung 3, the most
  capable option, written through the one ref writer the Tier-2 pricing already covers. RESOLVED
  (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — Is an owner item a declared wait of this sweep?** (a) No: an owner item is the outcome a wait
  raises, and TOOL-dWellOiledMachine-48 S4 decides it past `run.owner-deadline` with the same
  `check_deadline_passed`; (b) yes, folding that unit's decision into this sweep as a kind. (b) re-opens
  an earlier unit's verb for no criterion either clause states, and a wait raising an item that is
  itself a wait doubles every deadline. Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens:
  none · relaxes: none
- **F3 — What exactly wakes a wait?** (a) The `on` ref's tip, or a prefix's digest of tips, differing
  from the one read at the declaration; (b) any feed event at `on` after the declaration's feed
  sequence. The feed's sequence is node-local, so (b) means nothing on a second node, and a reply on a
  mailbox lands on a sender's ref no waiter can name in advance, which the prefix form covers. Rung 3.
  RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-12-03 · §6 · AC7 moved ahead of AC8, every label kept, by the brief
  2026-12-03-prompt-TOOL-dWellOiledMachine-1-reground-brief.
- rev-3 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-4 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/waits.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.

## 10. Reuse audit

The seams extended are the one ref writer `write_gov_ref` and its commit builder `build_gov_commit`
(TOOL-dPlacedRequest-11 S1, S2), whose compare-and-swap is what makes a raise happen once; the change
feed's `add_feed_sightings` (TOOL-dPlacedRequest-13 S4) and the observer deadline
`check_deadline_passed` (TOOL-dPlacedRequest-17 S4), which KICK-dKeptSession-24's `check_mail_deadline`
already calls, so this is its second caller and adds no clock; the cadence lease (TOOL-dPlacedRequest-1
S1, -18 S1); and TOOL-dWellOiledMachine-48's `raise_owner_item`. The probe `python
tools/codebase-map/reuse_lookup.py "wait for a record to arrive and sweep waits past their deadline"`
ranked `records`, `read_records` and `write_record` by the stem `record` only; none holds a wait or a
deadline, so no existing seam fits the record or the sweep. Scout D's row cites `RESUME_SCHEDULE_*` at
`unattended.sh:453-454,1204-1215`, which holds at this base.

Recall terms used: `python tools/memory-recall/query.py "how does a held run wake when the record it
waits on arrives, and what happens past its deadline" --terms "wait deadline sweep wake event record
change feed cadence lease owner request raise once"`
