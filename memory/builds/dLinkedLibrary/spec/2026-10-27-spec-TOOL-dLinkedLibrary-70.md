# TOOL-dLinkedLibrary-70 — the lookup's retirement step re-points every spelling of a lookup-naming `MAP_CLI`

**Status:** CLOSED · rev-2 · 2026-12-13 · node d · Tier-2 · base 5fede642 · streams tooling · order 27 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-70-deviation-701.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-70-deviation-701.md) | deviation | — |
| [2026-12-13-build-TOOL-dLinkedLibrary-70-acceptance-ledger.md](../build/2026-12-13-build-TOOL-dLinkedLibrary-70-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-70-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-70-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-70-build-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-build-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-70-rev2-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-70-rev2-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-74 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
finding **id 35 at HIGH**, report item **H4**. Id 19 shares the item and is its own unit,
`TOOL-dLinkedLibrary-69`.

The unattended kit sources `.unattended.conf` (`tools/unattended/unattended.sh@2c9ec03f4f32:807`), so
the `MAP_CLI` it reads is the last assignment, which may carry indentation, an `export` prefix, any
quoting and a trailing comment. In `up`, the step `TOOL-dLinkedLibrary-42` built at `74a38311b`
re-points `MAP_CLI` through `tools/govkit/steps/retire_reuse_lookup.py#render_conf`, which rewrites only
the lines `tools/govkit/steps/retire_reuse_lookup.py#MAP_CLI_LINE` matches, anchored on `MAP_CLI=` at
the start of a line. An `export` or indented lookup line is left naming the lookup while `up` deletes
the lookup files. The kit then reads a `MAP_CLI` that names no file, prints that the map is not adopted
and refuses nothing (`tools/unattended/unattended.sh#print_stale_dossiers`,
`tools/unattended/unattended.sh#dod_met`).

`TOOL-dLinkedLibrary-69` S1 gives the step `read_map_cli`, the one reader of that last assignment by
bash's word rule, beneath `tools/govkit/steps/retire_reuse_lookup.py#read_lookup_clis`. Through it,
`tools/govkit/steps/retire_reuse_lookup.py#derive_paths` lists the conf for a lookup value in any
spelling, so `up`'s "names the lookup" test becomes 69's. Spec 69's F2 leaves `render_conf` on the byte
pattern and hands it here. Until this unit lands, `up` over an `export` lookup line takes the lookup
files out and writes the conf unchanged, and the witness then exits 1 naming the conf (spec 69, §4
Rollout). This unit has `render_conf` rewrite the line `read_map_cli` reads, and only that line.

Rev-1 rested on `TOOL-dLinkedLibrary-57` S1's double-quoted-or-bare rule and its S3 re-point. Unit 57
retired WONTDO by its F2 and built neither. This unit rests on `render_conf` as unit 42 left it and on
69's reader.

**Rows at rev-2.** S2 stays to build. S1 and S3 hold no row once 69 lands (§2). The unit stays
DEFERRED and does not retire.

## 2. Scope (IN)

- **S1** — The test, no row. Once `TOOL-dLinkedLibrary-69` lands, `up` decides whether `MAP_CLI` names
  the lookup through `tools/govkit/steps/retire_reuse_lookup.py#derive_paths`, which reads
  `read_lookup_clis` on 69 S1's `read_map_cli`. The test rev-1 put here is 69 S1's.
  NOT OBSERVED here: spec 69's AC1 and AC2 observe it.
- **S2** — The rewrite. `tools/govkit/steps/retire_reuse_lookup.py#render_conf` decodes the conf's
  bytes as UTF-8 with `errors="surrogateescape"` and splits them with `splitlines(keepends=True)`. It
  then takes the line `read_map_cli_line` names. Where that line's value names the lookup, by the
  last-path-segment test `read_lookup_clis` applies, `render_conf` replaces the value's last path
  segment with `house_index.py` in place on that line. It locates the value as its first occurrence
  after the line's `=`. The line's indentation, `export ` prefix, quotes, directory, trailing comment
  and line end are kept. Every other byte is unchanged, an earlier `MAP_CLI` line naming the lookup
  among them, and the result is encoded back with `surrogateescape`. Where the last assignment does not
  name the lookup, `render_conf` returns the bytes it was given.
  The functions the row changes:
  - `read_map_cli_line(text)`, new: the `(index, value)` of the last line of
    `text.splitlines(keepends=True)` whose `tools/govkit/govkit.py#parse_conf_assignment` key is
    `MAP_CLI`, each line parsed without its line end and line 1 under `read_map_cli`'s BOM rule, else
    `None`.
  - `read_map_cli`: its body returns `read_map_cli_line`'s value, with its signature and its results
    unchanged, so the last-assignment walk is written once (F3).
  - `render_conf`: as above. `cmd_up` and its `derive_after` call it unchanged.
  - `parse_lookup_cli` and `MAP_CLI_LINE` are deleted: after 69, `render_conf` is their last reader
    (spec 69, S1).
  - The module docstring's UP sentence names the last `MAP_CLI` assignment as bash reads it, in place
    of every `MAP_CLI=` line whose value names the lookup.
  **Readers:** by name: `tools/govkit/steps/retire_reuse_lookup.py`, which defines both names,
  spells `MAP_CLI_LINE` in `parse_lookup_cli`'s docstring, and after unit 69 it calls `parse_lookup_cli` from
  `render_conf` alone; `memory/map/generated/symbols.json`, a render the map regenerates · by value:
  `render_conf`, the one consumer of their match after 69, rewritten by this row.
  Observed by AC1.
- **S3** — The blank and foreign rows, no row. Once 69 lands, a last assignment that is blank or names
  another file keeps the conf off `derive_paths`' list, so `up` never writes it. At `5ccb2fbc2` a lone
  blank value with a trailing comment is already left byte for byte. A lookup line that a later blank
  overrides is re-pointed there, and 69's test alone stops that (§4 Evidence).
  NOT OBSERVED here: no red is left for this unit to turn green.

## 3. Non-goals (OUT)

- The reader `read_map_cli`, `up`'s test through `derive_paths`, and the witness: `TOOL-dLinkedLibrary-69`
  (id 19).
- The before-image's coverage of the conf: `TOOL-dLinkedLibrary-74`'s item for id 13.
- Which value `MAP_CLI` takes in gov's own conf: `TOOL-dLinkedLibrary-42` S1, unchanged.
- The BOM rule that `read_map_cli_line` carries for line 1: `TOOL-dLinkedLibrary-80` S19, which corrects
  `read_map_cli`'s rule wherever that rule lives.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-57` — its retirement by F2, which leaves `up`'s re-point to the `render_conf` unit 42 built, the rule S2 widens to every spelling (id 35)
- **consumes-from** `TOOL-dLinkedLibrary-69` — `read_map_cli` and `up`'s test through `derive_paths`, whose line S2 rewrites (id 35)

## 4. Design

### Evidence

- `tools/unattended/unattended.sh@2c9ec03f4f32:807`: `. "$CONF"`, so the kit reads the last
  assignment. The blob is the same at `5ccb2fbc2` and at `c583132c3`.
- `tools/unattended/unattended.sh#print_stale_dossiers` and `tools/unattended/unattended.sh#dod_met`
  test `-f "$ROOT/$MAP_CLI"`. A value naming no file prints a skip, that the map is not adopted, and
  refuses nothing. Rev-1's bare cite into this file had drifted onto the lander's marker checks, so it
  is replaced by these two symbols.
- `tools/govkit/govkit.py#CONF_KEY_RX` opens `^\s*` and admits an `export` prefix.
  `tools/govkit/govkit.py#parse_conf_assignment` returns a value that is text after the line's `=`:
  either the span inside a matching quote pair, or the text stripped of whitespace, a trailing comment
  and outer quotes. So the value is found after the `=`.
- `tools/govkit/steps/retire_reuse_lookup.py#render_conf` rewrites each line
  `tools/govkit/steps/retire_reuse_lookup.py#parse_lookup_cli` matches, keeping that line's quotes,
  directory and CR. The step's blob is the same at `74a38311b`, `5ccb2fbc2` and `c583132c3`.
- `tools/govkit/upgrade_steps.py#write_before_image` calls `derive_after(None)` before it writes the
  image, so `render_conf`'s output is computed before any byte is written.
- `tools/govkit/steps/conf_to_policy.py#render_conf_rest` is the house's conf line walk: it uses
  `splitlines(keepends=True)`, matches each line without its line end, and keeps every other line byte
  for byte.
- This pass's probe at `5ccb2fbc2`. The scratch targets each held `map_lib.py`, `house_index.py` and
  both lookup files in a `codebase-map` directory. `python -I retire_reuse_lookup.py up`, then
  `witness`:

| Conf | `up` at `5ccb2fbc2` | Once 69 lands | Row |
|---|---|---|---|
| a lookup line, then an indented `export` lookup line ending `# map`, CRLF | line 1 re-pointed, line 2 left; bash reads the lookup; witness "applied" | the same bytes; the witness exits 1 naming the conf | S2, AC1 |
| a comment, then an indented bare lookup line ending `# map` | conf unchanged, files taken out; bash reads the lookup; witness "applied" | conf unchanged; the witness exits 1 naming the conf | S2, AC1 |
| a single-quoted lookup line | re-pointed, quotes kept | re-pointed | none: green at `5ccb2fbc2` |
| `MAP_CLI=""` then `# left blank` | unchanged | unchanged | none: green at `5ccb2fbc2` |
| a lookup line, then `MAP_CLI=""   # left blank` | line 1 re-pointed, though bash reads blank | conf not listed, unchanged | S3: 69's |

### Rollout

Order 27 after `TOOL-dLinkedLibrary-69`: both write `retire_reuse_lookup.py`, and S2 calls and reshapes
69 S1's reader, so the two passes run in sequence, 69 first
(`doc.build-method#m6-passes-commits-parallelism`). Unit 69 is building at `5ccb2fbc2`, workflow run
`wf_ba07fcb9-8f6`. This pass starts from a base that holds 69's merge. Its reader is cited here by spec
69's S1, not by code.

### Files touched (estimate)

- `tools/govkit/steps/retire_reuse_lookup.py`: S2

### Alternatives rejected

- **Rewriting every `MAP_CLI` line naming the lookup.** That is what `render_conf` did at `74a38311b`.
  Bash reads only the last line, so an earlier line is not the kit's value, and rewriting it edits a
  byte the step does not need.
- **Rewriting the whole line as `MAP_CLI="<prefix>/codebase-map/house_index.py"`.** That is rev-1's
  spelling, decided at F2.
- **A second line walk in `render_conf`.** Decided at F3.

## 5. Production-readiness checklist

- security — `up`'s write set is 42's: one line of one file, imaged before the write.
- perf / scale — one pass over the conf.
- error / empty / loading states — a byte that is not UTF-8 round-trips through `surrogateescape` and
  is kept byte for byte. A conf with no `MAP_CLI` naming the lookup is never handed to `render_conf`
  on a first `up`.
- observability — `up` prints the paths it retired or re-pointed, as unit 42 left it.
- risks — an operator's comment and `export` on the `MAP_CLI` line survive the re-point.
- testing — AC1 by probe over scratch targets.
- migration — S2 is the step's own migration; `down` restores the conf from the before-image,
  unchanged.
- user docs — none under `help/`: the step program's docstring states the rule.

## 6. Acceptance criteria

- **AC1** — `python -I tools/govkit/steps/retire_reuse_lookup.py up <target>` runs over two scratch
  targets. Each holds `map_lib.py`, `house_index.py` and both lookup files in a `codebase-map`
  directory. The conf under `%TEMP%/rl70a` and the one under `%TEMP%/rl70b` hold these bytes, in order:

  ```
  MAP_CLI="codebase-map/reuse_lookup.py"\r\n  export MAP_CLI="codebase-map/reuse_lookup.py" # map\r\n
  # conf\n  MAP_CLI=codebase-map/reuse_lookup.py  # map\n
  ```

  After `up`, each conf's bytes equal its input with `reuse_lookup.py` replaced by `house_index.py` on
  line 2 alone, as `python -c` comparing the two shows. For each conf, `bash -c '. <conf>; printf %s
  "$MAP_CLI"'` prints the `house_index.py` path in the `codebase-map` directory, and `witness` exits 0
  printing "applied".
  Red when: at `5ccb2fbc2`, `up` re-points line 1 of the first conf and leaves the second unchanged,
  bash reads the lookup in both, and the witness prints "applied". Once 69 lands the conf bytes are
  the same and the witness exits 1 naming the conf. So AC1 stays red after 69 and is this unit's.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm. No suite names the step program at `5ccb2fbc2`: `git grep -l retire_reuse_lookup -- tools/`
lists only `tools/codebase-map/kit.toml` and the program. So AC1 is this pass's probe.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 3 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How is the re-pointed value spelled?** Options: (a) the value's own spelling with its last
  path segment replaced, as `render_conf` spells it at `74a38311b`; (b) rev-1's double-quoted
  `<prefix>/codebase-map/house_index.py`. Rev-1 grounded (b) in 42 S2, but 42 S2 is now the witness,
  and unit 42's closed pass kept the value's directory and quotes. (b) would also have to resolve the
  install prefix, which the value's directory already holds. (a) keeps every byte bash gives no meaning
  to. RESOLVED (agent, 2026-12-13, delegated): (a).
  options: (a) (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — Where does `render_conf` learn which line bash reads?** Options: (a) one walk,
  `read_map_cli_line`, which `read_map_cli` and `render_conf` both call; (b) `render_conf` walks the
  lines itself through `parse_conf_assignment`; (c) `render_conf` takes the value from `read_map_cli`
  and finds the line by its own match. (b) and (c) write the last-assignment rule twice in one file,
  which the charter's one-fact rule refuses. Under (c), a line that matches the value but not the
  assignment could also be picked. RESOLVED (agent, 2026-12-13, delegated): (a).
  options: (a) (b) (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, id 35 (HIGH, item
  H4).
- rev-2 · 2026-12-13 · §1, S1, S2, S3, §3, §4, §5, AC1, AC2, §7, §8, §10 · re-aligned at `5ccb2fbc2` per
  `2026-12-13-prompt-TOOL-dLinkedLibrary-70-rev2-brief`. R1: unit 57 is WONTDO, so the rows rest on
  `render_conf` as unit 42 built it and on 69 S1's `read_map_cli`. S1, the test, is 69's and holds no
  row. R2: S2 is re-worded against `render_conf` at `74a38311b` and names every function it changes:
  `read_map_cli_line` new, `read_map_cli`'s body, `render_conf`, `parse_lookup_cli` and `MAP_CLI_LINE`
  deleted, and the docstring (F2, F3). R3: the bare line cites into `unattended.sh` became
  `#print_stale_dossiers`, `#dod_met` and a blob-pinned `. "$CONF"`, after a check showed rev-1's cite
  had drifted, and the `govkit.py` cites became `path#symbol`. R4: each criterion was re-observed at
  `5ccb2fbc2` (§4 Evidence). AC1 now stages an `export` line and an indented line, both red, and stays
  red after 69. Its single-quoted case and AC2 were green at `5ccb2fbc2`, so AC2 and S3 are dropped,
  S3 holding no row. S2 stays to build, so the unit stays DEFERRED. No Edges mirror moved: both
  consumes-from bullets changed their prose and kept their units and kinds.

## 10. Reuse audit

The seams extended are `TOOL-dLinkedLibrary-69` S1's `read_map_cli`, whose walk becomes
`read_map_cli_line` (F3), and `tools/govkit/govkit.py#parse_conf_assignment`, which it reaches through
`tools/govkit/upgrade_steps.py#load_govkit`. The line walk follows
`tools/govkit/steps/conf_to_policy.py#render_conf_rest`. That sibling, and
`tools/govkit/steps/fanout_cap.py#render_conf_rest`, take a key's lines out and rewrite no value. So no
existing seam fits the in-place value rewrite beyond the reader and `render_conf` itself.
`python tools/codebase-map/house_index.py --slot dLinkedLibrary TOOL-dLinkedLibrary-70 --role
gov-spec-writer` answered "not searched — no reuse scout record of dLinkedLibrary names
TOOL-dLinkedLibrary-70", so the seams were found by reading the step, `govkit.py`, `upgrade_steps.py`
and the sibling steps, a miss recorded here as `doc.build-method#m5-recall-and-reuse` asks. The recall
query below printed no hit.

Recall terms used: `python tools/memory-recall/query.py "rewrite one conf assignment line's value in place keeping its export prefix and trailing comment" --terms "conf rewrite assignment line render_conf parse_conf_assignment export trailing comment last assignment MAP_CLI re-point byte for byte"`
