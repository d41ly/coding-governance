# TOOL-dWellOiledMachine-65 — the stall journal line carries the limit's reset, and the limit hold reads it there

**Status:** CLOSED · rev-5 · 2026-12-15 · node a · Tier-2 · base 0689e7fa · streams tooling · order 54 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-65-deviation-651.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-65-deviation-651.md) | deviation | — |
| [2026-10-27-build-TOOL-dWellOiledMachine-65-deviation-652.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-65-deviation-652.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-65-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-65-acceptance-ledger.md) | journal | — |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-79 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of this build, round 1
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md`),
finding 3, item H2, at HIGH. TOOL-dWellOiledMachine-34 S7 replaces the stall sidecar
`<git-dir>/unattended/stall.<slug>.log` with a journal line holding only `session`, `slug` and
`error`, and its reader list leaves out `tools/runtime/supervise.py`, whose limit hold
(TOOL-dWellOiledMachine-6 S9) reads that sidecar for a session limit and its reset time. From unit 34
on the limit hold, the hold-ceiling hand-over that rests on it (TOOL-dWellOiledMachine-47) and the plan
reading at a limit (TOOL-dWellOiledMachine-53 S8) stop firing. This unit puts the reset on the journal
line and points every reader of the retired sidecar at the journal.

## 2. Scope (IN)

- **S1** — The line carries the reset. `tools/unattended/stall-recorder.js`, which
  TOOL-dWellOiledMachine-28 moves into `tools/runtime/` only later, at order 61, writes
  `journal.py write stall session=<id> slug=<slug> error=<class> reset=<utc|none>`. The value comes
  from `extractResetUtc(data)`, exported beside `extractErrorClass`: the payload field
  TOOL-dWellOiledMachine-6 S9's sidecar parser in `supervise.py` reads for the reset, moved into the
  recorder so one parser of the payload exists, rendered as a UTC instant in ISO 8601 basic form with a trailing `Z` (as `2026-10-27T09:00:00Z`), and
  `none` when the payload carries no reset. Observed by AC1.
- **S2** — The limit hold re-pointed. `supervise.py`'s limit hold reads the slug's last stall through
  `journal.py read --class stall --key slug=<slug> --last 1` (TOOL-dWellOiledMachine-34 S7) and takes
  `error` and `reset` from it; its sidecar parser is deleted. The plan reading at a limit
  (TOOL-dWellOiledMachine-53 S8), called from that hold, receives the same `reset`. Observed by AC2.
  **Readers:** by name: READER NOT IN TREE — the supervisor (TOOL-dWellOiledMachine-6 S9, the sidecar path
  and its parser) and the limits fixture (TOOL-dWellOiledMachine-47 S10, whose stub writes the sidecar
  line) are unbuilt at HEAD, each re-pointed in this unit. by value: `supervise.py`'s hold, which
  decides on `error` and `reset`, re-pointed above; TOOL-dWellOiledMachine-53 S8's
  `write_plan_reading`, which receives the reset from that hold.
- **S3** — The limits fixture's stub re-pointed. `tools/runtime/limits_fixture.py`'s stub `claude`
  plants a limit by running `stall-recorder.js` on a StopFailure payload, never by writing a sidecar
  line, so the fixture exercises the recorder and the hold together. Observed by AC3.
- **S4** — No reader of the sidecar is left: `git grep -n "stall\.<slug>\.log\|'stall', l.slug\|deriveSidecarPath(.*'stall'"`
  over `tools/` prints nothing outside a retirement note. Observed by AC4.

## 3. Non-goals (OUT)

- No change to the hold's semantics, its ceiling or the hand-over: TOOL-dWellOiledMachine-6 S9 and
  TOOL-dWellOiledMachine-47 stand.
- No new journal class: `stall` is already in `JOURNAL_CLASSES`.
- No measurement of the StopFailure payload: S1 moves the parser unit 6 built, it does not choose a
  field.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-34` — S7's journal write from `stall-recorder.js` and the `journal.py read` verb this unit's hold reads; without them there is no line to carry the reset
- **consumes-from** `TOOL-dWellOiledMachine-6` — `supervise.py`'s limit hold and its sidecar parser, which this unit re-points and moves
- **consumes-from** `TOOL-dWellOiledMachine-47` — `limits_fixture.py`, whose stub this unit re-points
- **hands-off** `TOOL-dWellOiledMachine-81` — `extractResetUtc` and the stall line's `reset`, which that unit reads from the transcript's measured limit record (finding 16)
- **hands-off** `TOOL-dWellOiledMachine-90` — the stall line's format, the hold's line filter and `reset=none` rule, and the retired-sidecar grep (findings 8, 12, 33, 53, 54, 55)
- **hands-off** `TOOL-dWellOiledMachine-94` — AC2's and AC3's limit plants, which the batch re-points to a dated transcript (finding 18)

