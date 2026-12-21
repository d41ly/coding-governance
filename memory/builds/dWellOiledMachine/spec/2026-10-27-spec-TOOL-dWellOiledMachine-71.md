# TOOL-dWellOiledMachine-71 — a one-fragment settings-merge upserts its packs into the pack table and re-renders every entry from the whole table

**Status:** CLOSED · rev-3 · 2026-12-06 · node a · Tier-2 · base 0689e7fa · streams tooling · order 12 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-71-deviation-711.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-71-deviation-711.md) | deviation | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-71-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-71-acceptance-ledger.md) | journal | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-71-red-fix-26.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-71-red-fix-26.md) | red-fix | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-71-red-fix-27.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-71-red-fix-27.md) | red-fix | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-71-deviation-1570.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-71-deviation-1570.md) | deviation | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-71-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-71-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-71-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-71-2-spec-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-71-built-base-brief.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-71-built-base-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-79 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of this build, round 1
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md`),
finding 46, item H8, at HIGH. Rendered from one kit's packs alone, a one-kit `govkit update` or a
manual runbook step would rewrite the pack table and silently unwire every other kit's hooks.
TOOL-dWellOiledMachine-10 built the table so that a one-fragment call is already an upsert: it reads
the table, sets that fragment's row by pack name and re-renders every entry from the whole table.
What is missing is the stable order. A new row is appended in call order, so two nodes that wired
kits in different orders render different tables from the same fragments. This unit orders the table
by a stable key, carries the key on each row, and says in the runbook and the help page that a
one-fragment call keeps every other kit's packs.

## 2. Scope (IN)

- **S1** — The upsert, BUILT by TOOL-dWellOiledMachine-10. `tools/settings-merge.py#run` reads the
  table beside the settings file through `tools/settings-merge.py#read_pack_table`, which starts an
  absent table empty. `tools/settings-merge.py#set_pack_rows` replaces the row of each given pack name
  in place, adds it where none was, and keeps every other row.
  `tools/settings-merge.py#render_dispatch_entries` then renders every event's entry from the whole
  table, and `tools/settings-merge.py#write_pack_table` writes it. Rows are keyed by pack name, not by
  a `fragment` field as rev-2 assumed: a fragment declares one pack, and a table row whose name no
  installed fragment declares is check-wiring's red (`tools/check-wiring.sh#check_packs`). Nothing is
  built for S1; AC1 is the observation that proves it. Observed by AC1.
- **S2** — The stable order, the part to build. `tools/settings-merge.py#build_pack_row` gains the
  row key `fragment`, the fragment's path relative to the cwd in POSIX form, the cwd being the target
  root every command `run` writes is relative to. A fragment outside the cwd keeps its own path in
  POSIX form. The key sits last in `_PACK_ORDER`, after `witness` (§4 Data model).
  `tools/settings-merge.py#set_pack_rows`, after its upsert or unwire, orders each event's rows by
  `fragment`, then by pack name, and orders the `events` map by event name. A row without `fragment`
  reads as the empty string. The order is the one `tools/govkit/govkit.py#run_fragment_merges` already
  passes fragments in, sorted by receipt path, so the full render of this tree's table keeps its row
  order. A full render and any sequence of one-fragment calls over the same fragments then write the
  same table. `registration order` in TOOL-dWellOiledMachine-10 S2 and S3 means this order. The two
  readers that read the table as text keep their counts: the key sits last, so
  `tools/unattended/adopt-unattended.sh` still splits each row, and
  `tools/process-monitor/adopt-process-monitor.sh#measure_hook_entries` counts `procmon-hook.js`, so the
  key's path is no second entry. Observed by AC2, AC5 and AC6.
  **Readers:** by name: `tools/runtime/dispatch.js` (`readPackTable`), `tools/check-wiring.sh`
  (`check_packs`), `tools/codebase-map/map_extractors.py` (`_derive_harness_hooks`) and
  `tools/govkit/govkit.py` (`run_fragment_merges`), each reading rows by their own keys and ignoring
  `fragment`. by value: `tools/process-monitor/adopt-process-monitor.sh#measure_hook_entries`, which
  counts every `procmon-hook` substring of the flattened table, and `tools/unattended/adopt-unattended.sh`
  (`tools/unattended/adopt-unattended.sh@2fe7d098:1035`), which splits rows on `{"matcher":` after
  dropping `"name"`.
