# TOOL-dWellOiledMachine-81 — the stall line's reset read from the transcript's measured limit record, never from an unmeasured payload field

**Status:** CLOSED · rev-6 · 2026-12-16 · node a · Tier-2 · base 0689e7fa · streams tooling · order 55 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-81-deviation-811.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-81-deviation-811.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-81-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-81-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-81-deviation-1581.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-81-deviation-1581.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-81-1-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-1-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-81-2-spec-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-2-spec-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-81-3-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-3-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-81-5-spec-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-5-spec-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-81-journal-key-brief.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-journal-key-brief.md) | journal | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-81-transcript-plant-brief.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-81-transcript-plant-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-90 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of the round-1 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md`),
finding 16, item H2, at HIGH. TOOL-dWellOiledMachine-65 S1 has `extractResetUtc(data)` read "the payload
field TOOL-dWellOiledMachine-6 S9's sidecar parser reads for the reset", but 6 S9 names no field, the
`StopFailure` payload was never measured (`tools/unattended/stall-recorder.js@344024e0:30-33`, even
`error` is UNVERIFIED), and 65's §3 forbids measuring it. A builder must invent the field, 65 AC1's
hand-made payload is green by construction, and a real limit yields `reset=none`, so the hold never
fires. This unit rests the reset on a source this tree has measured: the session transcript's
API-error record, whose `quotaLimits.resetsAt` runlog already reads
(`tools/runlog/extract.py#_scan_assistant`). It also puts
back the measurement 65 dropped, by recording which top-level keys the payload carried.

## 2. Scope (IN)

- **S1** — The reset from the transcript. `extractResetUtc(data)` in
  `tools/unattended/stall-recorder.js` reads the file `data.transcript_path` names, at most its last
  262144 bytes, and takes the LAST JSON line carrying `isApiErrorMessage: true` and a `quotaLimits`
  object whose `status` is `rejected`. Its `resetsAt`, an integer of epoch seconds, is rendered in
  extended ISO 8601 form with seconds and a trailing `Z` (as `2026-10-27T09:00:00Z`), the form `renderUtc` and the journal write. No
  `transcript_path`, an unreadable transcript, no such record, or a `resetsAt` that is not a positive
  integer gives `none`. The reading is runlog's (`tools/runlog/extract.py#_scan_assistant`): the
  same record, the same three keys. Observed by AC1, AC2.
- **S2** — The payload's shape recorded. The stall line gains
  `payload_keys=<the payload's top-level keys, sorted, comma-joined>`, each key kept only when it
  matches `[A-Za-z0-9_]+`, so the first real stall measures what `StopFailure` hands over without
  publishing any value. The line key `payload_keys` obeys the runtime journal's key grammar
  (`tools/runtime/journal.py#_KEY_RE`, no hyphen), which every journal reader shares and which
  `write_journal_line` enforces by refusing any other key. Observed by AC3.
- **S3** — The measured record pinned as a fixture. `tools/runtime/fixtures/stall/limit-transcript.jsonl`
  holds three lines: a user line, an assistant line, and one API-error line whose `quotaLimits` carries
  exactly the key set measured on node a (§4), its values replaced by fixture values and its
  `resetsAt` set to `1789000000`. The fixture is named in the project-owned `[[files]]` list of
  `tools/runtime/kit.toml`, as every fixture under `tools/runtime/fixtures/` is, since the runtime
  self-test asserts that list equals the files there. Observed by AC1.
  **Readers:** by name: READER NOT IN TREE — the stall fixture file is created by this item. by value: NO VALUE READERS — its values are fixture values no product code reads.
- **S4** — The reader stays one. `supervise.py`'s hold (65 S2) reads `reset` from the line unchanged;
  no Python reader of the transcript is added, and `extractResetUtc` stays the one reader of the
  reset. S5's fixture helper writes a transcript and reads none. Observed by AC4.
- **S5** — The fixture plant moves to a transcript. `tools/runtime/supervise.py#run_stall_recorder`
  keeps its signature `(repo, session, resets_at, limit="five_hour")`, and both callers stay as they
  are: `tools/runtime/supervise.py#run_plant_limit` (a reset an hour ahead) and the stub `claude` in
  `tools/runtime/limits_fixture.py` (a weekly reset a week ahead). It writes one JSON line to
  `limit-transcript.jsonl` in the repo's common git dir, resolved by
  `tools/runtime/supervise.py#resolve_common_dir`, so the file is never tracked and no fixture commit
  carries it. That line is the API-error record in the shape S3's API-error line carries:
  `isApiErrorMessage: true` and a `quotaLimits` object holding S3's key set, its `rateLimitType` at
  `limit` and its `resetsAt` at `int(resets_at)`. The payload names that file as `transcript_path`
  and no longer carries `quotaLimits`, so the recorder reads the planted reset through S1 alone.
  The docstring of `tools/runtime/limits_fixture.py` names the transcript in place of the payload
  field. Observed by AC4, AC5.
  **Readers:** by name: `tools/unattended/stall-recorder.js`, whose `extractResetUtc` is the one
  reader of the payload's `quotaLimits` and which S1 moves to the transcript. by value: NO VALUE READERS — the dropped
  object carried fixture values, and the reset they planted is read from the transcript by S1.

