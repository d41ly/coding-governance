# TOOL-dWellOiledMachine-67 — build_act_launch branches on the measured values of `preset-session-id`, and `start-event` becomes a measured row

**Status:** CLOSED · rev-5 · 2026-12-07 · node a · Tier-2 · base 0689e7fa · streams tooling · order 16 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-67-deviation-671.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-67-deviation-671.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-67-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-67-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-67-deviation-1566.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-67-deviation-1566.md) | deviation | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-67-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-67-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-67-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-67-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-67-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-67-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-67-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-67-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dWellOiledMachine-67-handback-brief.md](../prompts/2026-12-07-prompt-TOOL-dWellOiledMachine-67-handback-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-79 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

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

- **S1** — The branch, in `build_act_launch` (`tools/runtime/act.py#build_act_launch`), the act's
  launch that wraps `launch_act` and decides the act's session, replacing unit 32's `PRESET` map
  (`tools/runtime/act.py#PRESET`). It reads the row `read_capability(harness_name, "preset-session-id")`
  returns (`tools/runtime/harness.py#read_capability`, TOOL-dWellOiledMachine-14 S3), the newest
  measured row since a launch knows no binary version, by its `value`: `yes` generates the version-4
  UUID, passes `--session-id <uuid>` and writes that id into the pending record, as 32 S3's preset
  half; `returned`, with a `start-event` row of the form `<type>:<field>`, launches with
  `session: pending` for `run_act` (`tools/runtime/act.py#run_act`) to fill from the stream, as 32 S3's
  read half; `no`, a None row (`unmeasured` or absent, since `read_capability` reads an `unmeasured`
  row as absent, printed as `unmeasured`) or any other value refuses the launch before anything
  starts. The refusal raises `LaunchRefused` (`tools/runtime/launch.py#LaunchRefused`), the launcher's
  one refusal, as `LaunchRefused("launch — refused · preset-session-id <value> · the act's session
  cannot be known")`, since a pending record no reader can fill blocks every commit bound to the act
  (32 S4). A `returned` row whose `start-event` row reads None, or holds no `:`, refuses the same way,
  naming `start-event`. `launch_act` (`tools/runtime/launch.py#launch_act`) stays unchanged. Observed
  by AC1, AC2.
- **S2** — The `start-event` row. Its name is a member of `CAPABILITY_NAMES`
  (`tools/runtime/harness.py#CAPABILITY_NAMES`, 14 S1) since unit 32, its value `<type>:<field>`: the
  JSON object `type` of the stream line that carries the harness session id, and the field that
  carries it. What is left is the seeded row: both shipped tables,
  `tools/runtime/harnesses/claude-code.toml` and `tools/runtime/harnesses/codex.toml`, gain a
  `start-event` row with `value = "unmeasured"`, as they seed `preset-session-id` (14 S2), which
  `check_capability_rows` (`tools/runtime/harness.py#check_capability_rows`) admits since the tuple
  holds the name. Observed by AC3.
- **S3** — The measurement. `derive_conformance_rows` (`tools/runtime/conformance.py#derive_conformance_rows`,
  TOOL-dWellOiledMachine-36 S3) derives `start-event` from the record's `main` case through
  `read_stream_ids` (`tools/runtime/conformance.py#read_stream_ids`), the one scan of the start event,
  which matches a `system` `init` record's `session_id` or a `thread.started` event's `thread_id`. It
  returns the matched type and field beside the id, its one caller in the `preset-session-id` derivation
  reads the id as before, and the row reads `system:session_id`, `thread.started:thread_id`, or
  `unmeasured` where the case is absent or no line matches. `run --write` lands it beside
  `preset-session-id` through `write_capability_rows` (`tools/runtime/harness.py#write_capability_rows`,
  36 S4), replacing its `unmeasured` row. Observed by AC3.
- **S4** — The fixture's tables re-spelled. `python act.py --fixture` (`tools/runtime/act.py#run_fixture`)
  plants `preset-session-id = "yes"` in its claude-shaped table and `"returned"` with a `start-event`
  row in its codex-shaped table, never `true`, `false` or `no`, and unit 32's case that expects the
  `PRESET` map's refusal line expects S1's. It gains `--case shipped-table`, which runs
  `build_act_launch` against the shipped `tools/runtime/harnesses/claude-code.toml` and prints which
  branch it took. The fixture already labels its cases with unit 32's `AC1` to `AC6`, so this unit's
  cases print under the labels `67 AC1` and `67 AC2`, which collide with none of them. Observed by AC1,
  AC2.
- **S5** — The page. `help/runtime.md`'s conformance rows table gains the `start-event` row, and its
  "What a launch is granted" section names the refusal S1 prints. Observed by AC4.

## 3. Non-goals (OUT)

- No new measurement of `preset-session-id`: TOOL-dWellOiledMachine-36 measures it.
- No change to the act record, its `session: pending` or `check_act_ready`.
- No harness other than `claude-code` launched: `launch_act`'s refusal of a harness outside
  `HARNESSES` (`tools/runtime/launch.py#HARNESSES`) stands.
- No change to `launch_act`: it is the shared launcher of `tools/runtime/conformance.py#run_probe`,
  `tools/runtime/spike.py#run_case` and `tools/runtime/selftest.py#test_launch`, none of which launches an act.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-32` — `tools/runtime/act.py#build_act_launch`'s session-id branch and `act.py`'s fixture, which this unit re-spells
- **consumes-from** `TOOL-dWellOiledMachine-36` — `tools/runtime/conformance.py#derive_conformance_rows` and `tools/runtime/conformance.py#read_stream_ids`, the derivation of `preset-session-id` this unit's branch reads and which gains the `start-event` row
- **consumes-from** `TOOL-dWellOiledMachine-14` — `tools/runtime/harness.py#CAPABILITY_NAMES`, `tools/runtime/harness.py#read_capability` and the seeded tables `start-event` joins
- **hands-off** `TOOL-dWellOiledMachine-90` — the `returned` branch, which takes 32 S5's start-event timeout, and the replay argument spelled as a path (findings 7, 56)

## 4. Design

### Evidence

Taken at base `ebb4a9b3f`.

- Unit 32 (CLOSED, `6636914f9`) built the act's session branch in `tools/runtime/act.py#build_act_launch`,
  which wraps `tools/runtime/launch.py#launch_act`. Its `PRESET` map (`tools/runtime/act.py#PRESET`)
  reads `true` and `yes` as a preset and `false` and `no` as a stream read with a `<type>:<field>`
  `start-event` row, and refuses every other value, `returned` included, with
  `launch — refused · <harness> · no session id it can key`. Its fixture
  (`tools/runtime/act.py#run_fixture`) plants `true` and `false`, labels its cases `AC1` to `AC6`, and
  expects that refusal line on the shipped table.
- `launch_act` is the shared launcher of `tools/runtime/conformance.py#run_probe`, whose live run is the
  one path that measures `preset-session-id`, of `tools/runtime/spike.py#run_case`, and of
  `tools/runtime/selftest.py#test_launch`, whose scratch kit copies `launch.py` and no `harness.py`
  (DERIVED by reading `test_launch`). A branch there would refuse the measuring run on the shipped
  `unmeasured` rows and raise ImportError in that scratch kit; `act.py` imports `harness` and `launch`
  at its top, so S1 needs no import inside a body.
- Unit 36 built `preset-session-id` as `yes`, `returned`, `no` or `unmeasured`
  (`tools/runtime/conformance.py#derive_conformance_rows`), and `check_act_rows`
  (`tools/runtime/conformance.py#check_act_rows`) passes any value but `no` and `unmeasured`.
  `read_capability` returns a row, not a value, and reads an `unmeasured` row as None.
- Both shipped tables hold `preset-session-id` as `value = "unmeasured"` and no `start-event` row, so
  `python tools/runtime/harness.py capability claude-code preset-session-id` and the same command for
  `start-event` each print `unmeasured`, exit 1 (PINNED 2026-12-07), and AC1's shipped-table case
  refuses until a live conformance run writes the row.
- `start-event` is a member of `CAPABILITY_NAMES` since unit 32 (26 names, DERIVED by reading the
  tuple). `tools/runtime/conformance.py#read_stream_ids` returns the id alone, not the type and field
  that matched, and `derive_conformance_rows` derives no `start-event` row. No recorded stream under
  `tools/runtime/fixtures/` carries a `system` `init` or a `thread.started` line (DERIVED: `grep -c`
  over each of the 13 tracked `stream.jsonl` files prints 0), so the shipped replay record derives
  `start-event` as `unmeasured` and AC3 plants the line.
- `launch_act` refuses by raising `LaunchRefused` with a `launch — refused · …` message, as its harness
  and spawn-backend refusals do (`tools/runtime/launch.py#build_refusal`), and `build_act_launch`
  raises the same exception.

### The branch

| `preset-session-id` | `start-event` | `build_act_launch` |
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

- `tools/runtime/conformance.py`: S3 in `read_stream_ids` and `derive_conformance_rows`
- `tools/runtime/harnesses/claude-code.toml`, `tools/runtime/harnesses/codex.toml`: S2's seeded rows
- `tools/runtime/act.py`: S1 in `build_act_launch`, replacing `PRESET`, and its module docstring; S4 in
  `run_fixture` and `main`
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
- rev-5 · 2026-12-07 · title · §2 S1, S2, S4 · §3 · §3 Edges · §4 Evidence, The branch, Files touched ·
  §10 · the branch moves from `launch_act` into `act.py#build_act_launch`, replacing unit 32's `PRESET`
  map, with `launch_act`, the shared launcher of the conformance probe, the spike and the launch
  selftest, left unchanged and the in-body import dropped; S2 keeps only the seeded rows, the name
  being in `CAPABILITY_NAMES` since unit 32; S4 re-expects 32's refusal case and labels its cases
  `67 AC1` and `67 AC2`; Files touched drops `launch.py` and `harness.py`; Evidence and §10 re-taken at
  `ebb4a9b3f`; by the brief 2026-12-07-prompt-TOOL-dWellOiledMachine-67-handback-brief.

## 10. Reuse audit

Taken at base `ebb4a9b3f`. The seam extended is TOOL-dWellOiledMachine-32's
`tools/runtime/act.py#build_act_launch`, present in the tree, where the act's session is decided: S1
replaces its `PRESET` map in place, and `tools/runtime/launch.py#launch_act` is left as the shared
launcher it is. The other seams are TOOL-dWellOiledMachine-36's one derivation
`tools/runtime/conformance.py#derive_conformance_rows` and its start-event scan
`tools/runtime/conformance.py#read_stream_ids`, and TOOL-dWellOiledMachine-14's
`tools/runtime/harness.py#read_capability`, the reader the branch calls. The probe
`python tools/codebase-map/reuse_lookup.py "choose the session id launch branch from a capability row value"`
ranked `rows`, `row`, `read_policy_value`, `read_rows` and `branches` by name stem, none a capability
reader, and `launch_act` by the stem `launch` (DERIVED, at `ebb4a9b3f`); `build_act_launch` is the
caller of `launch_act` that holds the session branch, so no other seam fits.

Recall terms used: `python tools/memory-recall/query.py "how does build_act_launch preset or read the
harness session id" --terms "preset-session-id start-event capability row build_act_launch PRESET
launch_act conformance fixture measured value unmeasured"`