- **S3** — The one-fragment check and unwire, BUILT by TOOL-dWellOiledMachine-10. `--check --fragment
  <f>` runs `tools/settings-merge.py#run` with `check`, which sets `<f>`'s row, renders, and exits 0
  only when neither file would change. After S2 that also requires the table to be in S2's order.
  `--unwire --fragment <f>` removes `<f>`'s row by name and re-renders, and
  `tools/govkit/govkit.py#remove_wired_fragments` makes one such call per fragment. Rev-2 had govkit's
  stale probe copy the table into a scratch directory. At this base there is no scratch probe: unit
  10 replaced it with a read of the target's own table before and after its one settings-merge call,
  inside `tools/govkit/govkit.py#run_fragment_merges`, which tells an added pack from a rewritten one
  and writes nothing beside the target. Nothing is built for S3. Observed by AC3.
  **Readers:** by name: `tools/govkit/govkit.py` (`run_fragment_merges`, `remove_wired_fragments`) and `tools/settings-merge.py`. by value: `.claude/settings.json`, the render the unwire rewrites.
- **S4** — The docs. Each one-fragment step of `WIRE-INTO-PROJECT.md` states that the call adds or
  refreshes that kit's packs and keeps every other kit's: §3c step 4
  (`WIRE-INTO-PROJECT.md@33787be7:661`), §5's SessionStart block (`WIRE-INTO-PROJECT.md@33787be7:962`
  and the three lines under it), §5's spawn-guard step (`WIRE-INTO-PROJECT.md@33787be7:1049`), and
  "The hooks ship ONE copy each" (`WIRE-INTO-PROJECT.md@33787be7:2204` and the line under it).
  `help/runtime.md`'s "Hook packs" section says the same in place of "over every fragment"
  (`help/runtime.md@b2bd66e3:385`), and says the packs run in fragment-path order
  (`help/runtime.md@b2bd66e3:389`). The usage anchor on that line stays byte-unchanged. Observed by AC4.

## 3. Non-goals (OUT)

- No change to the pack contract, the dispatcher or the event entries' shape: 10 S1 to S3 stand. The
  row key `fragment` is a table field the render writes, never a fragment field, and no reader named
  under S2 grades it.
- No change to which fragments govkit selects: `tools/govkit/govkit.py#run_fragment_merges`'
  population stands.
- No merge of two fragments' packs that share a name: a pack's tag is `hook.<fragment name>` (10 S15),
  unique per fragment.
- No order of `.claude/settings.json`'s `hooks` keys: an existing event keeps its key position, and the
  key order carries no meaning (§5 risks).

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-10` — built: the pack table and its render, `tools/settings-merge.py#run`, `tools/settings-merge.py#read_pack_table`, `tools/settings-merge.py#set_pack_rows`, `tools/settings-merge.py#write_pack_table` and `tools/settings-merge.py#render_dispatch_entries`, whose upsert S1 and S3 record as built and whose row order S2 makes stable; `tools/govkit/govkit.py#run_fragment_merges` and `tools/govkit/govkit.py#remove_wired_fragments`, which S2 and S3 leave as built. TOOL-dWellOiledMachine-31 extended the same row with `refusal` (`tools/settings-merge.py#build_pack_row`), which S2 keeps
- **hands-off** `TOOL-dWellOiledMachine-82` — S3's finding at this base: govkit's stale probe makes no scratch copy, since unit 10 reads the target's table before and after its one call (finding 18)
- **hands-off** `TOOL-dWellOiledMachine-90` — the pack table's location rule and the normalised `fragment` key, which S2 writes relative to the cwd (finding 60)

## 4. Design

### Evidence

Probed at `137579cf`.

- `tools/govkit/govkit.py#run_fragment_merges` sorts the landed receipt rows' fragment paths, drops a
  fragment whose hook file the target does not hold, and runs ONE
  `settings-merge.py <settings> --fragment <p> ...` call over every remaining fragment. It reads the
  target's table by pack name before and after that call to print `wired`, `wired (a stale pack
  rewritten)` or `already wired`. It makes no per-fragment `--check` and no scratch `--unwire`; commit
  `abdeec3d3` took both out.
- `tools/govkit/govkit.py#_cmd_update` hands `run_fragment_merges` only the fragments that run landed,
  so a one-kit update is a subset call, and `tools/govkit/govkit.py#write_kit_restore` re-wires a
  withdrawn kit's fragments the same way. `tools/govkit/govkit.py#remove_wired_fragments` runs one
  `--unwire --fragment <p>` per fragment.
- `tools/settings-merge.py#set_pack_rows` appends a new row to its event in the order given and keeps
  the events map in first-seen order. `tools/settings-merge.py#build_pack_row` writes the keys of
  `_PACK_ORDER`, which holds no `fragment`.
- Reproduced in a scratch directory from the repository root: `--fragment
  tools/unattended/stop-guard.fragment.json` then `--fragment tools/hooks/format-guard.fragment.json`
  lists the Stop rows `stop-guard, format-guard`, and one call with both lists `format-guard,
  stop-guard`, so the two tables differ. The same scratch run shows S1 and S3 hold.
