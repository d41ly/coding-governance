# TOOL-dWellOiledMachine-67 — launch_act branches on the measured values of `preset-session-id`, and `start-event` becomes a measured row

**Status:** INPROGRESS · rev-4 · 2026-12-06 · node a · Tier-2 · base 0689e7fa · streams tooling · order 16 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 |
| [2026-10-27-build-TOOL-dWellOiledMachine-67-deviation-671.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-67-deviation-671.md) | deviation | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-67-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-67-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-67-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-67-2-spec-writer.md) | log | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-79 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of this build, round 1
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md`),
finding 6, item H4, at HIGH. TOOL-dWellOiledMachine-32 S3 branches `launch_act` on
`preset-session-id` reading `true` or `false`, but TOOL-dWellOiledMachine-36 S2 measures that row as
`yes`, `returned` or `no`, and an unseeded row reads `unmeasured`; S3 also reads a `start-event` row
no unit names in `CAPABILITY_NAMES` or measures. On the shipped tables `launch_act` matches neither
branch, so whether a launch presets `--session-id` is undefined while the fixture, planting `true`
and `false`, passes. This unit spells the branch in the measured values, makes `start-event` a
measured row, and proves the launch through the shipped table.

## 2. Scope (IN)

- **S1** — The branch, in `launch_act` (`tools/runtime/launch.py#launch_act`), on the row
  `read_capability("claude-code", "preset-session-id")` returns (`tools/runtime/harness.py#read_capability`,
  TOOL-dWellOiledMachine-14 S3), the newest measured row since a launch knows no binary version, read by
  its `value`: `yes` generates the version-4 UUID and passes `--session-id <uuid>`, as 32 S3's preset
  half; `returned` reads the stream for the `start-event` row, as 32 S3's read half; `no`, a None row
  (`unmeasured` or absent, since `read_capability` reads an `unmeasured` row as absent) or any other
  value refuses the launch. The refusal raises `LaunchRefused` (`tools/runtime/launch.py#LaunchRefused`),
  the launcher's one refusal, its message `launch — refused · preset-session-id <value> · the act's
  session cannot be known`, since a pending record no reader can fill blocks every commit bound to the
  act (32 S4). A `returned` row whose `start-event` row reads None refuses the same way, naming
  `start-event`. `harness.py` imports `launch` when it loads, so `launch_act` imports `harness` inside
  its body. Observed by AC1, AC2.
- **S2** — The `start-event` row. `CAPABILITY_NAMES` (`tools/runtime/harness.py#CAPABILITY_NAMES`, 14 S1),
  the closed tuple a unit measuring a new capability adds its name to, gains `start-event`, whose value
  is `<type>:<field>`: the JSON object `type` of the stream line that carries the harness session id,
  and the field that carries it. Both shipped tables seed it with a `value = "unmeasured"` row, as they
  seed `preset-session-id` (14 S2); `check_capability_rows`
  (`tools/runtime/harness.py#check_capability_rows`) refuses a row whose name the tuple lacks, so the
  name lands with the rows. Observed by AC3.
- **S3** — The measurement. `derive_conformance_rows` (`tools/runtime/conformance.py#derive_conformance_rows`,
  TOOL-dWellOiledMachine-36 S3) derives `start-event` from the record's `main` case through
  `read_stream_ids` (`tools/runtime/conformance.py#read_stream_ids`), the one scan of the start event,
  which matches a `system` `init` record's `session_id` or a `thread.started` event's `thread_id`. It
  returns the matched type and field beside the id, its one caller in the `preset-session-id` derivation
  reads the id as before, and the row reads `system:session_id`, `thread.started:thread_id`, or
  `unmeasured` where the case is absent or no line matches. `run --write` lands it beside
  `preset-session-id` through `write_capability_rows` (`tools/runtime/harness.py#write_capability_rows`,
  36 S4), replacing its `unmeasured` row. Observed by AC3.
- **S4** — The fixture's tables re-spelled. `python act.py --fixture` plants `preset-session-id = "yes"`
  in its claude-shaped table and `"returned"` with a `start-event` row in its codex-shaped table, never
  `true` or `false`, and gains `--case shipped-table`, which runs `launch_act` against the shipped
  `tools/runtime/harnesses/claude-code.toml` and prints which branch it took. Observed by AC1, AC2.
- **S5** — The page. `help/runtime.md`'s conformance rows table gains the `start-event` row, and its
  "What a launch is granted" section names the refusal S1 prints. Observed by AC4.

## 3. Non-goals (OUT)