## 4. Design

### Evidence

- The recorder writes the whole payload into the sidecar line,
  `` `${renderUtc()} ${sessionId} ${cls} ${JSON.stringify(data)}` `` (`tools/unattended/stall-recorder.js:74`),
  which is where any reset the payload carries lives today.
- TOOL-dWellOiledMachine-6 S9 reads that sidecar for "a session limit with a reset time"
  (`spec-6.md:104-108`); TOOL-dWellOiledMachine-53 S8 (`spec-53.md:87-90`) and the fixture of
  TOOL-dWellOiledMachine-47 S10 (`spec-47.md:91-96`) rest on it.
- TOOL-dWellOiledMachine-34 S7's readers name `stall-recorder.js`, the README and `unattended.sh`, and
  no `supervise.py` (`spec-34.md:73-81`).

### Files touched (estimate)

- `tools/unattended/stall-recorder.js`
- `tools/runtime/supervise.py`
- `tools/runtime/limits_fixture.py`

### Alternatives rejected

- **The journal line carrying the whole payload.** A JSON value breaks the grammar's one-token
  `key=value` fields and would carry the prompt-adjacent text the sidecar never needed to publish.

## 5. Production-readiness checklist

- security — the line carries a class and an instant, never payload text.
- perf / scale — one journal read per beat that finds a stall, bounded by `--last 1`.
- error / empty / loading states — `reset=none` with a limit class makes the hold wait for the next
  stall line rather than invent an instant, as the sidecar parser did on a payload with no reset.
- observability — the `limit-hold` journal line names the reset it holds to.
- risks — a payload field renamed by the harness reads `reset=none` everywhere at once, which AC1's
  planted payload pins to today's field.
- testing — AC1 to AC4 and the arms in §7.
- migration — none: the sidecar is already retired by TOOL-dWellOiledMachine-34.
- user docs — none: no verb or key a user types changes.

## 6. Acceptance criteria

- **AC1** — When `node stall-recorder.js` gets a planted StopFailure limit payload
  with its reset an hour ahead, `journal.py read --class stall
  --last 1` prints one line carrying `reset=` that instant; on a payload with no reset it carries
  `reset=none`.
  Red when: the reset is dropped from the line.
- **AC2** — When `python supervise.py --fixture --plant limit` plants the stall through
  `stall-recorder.js` with a reset an hour ahead, the beat journals `limit-hold` naming that reset and
  launches nothing.
  Red when: the hold reads no stall, as a hold still parsing the retired sidecar does.
- **AC3** — When `python limits_fixture.py --case hold-ceiling` runs, its stub plants the limit through
  `stall-recorder.js`, and the fixture still reaches the hand-over line `hand-over — fx`.
  Red when: the fixture plants a sidecar line the supervisor no longer reads.
- **AC4** — When `git grep -n "deriveSidecarPath(repo.gitDir, 'stall'" -- tools` runs after the unit,
  it prints nothing.
  Red when: a reader of the retired sidecar remains.

## 7. Gates

`unattended kit gate` · `memory hygiene` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `runtime selftest` · `runtime points registry`

The unattended kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/runtime/supervise.py · covers AC2 · the limit plant staged against a hold still reading the sidecar · none
New arm: tools/runtime/limits_fixture.py · covers AC3 · the hold-ceiling case staged with a stub that writes the retired sidecar · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit round 1, finding 3 (H2).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-81, TOOL-dWellOiledMachine-90.
- rev-3 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-2
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-94.
- rev-4 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-5 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/supervise.py` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.

## 10. Reuse audit

The seam extended is TOOL-dWellOiledMachine-34 S7's journal write and its `journal.py read` verb, with
the payload parser TOOL-dWellOiledMachine-6 S9 builds moved beside `extractErrorClass`
(`tools/unattended/stall-recorder.js:49`) rather than copied. The probe
`python tools/codebase-map/reuse_lookup.py "record a session limit stall with its reset time"`
ranked `records`, `extract_records`, `extract_session` and `read_records` by name stem, none a stall
or payload reader; the only reset reader at this base is runlog's transcript quota reading
(`tools/runlog/extract.py:653`), which reads a transcript, not a hook payload, so no existing seam
fits the payload read beyond unit 6's parser.

Recall terms used: `python tools/memory-recall/query.py "where does the supervisor read a session
limit reset time from a stall" --terms "stall recorder sidecar limit hold reset time journal line
supervisor StopFailure payload"`