- This tree's `.claude/hook-packs.json` holds 8 events and 17 rows, PINNED at `137579cf`. Each event's
  rows are in fragment-path order and no row carries `fragment`.
- No one-fragment step of `WIRE-INTO-PROJECT.md` says a call keeps other kits' packs: `grep -n "keeps
  every other kit" WIRE-INTO-PROJECT.md` prints nothing.
- TOOL-dWellOiledMachine-10's §2 S3 still says settings-merge is "called once by govkit's
  `run_fragment_merges` with every fragment", in "the order `run_fragment_merges` passes the
  fragments", and its "### Migration" speaks only of a full re-render
  (`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-10.md`).

### Data model

A row after S2, `fragment` last:

```json
{"name": "format-guard", "matcher": "*",
 "command": "node \"${CLAUDE_PROJECT_DIR}/tools/hooks/format-guard.js\"", "owner": "agent-cap",
 "class": "refuse", "failure": "open", "budget-ms": 60000, "key": "none",
 "refusal": [{"rule": "micro-format", "remedy": "...", "actor": "self"}],
 "fragment": "tools/hooks/format-guard.fragment.json"}
```

The key sits last because `tools/unattended/adopt-unattended.sh` reads a row only where `"matcher"`
directly follows the dropped `"name"`. `tools/process-monitor/adopt-process-monitor.sh#measure_hook_entries`
counts `procmon-hook.js`, not `procmon-hook`, so a row's `fragment` path is not counted as a second
entry. The selftest's `render_fixture` passes no fragment file; the arm in §7 passes a file path.

### Migration

Additive. A row without `fragment` reads as the empty string, so it sorts first under its event until
its own fragment's next call writes the key. No upgrade step is added: every reader named under S2
tolerates the key's absence. A call over every fragment writes every key at once: govkit's `apply`,
or the runbook's per-kit commands run in full. This tree's table migrates at the close by
`python tools/settings-merge.py` with one `--fragment` per tracked `*.fragment.json`. Govkit's first
run after the upgrade prints `wired (a stale pack rewritten)` once for each pack it passes, because
each row gains `fragment`.

### Files touched (estimate)

- `tools/settings-merge.py`: S2 in `build_pack_row`, `_PACK_ORDER`, `run` and `set_pack_rows`, and the
  selftest's arm 7b, which pins call order, plus the arm in §7
- `tools/process-monitor/adopt-process-monitor.sh`: the count in `measure_hook_entries`
- `tools/process-monitor/adopt-process-monitor.test.sh`: the arm in §7
- `WIRE-INTO-PROJECT.md`: S4's four steps
- `help/runtime.md`: S4's "Hook packs" sentences
- `.claude/hook-packs.json`: re-rendered at the close, every row gaining `fragment` and the events map
  ordered by name
