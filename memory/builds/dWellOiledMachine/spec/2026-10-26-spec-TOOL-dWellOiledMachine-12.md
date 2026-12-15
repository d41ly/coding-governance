# TOOL-dWellOiledMachine-12 — sessions bound on every source, a card never silently undelivered, and each compaction flushed, journaled and re-oriented

**Status:** DEFERRED · rev-6 · 2026-10-29 · node a · Tier-2 · base 0689e7fa · streams tooling · order 17 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0290@b1905801 whole
**Carries:** node:record-kind.session-binding

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-48 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 |
| [2026-10-27-build-TOOL-dWellOiledMachine-12-deviation-121.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-12-deviation-121.md) | deviation | — |
| [2026-10-27-build-TOOL-dWellOiledMachine-12-deviation-122.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-12-deviation-122.md) | deviation | — |
| [2026-10-28-build-TOOL-dWellOiledMachine-12-deviation-123.md](../build/2026-10-28-build-TOOL-dWellOiledMachine-12-deviation-123.md) | deviation | — |
| [2026-10-29-build-TOOL-dWellOiledMachine-12-deviation-124.md](../build/2026-10-29-build-TOOL-dWellOiledMachine-12-deviation-124.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-reground.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 |
| [2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md](../prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-54 |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |

<!-- /gen:spec-records -->

## 1. Goal

A session today is keyed only by its per-session card, no matcher covers `fork`, a resume missed its
card 7 times in 14 with the cause unknown, and a compaction re-injects the kickoff's card and leaves no
record (gap-orient-12, gap-orient-14, gap-orient-18, gap-rt-07). Every SessionStart source writes the
session binding (I17); the replay can no longer end with nothing delivered, and a miss is listed by
session; the compact hook re-injects the build's current card; a PreCompact hook checkpoints the work in
flight and journals the compaction with its session, build, item and trigger; the keep-list names what a
summary drops; and the card is held under the harness's re-attachment cap (night pass, point 5).

## 2. Scope (IN)

- **S1** — The record (I17), `<git-common-dir>/gov/session-bindings/<session id>.md`: a header of
  `key: value` lines `session`, `owner` (`yes`, or the act id), `build` (a slug or `none`), `act` (an act
  id or `none`), `node` (the fleet tag), `started-utc`, `after` (a session id or `none`), `source`,
  `transcript` and `bound-utc`, then any `## <name>` sections, kept byte for byte by every write that
  does not name them. `source`, `transcript` and `bound-utc` refine I17's proposed field list, which
  this unit owns. The session id is refused unless it matches `^[A-Za-z0-9][A-Za-z0-9._-]*$`, the
  card's rule (`skills/session-kickoff/manifest-check.sh:304`). Observed by AC1.
- **S2** — The one writer, `tools/runtime/session_binding.py`, with the verbs `bind` (the hook entry,
  the payload JSON on stdin), `set <sid> <key> <value>`, `put-section <sid> <name>` (the body on
  stdin), `path <sid>` and `read <sid>`. Every write holds `<sid>.lock` beside the record through
  `hold_lock(path, wait_s=2, stale_s=10)` in the new `tools/runtime/locks.py`, an exclusive create
  recording pid and start time as govkit's `take_write_lock` does (`tools/govkit/govkit.py:7409`), but
  waiting instead of refusing and breaking a lock older than `stale_s`; it replaces the record by a
  rename in its own directory, so two hooks of one SessionStart never lose each other's write.
  Observed by AC1, AC9.
- **S3** — Bound on every source. `bind` reads `session_id`, `source` and `transcript_path`; writes
  `started-utc` once and `source`, `transcript` and `bound-utc` on every call; sets `owner` and `act` to
  the act id when the launch environment carries `GOV_ACT=<act>`, else `owner: yes` and `act: none`;
  and on `resume` or `fork` sets `after` to the first `sessionId` the transcript's first line carries when
  it differs from this session's id. The pack `tools/runtime/session-binding.fragment.json` runs it on
  SessionStart with matcher `startup|resume|clear|compact|fork`, class `record`, failure `open` (I9).
  `skills/session-kickoff/orientation-replay.fragment.json` gains `fork` in its matcher, so an owner's
  forked session gets the replay; an act session (`owner` not `yes`) gets no card, its work order
  carrying every fact. Observed by AC1 and AC2.
- **S4** — The route names the build. `--card --append`, when the body it stores carries a `## route`
  with a `- build: <slug>` line, runs `session_binding.py set <sid> build <slug>`. Observed by AC5.
- **S5** — A replay that cannot end silent. `print_replay` (`manifest-check.sh:721`) and `write_card`
  (`:706`), run as a hook, never exit non-zero: an over-cap card, a session id refused by
  `read_session_id` (`:293`) or an unwritable home prints `card — not delivered · <reason>` and the
  `now —` line, exit 0, since a SessionStart hook's stdout reaches the session only on exit 0. The
  `--card --write` and `--card --replay` commands run by hand keep exit 2. Each replay and each write
  run as a hook records `delivered — <source> · <bytes> · <utc>` or `not delivered — <reason>` through
  `put-section <sid> delivery`. Observed by AC3.
- **S6** — Misses diagnosed. `python session_binding.py misses [--since <utc>]` prints one
  `card miss — <sid> · <source> · <bound-utc> · <why>` line per binding whose `source` is `resume`,
  `compact` or `fork`, `owner` is `yes`, and whose `## delivery` holds no line within 60 s of its
  `bound-utc` (`why` = `hook never ran`) or holds `not delivered` (`why` = its reason), then
  `card misses — <n>`, exit 0. Observed by AC4.
- **S7** — The build's current card at compact and resume. When the session card's `## route` names no
  build and the binding's `build` is not `none`, `print_replay` runs TOOL-dPlacedRequest-2 S6's
  `--card --lookup --build <slug>` for that build before printing, so the build card's current tail is
  what returns, never the session's startup card alone; with a route naming a build, S7 of that spec
  already runs the lookup. Observed by AC5.
- **S8** — The PreCompact flush. `python session_binding.py precompact`, run by
  `tools/runtime/precompact.fragment.json` on PreCompact (failure `open`), reads `session_id`,
  `transcript_path` and `trigger`; when the session's tree holds uncommitted changes it records
  `git stash create`'s commit under the local ref `refs/gov/checkpoints/<sid>/<n>` and as
  `checkpoint — <sha12> · <k> path(s) · <utc>` in the binding's `## checkpoint` section, touching neither
  the tree, the index nor any branch; then it writes one journal line through
  `write_journal_line compaction session=<sid> build=<slug|none> item=<item tag|none> trigger=<auto|manual>`
  (I3, TOOL-dWellOiledMachine-16). The item is the act record's `item` for an act session, else the item
  TOOL-dDeclaredLoop-7's `position.py <slug> --json` names for the binding's build, else `none`.
  Observed by AC6.
- **S9** — The keep-list. One instruction unit, `runtime.compact-keep-list`, a row of
  `tools/runtime/instructions.toml` (PLAY-dOrderedCharter-9 S1) written through
  `python tools/playbook/instructions_edit.py` (PLAY-dOrderedCharter-15 S2), rendered as the
  `# Compact instructions` section of root `CLAUDE.md` by the one renderer's entry-files scope
  (PLAY-dOrderedCharter-43). It tells the summary to keep the card's pointers, the build, the item and
  the open asks verbatim, and names the classes a summary loses: handles (SHAs, ids, `file:line`), each
  decision's condition, rejected options and open forks. Observed by AC7.
- **S10** — The card's size check. `write_card` and `--card --append` refuse a card over
  `min(CARD_CAP_BYTES, reattach)`, `reattach` the `reattach-cap-bytes` row's value in the session
  harness's capability table (I7, TOOL-dWellOiledMachine-14). This unit adds that row to
  `tools/runtime/harnesses/claude-code.toml`: `value = 20000`, `measured-on = "documented"`,
  `binary-version = "unrecorded"`, PINNED from the runtime layer's "a file returns only under about 5,000
  tokens" (layer-runtime :776) at 4 bytes a token. The refusal names the row and both numbers. A missing
  row reads `CARD_CAP_BYTES` alone and says so on the card's `cap —` line. Observed by AC8.
- **S11** — The fixture, `python tools/runtime/session_binding.py --fixture --plant <case>`: a scratch
  repository with a stub harness payload per source, a stub capability table and a stub journal writer,
  printing the case's observation, exit 0 when it holds. The leg `runtime session-binding fixtures`
  runs every case: one `[[gate_leg]]` row of `tools/runtime/kit.toml` holding every manifest key,
  `enforces = ["principle.p22"]` (§8 F5), made by `python tools/run-gates/leg_factory.py new`, whose `--write` renders
  it into `tools/gate-legs.json` (TOOL-dWitnessedBar-11 S1 to S3; TOOL-dOrderedCharter-7 S3 reds a leg
  with no `enforces`), as landed: `tools/run-gates/leg_factory.py#run_new` and `#run_write`. Observed by
  AC1 to AC10.

## 3. Non-goals (OUT)

- Moving the card into the binding and re-pointing `readCard`, `extractRouteUnits` and the card path:
  TOOL-dWellOiledMachine-38. Until it lands the card stays at `<git-common-dir>/orientation/<sid>.md`.
- Loading `memory.default-load`'s set and ending the replay with `next —`: TOOL-dWellOiledMachine-23.
- The build card's stores, lookup and resume lines: TOOL-dPlacedRequest-2 S2 to S7, called here.
- `context.on-full` and what a session does as its window fills: KICK-dKeptSession-14.
- Committing work in flight at a compaction: a commit belongs to the item's witness and the commit
  queue (TOOL-dWellOiledMachine-11, -40); S8 checkpoints and never commits.
- A subagent's own compaction: 0 of 2,708 transcripts compacted (layer-runtime `[sessions]`).
- The session node and its `after` edge: TOOL-dWellOiledMachine-35 reads S1's fields.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-16` — `write_journal_line` with the `compaction` class; without it S8 has no journal to write to
- **consumes-from** `TOOL-dWellOiledMachine-14` — the `[[capability]]` table S10 adds `reattach-cap-bytes` to and reads
- **consumes-from** `TOOL-dWellOiledMachine-10` — the hook-pack fields of `dispatch.js` entries the two new fragments carry (I9)
- **hands-off** `TOOL-dWellOiledMachine-38` — `session-bindings`: the card body and its readers moved into the binding through `put-section`
- **hands-off** `TOOL-dWellOiledMachine-23` — `session-bindings`: the binding's `owner` and `build` select the default load
- **hands-off** `TOOL-dWellOiledMachine-35` — `session-bindings`: the session node and its `after` edge read from the record
- **hands-off** `TOOL-dWellOiledMachine-58` — `session-bindings`: `check_writer_binding` compares a writer to its record
- **hands-off** `TOOL-dWellOiledMachine-7` — `session-bindings`: the spawn check reads the caller's binding
- **hands-off** `TOOL-dWellOiledMachine-11` — `hold_lock`, the one waiting file lock the commit queue serialises on, never a copy
- **hands-off** `TOOL-dWellOiledMachine-6` — `session-bindings`: the supervisor launches each act session with `GOV_ACT=<act>` so `bind` writes `owner: <act>`
- **consumes-from** external — TOOL-dPlacedRequest-2 S6 `--card --lookup`, PLAY-dOrderedCharter-9, -15 and -43 for the keep-list unit, and TOOL-dDeclaredLoop-7's `position.py`

- **hands-off** `TOOL-dWellOiledMachine-33` — `session-bindings`, the I17 record whose `owner` field S1 and S4 read
- **hands-off** `TOOL-dWellOiledMachine-4` — `session-bindings`, whose `owner` field decides whether a prompt is the owner's
- **hands-off** `TOOL-dWellOiledMachine-48` — `session-bindings`, whose `owner` and `transcript` fields `check_owner_present` reads
- **hands-off** `TOOL-dWellOiledMachine-53` — `hold_lock`, the lock every ledger write holds
- **hands-off** `TOOL-dWellOiledMachine-64` — `tools/runtime/instructions.toml`, which the moved hooks' message units join (finding 2)
- **hands-off** `TOOL-dWellOiledMachine-70` — `hold_lock`'s stale break, which that unit replaces with a rename and re-check (finding 38)
- **hands-off** `TOOL-dWellOiledMachine-73` — `session_binding.py`, the anchor that unit resolves the runtime kit by (finding 50)
- **hands-off** `TOOL-dWellOiledMachine-77` — `bind` and the binding's `owner` field, whose rule that unit narrows to sessions no machine launcher started (finding 63)
- **hands-off** `TOOL-dWellOiledMachine-79` — `session_binding.py` and its pack (findings 7, 42, 57), which the spec audit's minors batch repairs
- **hands-off** `TOOL-dWellOiledMachine-90` — card replay keyed on `owner`, which treats `machine` as `yes`, and `hold_lock`, under which the node salt is first created (findings 38, 69)
## 4. Design

### Evidence

SessionStart is wired at `.claude/settings.json:32-50`: `startup|clear` writes the card, `resume|compact`
replays it, and no entry matches `fork`. `write_card` exits 2 on an over-cap card (`manifest-check.sh:712`)
and `read_session_id` exits 2 on a missing or refused id (`:296-304`); a SessionStart hook's output
reaches the session only on exit 0, so each of these returns nothing to the session, which is one
reading of the resume misses (research-runtime-sessions :85, 7 of 14 since 2026-09-15). The cause of
those seven is not on this node (their transcripts `2588f719`, `b710e9c3` and `1799cb98` are absent
from `~/.claude/projects/C--projects-coding-governance/`), so S5 closes the failure modes the code can
produce and S6 names every later miss by session. The only size check is the byte literal
`CARD_CAP_BYTES=8192` (`:216`), not a harness figure. No PreCompact entry exists. Matching hooks run
in parallel (research-runtime-hooks :49), which is why S2 locks.

### The record

```
session: 5e1d…
owner: yes
build: dWellOiledMachine
act: none
node: a
started-utc: 2026-10-26T20:01:07Z
after: none
source: compact
transcript: C:/Users/…/5e1d….jsonl
bound-utc: 2026-10-26T22:40:51Z

## delivery
delivered — compact · 3911 · 2026-10-26T22:40:52Z

## checkpoint
checkpoint — 4be0c2a91f3d · 3 path(s) · 2026-10-26T22:40:31Z
```

`after` from the transcript's first line is UNVERIFIED for every harness version: a harness that resumes
into the same session id leaves `after: none`, which is correct, and one that writes no predecessor id
leaves it `none`, which loses the edge without inventing one.

### The keep-list text

```
# Compact instructions

Keep verbatim: the card's pointers, the build, the item in flight, the open asks.
Keep every handle as written: commit SHAs, ids, file:line citations.
Keep each decision with its condition, the options it rejected, and every open fork.
```

### Inventory

| Identifier | Kind | Where |
|---|---|---|
| `<git-common-dir>/gov/session-bindings/<sid>.md` | record home | S1 |
| `hold_lock` | python function | `tools/runtime/locks.py` |
| `session_binding.py` verbs `bind`, `set`, `put-section`, `path`, `read`, `misses`, `precompact` | CLI | `tools/runtime/session_binding.py` |
| `session-binding`, `precompact` | hook packs | `tools/runtime/*.fragment.json` |
| `refs/gov/checkpoints/<sid>/<n>` | local ref namespace, never pushed | S8 |
| `reattach-cap-bytes` | capability row | `tools/runtime/harnesses/claude-code.toml` |
| `runtime.compact-keep-list` | instruction unit | `tools/runtime/instructions.toml` |
| `GOV_ACT` | launch environment key | S3 |
| `card — not delivered`, `card miss —`, `checkpoint —` | output lines | S5, S6, S8 |
| `runtime session-binding fixtures` | gate leg | `[[gate_leg]]` row of `tools/runtime/kit.toml` |

### Files touched (estimate)

- `tools/runtime/session_binding.py` (new)
- `tools/runtime/locks.py` (new)
- `tools/runtime/session-binding.fragment.json` (new)
- `tools/runtime/precompact.fragment.json` (new)
- `tools/runtime/instructions.toml`
- `tools/runtime/harnesses/claude-code.toml`
- `tools/runtime/kit.toml`
- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `skills/session-kickoff/orientation-replay.fragment.json`
- `.claude/settings.json` (rendered by the settings merge from the fragments, never edited)
- `CLAUDE.md` (rendered by the entry-files scope, never edited)

`tools/gate-legs.json` is the factory's render of the leg's declaration (S11).

### Alternatives rejected

- **The binding written by `manifest-check.sh`.** Act sessions bind and get no card, so the binding
  cannot ride the card's hook; and the kickoff kit is the owner session's, not the runtime's.
- **A commit at PreCompact.** It would land outside the commit queue with no witness and no pass
  trailer; a stash commit under a local ref keeps the work with no history written.
- **A journal class for a card miss.** I3's classes are unit 16's; the miss lives in the record it is
  about, and `misses` reads it there.

## 5. Production-readiness checklist

- security — a node-local record keyed by a validated session id; no secret is read or written;
  checkpoint refs are never pushed.
- perf / scale — `bind` is one read and one rename; `precompact` adds one `git status` and at most one
  `git stash create`; the lock waits at most 2 s.
- error / empty / loading states — a hook that fails here fails open and never blocks a session start;
  a refused id writes nothing and the card hook says `not delivered`; an absent capability row falls
  back and says so.
- observability — the `## delivery` section per start, `card miss —` lines, and one `compaction`
  journal line per compaction.
- risks — `after` depends on the transcript's shape (§4); the keep-list's effect on a summary is
  unmeasured until TOOL-dWellOiledMachine-36's fixture runs a compaction.
- testing — the fixture plants of AC1 to AC9 and the arms in §7.
- migration — none: the record home and the packs are new; the replay's exit change applies to hook
  runs only.
- user docs — `skills/session-kickoff/SKILL.md`'s resume paragraph names the delivery line and `misses`.

## 6. Acceptance criteria

The fixture is a scratch repository, a stub payload per source, a stub capability table and a stub
`write_journal_line` that appends to a file.

- **AC1** — When `python session_binding.py --fixture --plant sources` runs `bind` once per source of
  `startup`, `resume`, `clear`, `compact` and `fork`, the record exists after the first, keeps its
  `started-utc`, and reads each source in turn; with `GOV_ACT=act-0123456789ab` set it reads
  `owner: act-0123456789ab`; a session id carrying `..` writes nothing.
  Red when: a source leaves no record, or a refused id is joined into a path.
- **AC2** — When `grep -c fork orientation-replay.fragment.json` runs it prints 1, and the binding
  fragment's matcher reads `startup|resume|clear|compact|fork`.
  Red when: a SessionStart source has no binding entry.
- **AC3** — When `python session_binding.py --fixture --plant silent-replay` replays with the stored
  card absent and a planted over-cap render, the hook run prints `card — not delivered` and a `now —`
  line and exits 0, and the binding's `## delivery` holds `not delivered`; the same command run by hand
  exits 2.
  Red when: a hook run exits non-zero, or prints nothing.
- **AC4** — When `python session_binding.py --fixture --plant miss` plants a `resume` binding with no
  delivery line and a `compact` one with a delivery 5 s after it, `misses` prints exactly one
  `card miss —` line naming the first with `hook never ran`, then `card misses — 1`.
  Red when: the delivered compaction is listed, or the miss is not.
- **AC5** — When `python session_binding.py --fixture --plant compact-card` appends a route naming
  `fx`, advances `fx`'s build card ref, then replays with source `compact`, the binding reads
  `build: fx` and the replay prints the advanced card's last step and a `card —` line.
  Red when: the replay prints the session's startup card without the build card.
- **AC6** — When `python session_binding.py --fixture --plant precompact` runs `precompact` with
  `trigger` `auto` over a tree with two uncommitted files, the journal stub holds one
  `compaction session=<sid> build=fx item=<tag> trigger=auto` line, `refs/gov/checkpoints/<sid>/1`
  names a commit whose tree holds both edits, and `git status --porcelain` is unchanged.
  Red when: no line is journaled, or the tree, index or branch moves.
- **AC7** — When `grep -n -A4 "# Compact instructions" CLAUDE.md` runs over the rendered entry file, the
  section names handles, a decision's condition, rejected options and open forks.
  Red when: any of the four classes is missing.
  fixture: the renderer is PLAY-dOrderedCharter-43's; the tree holds none today.
- **AC8** — When `python session_binding.py --fixture --plant card-cap` plants `reattach-cap-bytes`
  at 4096 and a 5000-byte card body, `--card --append` exits 2 naming `reattach-cap-bytes`, 4096 and
  5000, and with the row absent the card's `cap —` line names `CARD_CAP_BYTES`.
  Red when: a card over the planted cap is stored.
- **AC9** — When `python session_binding.py --fixture --plant race` runs `bind` and
  `put-section <sid> delivery` in two processes started together twenty times, every run's record holds
  both writes.
  Red when: one write is lost, as a planted writer without the lock shows.
- **AC10** — When `grep -n -A16 "runtime session-binding fixtures"` runs over the runtime kit's
  `kit.toml`, it prints a `[[gate_leg]]` row whose `enforces` holds `principle.p22`; and
  `python leg_factory.py --check` exits 0 with that row declared.
  Red when: the leg is in the manifest with no declaration, or its declaration carries no `enforces`.

## 7. Gates

`manifest-check self-test` · `scratch-guard self-test` · `lexicon naming predicates` · `policy fixtures` · `check-wiring self-test` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `memory hygiene`

New arm: tools/runtime/session_binding.py · covers AC1 AC3 AC4 AC5 AC6 AC8 AC9 · each plant staged against a writer with the lock, the exit-0 hook path and the checkpoint removed in turn · none
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC3 AC8 · a hook-run replay over an over-cap render, staged by the base `write_card`, which exits 2 · none
New arm: tools/check-wiring.test.sh · covers AC2 · the merged settings carry a SessionStart entry matching `fork`, staged by the base fragments · none

## 8. Open questions

- **F1 — What does the PreCompact hook flush?** (a) A checkpoint: `git stash create` under a local ref,
  recorded in the binding; (b) a commit on the branch; (c) nothing but the journal line. (b) commits
  outside the commit queue with no witness; (c) loses the work in flight the gap names. Rung 3, the most
  capable option that writes no history. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — Where does the keep-list render?** (a) Root `CLAUDE.md`'s `# Compact instructions`; (b) a
  section of the charter reached through `@AGENTS.md`. The runtime layer measured that root `CLAUDE.md`
  returns after a compaction and left (b) unverified, and names (a) as the fallback. Rung 1, layer-runtime
  `[sessions]`. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F3 — How is a resume miss of unknown cause diagnosed and closed?** A probe was tried first: read the
  three sessions' transcripts for the replay hook's attachment and exit. Their transcripts are absent on
  this node, so no observation decides it and it is not a fact-question. Options: (a) close every silent
  exit the code has (S5) and record each later miss by session (S6), so the next one names its cause;
  (b) wait for a measured miss before changing the hook. (b) leaves the HIGH gap open with no record to
  measure from. Rung 3.
  RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F4 — What cap holds the card?** (a) The smaller of `CARD_CAP_BYTES` and a `reattach-cap-bytes` row in
  the harness's capability table, its first value the documented figure; (b) `CARD_CAP_BYTES` alone.
  (b) is the byte literal the clause replaces. Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F5 — Which principle does `runtime session-binding fixtures` enforce?** No v2 `[enforcement]` row
  names `cl-dClosedLoop-0290`, so the tag cannot be read off the clause. Options: (a) `principle.p22`,
  position derived and a build's saved card picked up by any session, which a binding on every source
  and a card never silently undelivered are; (b) `principle.p27`, load within a declared budget, which
  only the card cap (S10) is. (b) covers one case of nine, (a) what the leg checks across them.
  Recommendation: (a). RESOLVED (owner, 2026-10-29): (a) `principle.p22`.

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-64, TOOL-dWellOiledMachine-70, TOOL-dWellOiledMachine-73, TOOL-dWellOiledMachine-77, TOOL-dWellOiledMachine-79.
- rev-3 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-90.
- rev-4 · 2026-10-28 · §2 S11, §4 Inventory and Files touched, §6 AC10, §8 F5 · the leg is declared
  once with `enforces` (F5, open) and the manifest rendered from it, per the parents' cross-check
  `2026-10-28-build-TOOL-dWellOiledMachine-1-parents-crosscheck`, row 41.
- rev-5 · 2026-10-29 · §2 S11 · §6 AC10 · §8 F5 · F5 resolved by the owner to (a), `principle.p22`, by the brief
  `prompts/2026-10-29-prompt-TOOL-dWellOiledMachine-1-owner-forks.md`; the tag is written into the
  leg's `[[gate_leg]]` row and AC10.
- rev-6 · 2026-12-04 · §2 S11 · the hand-edit stand-in for the leg's manifest row dropped, the leg
  factory re-cited to the landed `tools/run-gates/leg_factory.py#run_new`, by the brief
  2026-12-04-prompt-TOOL-dWellOiledMachine-1-askfold-brief and the record
  2026-12-04-build-TOOL-dWellOiledMachine-1-askfold, rows 13.

## 10. Reuse audit

The seams extended are the kickoff kit's card writer and replay (`skills/session-kickoff/manifest-check.sh`
`write_card` :706, `print_replay` :721, `read_session_id` :293, `CARD_CAP_BYTES` :216) and its replay
fragment, TOOL-dPlacedRequest-2 S6's lookup for the build card, unit 16's `write_journal_line`, and unit
14's capability table. No existing seam fits the binding record itself: `python
tools/codebase-map/reuse_lookup.py "write a session binding file at every session start source and
flush before compaction"` ranked `write`, `write_text`, `extract_session` and `write_record` by name
stem, and none writes a per-session record under the common dir or locks one. Scout B's row holds at
this base for `print_replay` :721, `write_card` :706 and `CARD_CAP_BYTES` :216, and proposed the home
`<git-common-dir>/gov/bindings/<sid>.md`; this spec spells I17's `gov/session-bindings/`, the brief's,
which keeps the act refs' `bindings` name apart.

Recall terms used: `python tools/memory-recall/query.py "what does the session start hook deliver at
resume and compaction" --terms "orientation card replay resume compact SessionStart session binding
PreCompact keep-list re-attachment cap"`