## 3. Non-goals (OUT)

- No change to the hold, its ceiling or the hand-over: 65 S2, TOOL-dWellOiledMachine-6 S9 and
  TOOL-dWellOiledMachine-47 stand.
- No measurement of `StopFailure` values: S2 records key names only.
- The text corrections of spec 65 itself, the "basic form" label and its §3 and §5 lines, are findings
  12, 33 and 53, carried by the minors batch TOOL-dWellOiledMachine-90.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-65` — `extractResetUtc`, the stall line's `reset` field and the hold that reads it, which this unit grounds on the transcript's measured record
- **hands-off** `TOOL-dWellOiledMachine-91` — `extractResetUtc` and the stall fixture, which that unit bounds by session, record age and reset (finding 17)
- **hands-off** `TOOL-dWellOiledMachine-94` — S1's sentence, §10's seam, AC3's payload and the symbol render (findings 15, 24, 30, 31)

## 4. Design

### Evidence

- `quotaLimits` on an API-error transcript record, MEASURED 2026-10-27 on node a, read only, over
  `~/.claude/projects/**/*.jsonl`: 145 files carry it, and of the first 384 occurrences 361 read
  `{"status":"rejected","resetsAt":<10 digits>,"unifiedRateLimitFallbackAvailable":false,"rateLimitType":"five_hour","overageStatus":"rejected","overageDisabledReason":"org_level_disabled","isUsingOverage":false}`
  and 23 the same with `seven_day`. PINNED; re-derive with
  `grep -rhoE '"quotaLimits":\{[^}]*\}' --include=*.jsonl ~/.claude/projects`.
- The research record of this chain measured the same field: 650 occurrences in 208 files, every one
  `rejected` (`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-cloud-platform.md:34`).
- runlog reads `quotaLimits.status`, `rateLimitType` and `resetsAt` from that record
  (`tools/runlog/extract.py#_scan_assistant`).
- `transcript_path` is read from a `Stop` payload by `tools/hooks/format-guard.js#checkStop`; on
  `StopFailure` it is UNVERIFIED, which S2's key list measures at the first real stall, and its
  absence gives `none` (S1), never a guessed instant.
- `stall-recorder.js` exports `extractResetUtc` and runs `main` only as the main module
  (`tools/unattended/stall-recorder.js@344024e0:122-123`), so `extractResetUtc` is testable by
  `require`.
- Two fixture paths plant a limit through the payload today. `tools/runtime/supervise.py#run_stall_recorder`
  builds a `StopFailure` payload carrying `quotaLimits.resetsAt` and no `transcript_path`, and both
  `tools/runtime/supervise.py#run_plant_limit` and the stub `claude` in
  `tools/runtime/limits_fixture.py` call it. Once S1 lands, both would read `reset=none` and the limit
  hold would never fire, which S5 answers.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `payload_keys` | stall journal line key | none |
| `tools/runtime/fixtures/stall/limit-transcript.jsonl` | fixture | none |

### Files touched (estimate)

- `tools/unattended/stall-recorder.js`: S1, S2
- `tools/runtime/fixtures/stall/limit-transcript.jsonl`: S3
- `tools/unattended/stall-recorder.test.sh`: the arm in §7
- `tools/runtime/supervise.py`: S5, `run_stall_recorder` alone
- `tools/runtime/limits_fixture.py`: S5, its module docstring alone
- `tools/runtime/kit.toml`: S3, the fixture's row in the project-owned `[[files]]` list alone

### Alternatives rejected

- **A capability row naming the payload's reset field, refusing while unmeasured.** A session limit
  cannot be staged on demand, so the row would stay unmeasured and the hold would never fire; the
  transcript record is already measured.
- **The hold reading the transcript in Python through runlog's extractor.** The runtime kit would
  import the runlog kit across a copy-install boundary, and the hold would need the act session's
  transcript path, which the recorder is handed directly.
- **One fixed fixture transcript for both plants.** The two plants set different resets relative to
  the clock, an hour and a week ahead, so one committed file cannot serve them; S5 writes each
  plant's transcript at run time.

## 5. Production-readiness checklist

- security — the line carries an instant and key names, never payload or transcript text.
- perf / scale — one bounded read of 256 KiB per stall, on an event that fires once per refused turn.
- error / empty / loading states — every missing input gives `reset=none`, which 65's hold already
  handles.