- `.claude/settings.json`: passed through the same render, expected byte-unchanged because an existing
  event keeps its key position
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dWellOiledMachine/README.md`: moved by
  closing this spec

No symbol is added or renamed, so `memory/map/generated/symbols.json` does not move. No command or
flag is added, so no `tools/govkit/usage.toml` row and no `help/` usage anchor moves.

### Alternatives rejected

- **Requiring every call to pass every fragment.** The runbook's per-kit steps, govkit's subset calls
  from `_cmd_update`, and its per-fragment rollback (`remove_wired_fragments`) all rest on
  one-fragment calls.
- **Ordering by call order.** It is the base's behaviour, and it makes the table depend on the history
  of calls.
- **Ordering by pack name alone, with no `fragment` key.** It needs no new key, but it reorders this
  tree's PreToolUse packs to `gate-guard` first, and the first refusal ends the dispatcher's run, so
  which pack answers would change.

## 5. Production-readiness checklist

- security — no pack is silently unwired, so no kit's guard drops out on another kit's update.
- perf / scale — one table read and write per call, and one sort per event.
- error / empty / loading states — an unparseable table refuses the call, exit 2, naming the file,
  never rendering from an empty table over it (built, the selftest's arm 5).
- observability — each call prints one line naming the packs it wired, unwired or found already
  wired, and govkit prints per fragment whether it was added, rewritten or already wired (built).
- risks — a hand-edited table row survives an upsert of another fragment, and `--check` of its own
  fragment names it. A table written before this unit sorts its key-less rows first until they are
  re-rendered (§4 Migration). The order of `.claude/settings.json`'s `hooks` keys still follows the
  first wiring, which this unit does not check.
- testing — AC1 to AC6 and the arms in §7.
- migration — §4 Migration.
- user docs — S4's runbook steps and `help/runtime.md`'s "Hook packs" section.

## 6. Acceptance criteria

- **AC1** — When `python tools/settings-merge.py <scratch>/settings.json --fragment
  tools/unattended/stop-guard.fragment.json` runs from the repository root, then the same with
  `--fragment tools/hooks/format-guard.fragment.json` alone, the scratch `hook-packs.json` lists both
  packs and the Stop entry's matcher covers both. Holds at this base.
  Red when: the second call rewrites the table from its own pack alone.
- **AC2** — When `python tools/settings-merge.py` renders one scratch table with both fragments of AC1
  in one call, and another by the two one-fragment calls in AC1's order, the two tables are
  byte-identical, and their Stop rows read `format-guard, stop-guard`.
  Red when: the order of calls changes the table, which it does at this base.
- **AC3** — When `python tools/settings-merge.py <scratch>/settings.json --unwire --fragment
  tools/hooks/format-guard.fragment.json` runs on the two-pack table, the `stop-guard` row remains and
  `--check --fragment tools/unattended/stop-guard.fragment.json` exits 0. Holds at this base.
  Red when: an unwire removes another fragment's row, or `--check` reads the reordered table as drift.
- **AC4** — When `grep -n "keeps every other kit" WIRE-INTO-PROJECT.md help/runtime.md` runs, it
  prints a line at each of S4's four runbook steps and one in the help page's "Hook packs" section.
  Red when: a one-fragment step omits it.
- **AC5** — When `bash tools/process-monitor/adopt-process-monitor.sh --check` runs in this tree after
  the close's re-render, it prints `hook entries PostToolUse 1, SessionStart 1`.
  Red when: the `procmon-report` row's `fragment` path is counted as a second entry.
- **AC6** — When `bash tools/unattended/adopt-unattended.sh --check` runs in this tree after the
  close's re-render, it prints its `fragment(s) wired` line and no `UNWIRED` line.
  Red when: the `fragment` key sits before `matcher` and the reader cannot split the rows.

## 7. Gates

`settings-merge selftest` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `recall floor arms` · `check-wiring self-test` · `memory hygiene` · `install-prefix self-test` · `push-main self-test` · `lexicon naming predicates` · `recall floor` · `spec-tokens self-test` · `chain-packet self-test` · `dead-path carriers self-test` · `python resolver (behaviour + inline parity + idiom ban)` · `run-gates gov canary` · `kit-placeholders self-test` · `foreign-prefix parity (every self-test at three prefixes)` · `process-monitor adopter selftest` · `leak shapes (every leftover ends within its bound)` · `run-gates canary` · `run-gates evidence`

New arm: tools/settings-merge.py · covers AC2 · the stop-guard-then-format-guard sequence beside the one-call render, staged against the base's `set_pack_rows`, which appends in call order · none
New arm: tools/process-monitor/adopt-process-monitor.test.sh · covers AC5 · a PostToolUse pack row carrying its `fragment` path, staged against the base count, which reads 2 · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit round 1, finding 46 (H8).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-82, TOOL-dWellOiledMachine-90.
- rev-3 · 2026-12-06 · §1 · §2 S1, S2, S3, S4 · §3 Edges · §4 Evidence, Data model, Migration, Files
  touched, Alternatives rejected · §5 · AC1 to AC6 · §7 · §10 · aligned with the base
  TOOL-dWellOiledMachine-10 built, whose edge reads built: S1 and S3 are built, rows keyed by pack name
  rather than by the `fragment` field rev-2 assumed, and govkit holds no scratch probe to copy the table
  into; S2 builds the stable order with the row key `fragment`, kept last for the two adopters that read
  the table as text; S4 adds the spawn-guard step and the help page; every bare line citation is
  re-cited by symbol, heading or blob-pinned line, and the evidence re-probed; by the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-71-built-base-brief.

## 10. Reuse audit

The seam extended is `tools/settings-merge.py#set_pack_rows`, the one function every call routes its
rows through, and `tools/settings-merge.py#build_pack_row`, the one row writer; S2 adopts the order
`tools/govkit/govkit.py#run_fragment_merges` already sorts its population in. The probe
`python tools/codebase-map/reuse_lookup.py "merge one hook fragment into an existing pack table"` at
`137579cf` ranks `merge` (`tools/memory-tree/merge-rows.py`) and `read_process_table`, neither a pack
table writer, and does not surface `set_pack_rows`, which the reading of `tools/settings-merge.py#run`
found. No second table writer exists beside it.

Recall terms used: `python tools/memory-recall/query.py "how does settings-merge upsert one fragment
into the pack table" --terms "settings-merge set_pack_rows pack table hook-packs run_fragment_merges
upsert order fragment"`