- No new measurement of `preset-session-id`: TOOL-dWellOiledMachine-36 measures it.
- No change to the act record, its `session: pending` or `check_act_ready`.
- No harness other than `claude-code` launched: `launch_act`'s refusal of a harness outside
  `HARNESSES` (`tools/runtime/launch.py#HARNESSES`) stands.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-32` — `launch_act`'s session-id branch and `act.py`'s fixture, which this unit re-spells
- **consumes-from** `TOOL-dWellOiledMachine-36` — `tools/runtime/conformance.py#derive_conformance_rows` and `tools/runtime/conformance.py#read_stream_ids`, the derivation of `preset-session-id` this unit's branch reads and which gains the `start-event` row
- **consumes-from** `TOOL-dWellOiledMachine-14` — `tools/runtime/harness.py#CAPABILITY_NAMES`, `tools/runtime/harness.py#read_capability` and the seeded tables `start-event` joins
- **hands-off** `TOOL-dWellOiledMachine-90` — the `returned` branch, which takes 32 S5's start-event timeout, and the replay argument spelled as a path (findings 7, 56)

## 4. Design

### Evidence

- 32 S3 branches on `true` and `false` (spec 32 §2 S3), and its fixture plants both (spec 32 §6, the
  fixture paragraph). Unit 32 is unbuilt: `tools/runtime/act.py` is not in the tree at this base.
- Unit 36 built `preset-session-id` as `yes`, `returned`, `no` or `unmeasured`
  (`tools/runtime/conformance.py#derive_conformance_rows`), and `check_act_rows`
  (`tools/runtime/conformance.py#check_act_rows`) passes any value but `no` and `unmeasured`.
  `read_capability` returns a row, not a value, and reads an `unmeasured` row as None.
- Both shipped tables hold `preset-session-id` as `value = "unmeasured"` at this base, so
  `python tools/runtime/harness.py capability claude-code preset-session-id` prints `unmeasured`, exit 1,
  and AC1's shipped-table case refuses until a live conformance run writes the row.
- `start-event` is no member of `CAPABILITY_NAMES` (25 names at this base, DERIVED by reading the
  tuple), and no recorded stream under `tools/runtime/fixtures/` carries a `system` `init` or a
  `thread.started` line (DERIVED: `grep -c` over each `stream.jsonl` prints 0), so the shipped replay
  record derives `start-event` as `unmeasured` and AC3 plants the line.
- `launch_act` refuses by raising `LaunchRefused` with a `launch — refused · …` message, as its harness
  and spawn-backend refusals do (`tools/runtime/launch.py#build_refusal`).

### The branch

| `preset-session-id` | `start-event` | `launch_act` |
|---|---|---|
| `yes` | any | presets `--session-id <uuid>` |
| `returned` | a `<type>:<field>` value | reads the id from the stream |
| `returned` | None | refuses, naming `start-event` |
| `no`, None, other | any | refuses, naming `preset-session-id` |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `start-event` | capability name | none |
| `shipped-table` | `act.py --fixture` case | none |

### Files touched (estimate)

