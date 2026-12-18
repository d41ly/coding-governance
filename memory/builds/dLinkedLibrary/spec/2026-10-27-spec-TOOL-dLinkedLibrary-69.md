# TOOL-dLinkedLibrary-69 — the lookup's retirement step reads `MAP_CLI` the way bash `source` reads it

**Status:** CLOSED · rev-3 · 2026-12-13 · node d · Tier-2 · base 5fede642 · streams tooling · order 27 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-69-deviation-691.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-69-deviation-691.md) | deviation | — |
| [2026-12-13-build-TOOL-dLinkedLibrary-69-acceptance-ledger.md](../build/2026-12-13-build-TOOL-dLinkedLibrary-69-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-69-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-69-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-69-build-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-build-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-69-rev3-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-69-rev3-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-74 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
finding **id 19 at HIGH**, report item **H4**. Id 35 shares the item and is its own unit,
`TOOL-dLinkedLibrary-70`.

`.unattended.conf` is sourced by the unattended kit, so an `export` prefix, leading whitespace, a
trailing `# comment` and a later assignment of the same key are all legal there. The step
`TOOL-dLinkedLibrary-42` built at `74a38311b` reads `MAP_CLI` through the byte pattern
`tools/govkit/steps/retire_reuse_lookup.py#MAP_CLI_LINE`, anchored on `MAP_CLI=` at the start of each
line, and grades every matching line rather than the last. A value the step reads another way grades a
value the kit never sees. `export MAP_CLI="reuse_lookup.py"` matches nothing, so the
witness prints "applied" over a conf that still names the deleted lookup. A lookup line that a later
`MAP_CLI=""` overrides still reds the witness, though the kit reads a blank value.
`tools/govkit/govkit.py#parse_conf_assignment` already reads one conf line by bash's word rule, pinned to
bash by a parity selftest.

This unit gives the step one reader of `MAP_CLI` built on that function, beneath the step's existing
lookup read, so the witness grades the one value bash leaves set. `TOOL-dLinkedLibrary-57`, whose
witness was to key on the before-image's value, retired by its F2; this unit builds on the witness unit
42 built, and reads no before-image. It builds one step after unit 57's order (order 27).

## 2. Scope (IN)

- **S1** — The reader. `read_map_cli(text)` in `tools/govkit/steps/retire_reuse_lookup.py` strips one
  leading BOM, splits the text with `splitlines`, passes each line through
  `tools/govkit/govkit.py#parse_conf_assignment`, and returns the value of the last assignment whose key
  is `MAP_CLI`, or `None` when no line assigns it, as `tools/govkit/govkit.py#read_conf_key_gaps` keeps
  the last value per key. It reaches `govkit.py` through `tools/govkit/upgrade_steps.py#load_govkit`,
  on the `STEPS` module the step already loads through
  `tools/govkit/steps/retire_reuse_lookup.py#load_steps`; it adds no loader.
  `tools/govkit/steps/retire_reuse_lookup.py#read_lookup_clis` sits on it: it decodes the conf's bytes
  as UTF-8 with `errors="replace"`, as `read_conf_key_gaps` reads a conf, and returns a one-item list
  holding the value `read_map_cli` reads when that value's last path segment is `name`, else `[]`. Its
  signature and its three callers, `derive_kit_dirs`, `derive_paths` and `cmd_witness`, keep their
  text. `parse_lookup_cli` and `MAP_CLI_LINE` stay, read only by `render_conf`, the writer, which is
  `TOOL-dLinkedLibrary-70` S2's (F2). Observed by AC1.
- **S2** — The witness, re-worded against the one unit 42 built. `cmd_witness` keeps unit 42's three
  conditions: no lookup file held, no `MAP_CLI` naming the lookup, and a `MAP_CLI` naming
  `house_index.py` naming a file under the target. It reads `MAP_CLI` only through S1: the lookup test
  through `derive_paths`, the `house_index.py` test through `read_lookup_clis`. So it grades the last
  assignment bash leaves set, whatever its spelling, and reads no before-image. The module docstring's
  WITNESS sentence says `MAP_CLI` is that last assignment, read by bash's word rule. Observed by AC2.

## 3. Non-goals (OUT)

- `up`'s rewrite of the assignment line, `render_conf`, and its test for every spelling:
  `TOOL-dLinkedLibrary-70` (id 35), which calls S1's reader.
- Whether `up` images the conf on every row, and what a missing image entry means:
  `TOOL-dLinkedLibrary-74`'s items for ids 13 and 36.
- A witness keyed on the value the before-image recorded: `TOOL-dLinkedLibrary-57` S1, retired by its F2.
- The BOM rule and AC1's BOM variants: `TOOL-dLinkedLibrary-80` S19 and S20 correct them.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-57` — its retirement by F2, which hands the rescope of S2 here: S2 rests on the witness unit 42 built and not on 57's before-image table (id 19)
- **hands-off** `TOOL-dLinkedLibrary-70` — `read_map_cli`, which `up`'s lookup-naming test calls (id 19)
- **hands-off** `TOOL-dLinkedLibrary-80` — `read_map_cli` and AC1's variants, which unit 80 corrects (ids 14, 38 of the spec audit of units 65 to 74)

## 4. Design

### Evidence

- `tools/unattended/unattended.sh@2c9ec03f4f32:807`: `. "$CONF"`, so the kit reads `MAP_CLI` as bash does.
- `tools/govkit/govkit.py#CONF_KEY_RX` opens `^\s*` and admits an `export` prefix;
  `tools/govkit/govkit.py#parse_conf_assignment` returns `(key, value)` "as bash reads it under
  `source`": whitespace after `=` is an empty value, a quoted value ends at its matching quote, an
  unquoted value ends at a `#` after whitespace.
- `tools/govkit/govkit.py#read_conf_key_gaps` reads a conf as UTF-8 with `errors="replace"`, splits it
  with `splitlines` and keeps the last value per key.
- `tools/govkit/steps/retire_reuse_lookup.py#MAP_CLI_LINE` is `^MAP_CLI=` with an optional quote, so it
  misses an `export` line and an indented one. `tools/govkit/steps/retire_reuse_lookup.py#read_lookup_clis`
  returns every matching line's value, so an overridden line still counts.
- `tools/govkit/steps/retire_reuse_lookup.py#derive_paths` feeds both `cmd_up` and `cmd_witness`, and
  `tools/govkit/steps/retire_reuse_lookup.py#render_conf` locates the line it rewrites through
  `parse_lookup_cli`.
- `tools/govkit/upgrade_steps.py#load_govkit` returns the running `govkit` module or imports `govkit.py`
  by its path beside `upgrade_steps.py`.
- This pass's probe at `9ec2e8e05`, scratch targets under `%TEMP%/rl69` holding
  the map kit's `map_lib.py` and `house_index.py` in a `codebase-map` directory and no lookup file: `witness` over
  `export MAP_CLI="reuse_lookup.py"` and over an indented bare lookup line with a trailing
  comment printed "applied" and exited 0, where bash reads the lookup; over a lookup line followed by
  `MAP_CLI=""` it exited 1 naming the conf, where bash reads a blank value. A single-quoted lookup value
  already exits 1, so rev-2's AC2 was green at head. With both lookup files held, `up` over the
  `export` line took them out and left the conf as it was, and `witness` then printed "applied".

### Rollout

Order 27 beside `TOOL-dLinkedLibrary-70`, this unit first: both write `retire_reuse_lookup.py` and 70
calls S1's reader (`doc.build-method#m6-passes-commits-parallelism`). Until 70 lands, `up` over an
`export` lookup line now lists the conf, takes the lookup files out, and writes the conf unchanged,
because `render_conf` matches no line; the witness then exits 1 naming the conf. At `9ec2e8e05` the same
`up` takes the files out too and the witness prints "applied", so the interim is louder, not worse.

### Files touched (estimate)

- `tools/govkit/steps/retire_reuse_lookup.py`: S1, S2

### Alternatives rejected

- **Sourcing the conf in a `bash` subprocess.** It executes whatever the conf holds, a write surface a
  read-only witness does not price.
- **A second parser in the step.** `parse_conf_assignment` is already the copy the govkit selftest pins
  to bash; a third copy is the duplicate the charter's reuse rule refuses.
- **The witness alone calling `read_map_cli`.** `derive_paths` serves `up` and the witness both, so the
  witness would grade a value `up` does not, a second reading of one key in one file (F2's option (c)).

## 5. Production-readiness checklist

- security — the reader parses text and executes nothing; `govkit.py` is loaded from the step's own
  install, never from the target.
- perf / scale — one pass over one small file; loading `govkit.py` costs about a second cold, PINNED by
  this pass's probe at `9ec2e8e05`, once per step run.
- error / empty / loading states — an absent conf reads as no assignment; a byte that is not UTF-8 reads
  as U+FFFD, as `read_conf_key_gaps` reads it, and cannot spell a lookup path.
- observability — the witness's lines name the conf or the value it read, as unit 42 left them.
- risks — a conf line bash reads differently from `parse_conf_assignment` is the parity selftest's to
  catch, not this step's. Until `TOOL-dLinkedLibrary-70` lands, an `export` lookup line reds the witness
  after `up` (Rollout).
- testing — AC1 and AC2 by probe over scratch texts and targets.
- migration — none: no data shape moves.
- user docs — none under `help/`: the step program's docstring states the witness.

## 6. Acceptance criteria

- **AC1** — When `python -I -c` loads `retire_reuse_lookup.py` by its path and calls `read_map_cli` on
  four conf texts, a single-quoted lookup value, an `export` line with a trailing comment, a blank value
  followed by `# left blank`, and two assignments, each result equals what `bash -c '. <file>; printf %s
  "$MAP_CLI"'` prints for the same text written to a scratch file under `%TEMP%/rl69`; and the same four
  texts with a leading BOM and with CRLF line ends return the same four results.
  Red when: any result differs from bash's, or a BOM or a CR changes one.
- **AC2** — When `python tools/govkit/steps/retire_reuse_lookup.py witness <target>` runs over a scratch
  target under `%TEMP%/rl69` holding the map kit's `map_lib.py` and `house_index.py` in a `codebase-map` directory and no
  lookup file, it exits 1 naming `.unattended.conf` where the conf reads
  `export MAP_CLI="reuse_lookup.py"`, and exits 0 printing "applied" where the conf reads a
  lookup line followed by `MAP_CLI=""`.
  Red when: the `export` lookup line passes, or the overridden lookup line fails, as each does at
  `9ec2e8e05`.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

No new arm: no suite names the step program at `9ec2e8e05` (`git grep -l retire_reuse_lookup -- tools/`
lists only `tools/codebase-map/kit.toml` and the program), so AC1 and AC2 are this pass's probes.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 3 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Where does `read_map_cli` sit, and is `render_conf` in scope?** Options: (a) beneath
  `read_lookup_clis`, so `up`'s test and the witness's two tests all read the last assignment, and
  `render_conf` keeps `parse_lookup_cli` for `TOOL-dLinkedLibrary-70` S2; (b) in place of
  `parse_lookup_cli` and `read_lookup_clis`, with `render_conf` rewritten here; (c) called by
  `cmd_witness` alone. (b) writes 70 S2's line rewrite from a unit that may not widen into a sibling's
  scope. (c) leaves `derive_paths` on the byte pattern, so `up` and the witness read one key two ways,
  the duplicate id 19 names. Under (a) a lookup value `render_conf` cannot match, an `export` or an
  indented line, is left un-re-pointed until 70 lands, and the witness reds it (§4 Rollout).
  RESOLVED (agent, 2026-12-13, delegated): (a), the one surviving option.
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, id 19 (HIGH, item
  H4).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-80, promoted from the spec
  audit of units 65 to 74; nothing else moved.
- rev-3 · 2026-12-13 · §1, S1, S2, §3, §4, §5, AC2, §7, §8, §10 · re-aligned at `9ec2e8e05` per
  `2026-12-13-prompt-TOOL-dLinkedLibrary-69-rev3-brief`. R1: S2 re-worded against the witness
  `TOOL-dLinkedLibrary-42` built at `74a38311b`, 57 being WONTDO; it reads no before-image. R2: S1
  re-cited to the step's names, `read_map_cli` beneath `read_lookup_clis` through `load_govkit`,
  `render_conf` left to `TOOL-dLinkedLibrary-70` S2 (F2). R3: the two line cites into `govkit.py` now
  cite `path#symbol`. R4: AC2 stages an `export` line and an overridden line in the target's conf, both
  wrong at head. S1 and S2 stay to build, so the unit stays DEFERRED. No Edges mirror moved: the
  consumes-from `TOOL-dLinkedLibrary-57` bullet's prose changed, its payload did not.

## 10. Reuse audit

The seam extended is `tools/govkit/govkit.py#parse_conf_assignment`, the conf-line reader the govkit
selftest pins to bash, with `tools/govkit/govkit.py#read_conf_key_gaps`'s last-value rule, reached
through `tools/govkit/upgrade_steps.py#load_govkit` and placed beneath
`tools/govkit/steps/retire_reuse_lookup.py#read_lookup_clis`, the step's existing read. `python
tools/codebase-map/house_index.py --slot dLinkedLibrary TOOL-dLinkedLibrary-69 --role gov-spec-writer`
answered "not searched — no reuse scout record of dLinkedLibrary names TOOL-dLinkedLibrary-69", so the
seam was found by reading `govkit.py`, `upgrade_steps.py` and the step, a miss recorded here as
`doc.build-method#m5-recall-and-reuse` asks. The rev-1 probe through the lookup this step retires also
missed `parse_conf_assignment`. The recall query below, run under the interpreter
`tools/lib/resolve-python.sh` resolves, printed no hit.

Recall terms used: `python tools/memory-recall/query.py "read a kit conf assignment line the way bash source reads it" --terms "conf reader parse_conf_assignment source bash word rule MAP_CLI last assignment wins load_govkit"`