- observability — `payload_keys` shows what the harness handed over.
- risks — a harness that renames `quotaLimits` reads `none` everywhere at once; runlog's limit reading
  breaks at the same moment, so the drift is visible in two places.
- testing — AC1 to AC5 and the arm in §7.
- migration — none: the line gains a key, and readers of `key=value` fields ignore one they do not
  read.
- user docs — none: no verb or key a user types changes.

## 6. Acceptance criteria

- **AC1** — When `node -e "console.log(require('./stall-recorder.js').extractResetUtc({transcript_path: '<root>/tools/runtime/fixtures/stall/limit-transcript.jsonl'}))"`
  runs, it prints `2026-09-10T00:26:40Z`, the extended form of `1789000000`.
  Red when: the reset is read from a payload field the fixture does not carry, and `none` prints.
- **AC2** — When the same call names a transcript holding no API-error line, or no `transcript_path`,
  it prints `none`.
  Red when: an instant is invented for a payload with no limit record.
- **AC3** — When the recorder runs on a bound fixture session's payload carrying keys `session_id`,
  `transcript_path`, `error` and `bad-key`, `journal.py read --class stall --last 1` prints
  `payload_keys=error,session_id,transcript_path`.
  Red when: the key list is missing, or carries a key outside `[A-Za-z0-9_]+`.
- **AC4** — When `git grep -n "resetsAt" -- tools/runtime tools/unattended` runs, it names three
  files only: `tools/unattended/stall-recorder.js` as the one reader,
  `tools/runtime/supervise.py` inside `run_stall_recorder` as the one writer, and S3's fixture
  transcript.
  Red when: a second reader of the reset appears, or `tools/runtime/limits_fixture.py` still spells
  the payload field.
- **AC5** — When `python tools/runtime/supervise.py --fixture --plant limit` runs, it prints
  `supervise: ok · limit · AC4 limit: the recorder journals one stall line carrying the reset`, the
  `stall` line's `reset=` being the instant `run_plant_limit` planted an hour ahead, and ends
  `supervise: PASS — 0 failed`.
  Red when: the plant still hands the reset in the payload's `quotaLimits`, and the stall line reads
  `reset=none`.

## 7. Gates

`unattended kit gate` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `runtime selftest` · `runtime points registry`

The unattended kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/unattended/stall-recorder.test.sh · covers AC1 AC2 AC3 · the fixture transcript read by a recorder taking the reset from a payload field, and a payload key outside the key grammar · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-1 promotions, finding
  16 (H2).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-2
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-91, TOOL-dWellOiledMachine-94.
- rev-3 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-4 · 2026-12-14 · §7 · names the runtime points registry leg that §4's `tools/runtime/fixtures/stall/limit-transcript.jsonl` trips, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-4-legs-brief.
- rev-5 · 2026-12-16 · §2 S4, S5 · §4 · §6 AC4, AC5 · the builder handed the unit back unbuilt at
  `7e5060d3b`: S1 would leave both fixture limit plants reading `reset=none`, and AC4 was red at
  HEAD. Fork resolved by the main loop under the build method's M3, at the lowest rung that keeps the
  callers as they are: `run_stall_recorder` writes the transcript and names it as `transcript_path`,
  so the recorder keeps one reader of the reset and the fixture helper is its one writer. Stale
  citations moved to `path#symbol` or blob-pinned lines. By the brief
  2026-12-16-prompt-TOOL-dWellOiledMachine-81-transcript-plant-brief.
- rev-6 · 2026-12-16 · §2 S2, S3 · §4 · §5 · §6 AC3 · the builder handed the unit back unbuilt at
  `8cdecdcc5`: the key `payload-keys` is outside the journal's key grammar, so `write_journal_line`
  refused every stall line, and §4 Files touched omitted the runtime kit descriptor S3's fixture needs
  a row in. Forks resolved by the main loop under the build method's M3: the key is spelled
  `payload_keys` and the grammar stands; the fixture gets its row in the runtime kit descriptor. By the
  brief 2026-12-16-prompt-TOOL-dWellOiledMachine-81-journal-key-brief.

## 10. Reuse audit

The seam reused is runlog's reading of the transcript's limit record
(`tools/runlog/extract.py#_scan_assistant`): the same record and keys, read in the recorder's language because
the recorder is the one place handed the transcript path. The probe
`python tools/codebase-map/reuse_lookup.py "read the session limit reset time from the transcript"`
ranked `read`, `read_text`, `read_conf` and `read_journal` by name stem, none a limit reader; the
recall query below ranked TOOL-dWellOiledMachine-65 first, the unit this one grounds.

Recall terms used: `python tools/memory-recall/query.py "where is the session limit reset time
measured" --terms "quotaLimits resetsAt rateLimitType rejected transcript StopFailure stall recorder
limit hold reset"`