- `tools/runtime/launch.py`: S1 in `launch_act`
- `tools/runtime/harness.py`: S2's name in `CAPABILITY_NAMES`
- `tools/runtime/conformance.py`: S3 in `read_stream_ids` and `derive_conformance_rows`
- `tools/runtime/harnesses/claude-code.toml`, `tools/runtime/harnesses/codex.toml`: S2's seeded rows
- `tools/runtime/act.py`: S4, created by TOOL-dWellOiledMachine-32
- `tools/runtime/selftest.py`: the AC3 arm in §7
- `help/runtime.md`: S5
- `memory/map/generated/symbols.json`: re-rendered at the close where S4's case adds a function
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dWellOiledMachine/README.md`: moved by
  closing this spec

### Alternatives rejected

- **Reading `no` or `unmeasured` as "read the stream anyway".** A harness that returns no id would
  leave the act `pending` forever and refuse every commit bound to it later, where a refusal at launch
  names the cause once.
- **A second stream scan for `start-event`.** `read_stream_ids` already recognises the start event, and
  two scans could disagree on which line it is.

## 5. Production-readiness checklist

- security — deny by default: an unmeasured capability refuses the launch rather than guessing.
- perf / scale — none.
- error / empty / loading states — S1's refusal line names the row and its value.
- observability — `--case shipped-table` prints the branch the shipped table selects.
- risks — a node whose table was never measured launches no act until TOOL-dWellOiledMachine-36's live
  run writes the rows; that is the measured-facts rule of 14 S2.
- testing — AC1 to AC4 and the arms in §7.
- migration — none: the rows are added `unmeasured`.
- user docs — `help/runtime.md` (S5).

## 6. Acceptance criteria

- **AC1** — When `python act.py --fixture --case shipped-table` runs, it prints
  `launch — branch preset`, `launch — branch returned` or `launch — refused · preset-session-id`,
  naming the value the shipped claude-code table holds, and never a fourth outcome.
  Red when: the shipped value selects neither branch and the launch proceeds undefined, as 32 S3's
  `true`/`false` compare does on a `yes` row.
- **AC2** — When `python act.py --fixture` runs its claude-shaped case with `yes`, its codex-shaped
  case with `returned` and a `start-event` row, and a planted `unmeasured`, the first argv carries
  `--session-id`, the second writes the stub's start-event id into the act record, and the third
  prints `launch — refused · preset-session-id unmeasured`.
  Red when: an unmeasured row launches.
- **AC3** — When `python tools/runtime/conformance.py run --replay <copy>` runs over a scratch copy of
  the record directory holding `tools/runtime/fixtures/conformance/claude-code-2.1.332/record.toml`, its
  stream `tools/runtime/fixtures/conformance/claude-code-2.1.332/main/stream.jsonl` gaining the first
  line `{"type": "system", "subtype": "init", "session_id": "s-1"}`, it prints
  `conformance — claude-code 2.1.332 · start-event · system:session_id`; over the shipped record
  directory it prints `start-event · unmeasured` and exits 0; and
  `python tools/runtime/harness.py --check` exits 0 over both tables.
  Red when: `start-event` is refused as an unknown name, or the planted line derives no value.
- **AC4** — When `grep -n "start-event" help/runtime.md` runs, it prints the rows table's line and the
  refusal's.
  Red when: the page names no `start-event` row.

## 7. Gates

`install-prefix self-test` · `check-wiring self-test` · `push-main self-test` · `settings-merge selftest` · `lexicon naming predicates` · `runtime points registry` · `spec-tokens self-test` · `chain-packet self-test` · `dead-path carriers self-test` · `python resolver (behaviour + inline parity + idiom ban)` · `run-gates gov canary` · `kit-placeholders self-test` · `foreign-prefix parity (every self-test at three prefixes)` · `leak shapes (every leftover ends within its bound)` · `run-gates canary` · `run-gates evidence` · `runtime selftest` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/runtime/act.py · covers AC1 AC2 · the shipped-table and unmeasured cases staged against a branch comparing `true` and `false` · none
New arm: tools/runtime/selftest.py · covers AC3 · the planted `system` `init` line staged against a derivation with no `start-event` row · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit round 1, finding 6 (H4).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-90.
- rev-3 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-4 · 2026-12-06 · §2 S1 to S3, S5 · §3 · §3 Edges · §4 Evidence, Files touched, Alternatives
  rejected · §5 · AC3, AC4 · §7 · §10 · aligned with the base TOOL-dWellOiledMachine-14 and -36
  built, whose edges read built: `read_capability` returns a row, read by its `value`, with no version
  since a launch knows none; `launch_act` refuses by raising `LaunchRefused`, importing `harness`
  inside its body because `harness.py` imports `launch`; S3 derives `start-event` through the built
  `read_stream_ids` scan rather than a scan of its own; AC3 names the replay record by its path,
  `claude-code-2.1.332`, and plants the start event no recorded stream carries; S5 and AC4 add
  `help/runtime.md`, whose rows table the new row joins; Files touched names the selftest arm, the
  symbol render and the close's index files; §7 is re-derived by `--legs-for` over those paths; every
  bare line citation is re-cited by section or symbol; by the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-82-alignment-brief.

## 10. Reuse audit

The seams extended are TOOL-dWellOiledMachine-36's one derivation
`tools/runtime/conformance.py#derive_conformance_rows` and its start-event scan
`tools/runtime/conformance.py#read_stream_ids`, and TOOL-dWellOiledMachine-14's
`tools/runtime/harness.py#read_capability`, the reader the branch calls; the branch stays in
`launch_act`. The probe
`python tools/codebase-map/reuse_lookup.py "choose the session id launch branch from a capability row value"`
ranked `rows`, `row`, `branches` and `extract_row` by name stem at base 0689e7fa, none a capability
reader; at this base `read_capability` is built and is the reader, so no other seam fits.

Recall terms used: `python tools/memory-recall/query.py "how does launch_act preset or read the
harness session id" --terms "preset-session-id start-event capability row launch_act conformance
fixture measured value unmeasured"`
