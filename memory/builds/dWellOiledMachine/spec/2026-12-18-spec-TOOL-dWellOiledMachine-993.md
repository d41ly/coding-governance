# TOOL-dWellOiledMachine-993 — check-wiring.sh reads the pack table at the target root, where settings-merge writes it

**Status:** CLOSED · rev-1 · 2026-12-18 · node a · Tier-2 · base 7155164ce · streams tooling · order 68 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-993-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-993-acceptance-ledger.md) | journal | — |
| [2026-12-18-build-TOOL-dWellOiledMachine-993-widen-70.md](../build/2026-12-18-build-TOOL-dWellOiledMachine-993-widen-70.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-993-deviation-1630.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-993-deviation-1630.md) | deviation | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-993-1-prompt-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-993-1-prompt-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-993-2-spec-writer.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-993-2-spec-writer.md) | log | — |
| [2026-12-18-prompt-TOOL-dWellOiledMachine-993-adopt-brief.md](../prompts/2026-12-18-prompt-TOOL-dWellOiledMachine-993-adopt-brief.md) | journal | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 |

<!-- /gen:spec-records -->

## 1. Goal

Unit 94's pass (25001f26b) moved the pack table to one place per target root,
`<target root>/.claude/hook-packs.json`, whatever settings file `GOV_SETTINGS_JSON` names
(spec 94 rev-6 S16 and S17). Deviation 942 found a reader that spec did not name: `tools/check-wiring.sh`
still reads the table beside the settings file, at three sites. Under a relocated settings file the
checker grades a table settings-merge no longer writes. Spec 94 is CLOSED and frozen (P19), so this
unit, adopted as a discovery (M10, run-state rescope row 2026-12-18), carries the re-point.

## 2. Scope (IN)

- **S1** — One resolver, three callers. `tools/check-wiring.sh` gains the shell function
  `resolve_pack_table`, defined beside `settings_json`, which prints `$ROOT/.claude/hook-packs.json`
  and takes no argument. The path is spelled in that body and nowhere else in the file. Each of the
  three sites reads the table through it in place of `$(dirname -- <settings>)/hook-packs.json`:
  - `matchers_of`, which builds the settings view from the settings file and the table
    (`tools/check-wiring.sh@4e833a2b3bc0:410`);
  - `check_packs`, which binds `table` (`tools/check-wiring.sh@4e833a2b3bc0:1102`) and hands it to the
    grading heredoc;
  - the spawn arm's `--only` read (`tools/check-wiring.sh@4e833a2b3bc0:1408`).
  The comment above the view (`tools/check-wiring.sh@4e833a2b3bc0:407`) and `check_packs`'s skip line,
  "no pack table beside <settings>", name the table at the target root instead. Observed by AC1 and
  AC2.
- **S2** — The agreement with the Python resolver. `tools/settings-merge.py` keeps its own
  `resolve_pack_table`; a shell reader cannot import it, so its selftest holds the two together
  against the live writer, in two places:
  - `check_table_root` (`tools/settings-merge.py#check_table_root`) already renders from a scratch
    target root through the real resolver, two settings files under `config` and `other`, and reads the
    one table at `<t>/.claude/hook-packs.json`. After that read it lifts `resolve_pack_table` from the
    `check-wiring.sh` beside the script, as arm 17 lifts `matchers_of`, and runs it under bash with
    `ROOT` set to the scratch root and `settings_json` stubbed to print `<t>/config/settings.json`.
    It asserts the printed path is the file the real resolver wrote. Where no `check-wiring.sh` sits
    beside the script, or no bash shares the filesystem, it prints a SKIP line naming which, as arm 17
    does.
  - Arm 17 of `check_render_arms` (`tools/settings-merge.py#check_render_arms`) lifts `matchers_of`
    alone, its settings resolver stubbed. Its lift gains a second stub, `resolve_pack_table`, printing
    the answer of the selftest's swapped Python resolver for the scratch settings file, so the arm keeps
    reading the table each fixture rendered beside its own settings file.
  Observed by AC3.
- **S3** — The checker's suite follows the re-point, in two cases of `tools/check-wiring.test.sh`:
  - The DW10 fixture (`tools/check-wiring.test.sh@77d010e8636d:2497`), after its clean render, gains a
    case: the render's settings file copied to `config/settings.json` and read through
    `GOV_SETTINGS_JSON` grades the same `1 pack(s) over 1 event(s)` line and no `UNWIRED` packs line.
  - FH16 AC9 (`tools/check-wiring.test.sh@77d010e8636d:1927`) plants its break as a settings copy
    without the spec-audit pack's group, read through `GOV_SETTINGS_JSON`. At base it reads
    `UNWIRED` only because no table sits beside that copy: the tree's settings hold no spec-audit
    group, and its pack is a row of the tree's table. After S1 the copy's view carries the root table,
    so the case reads ok. The case moves its break into the table. It runs the checker from a
    `git clone -q --shared` of the tree in a scratch directory, whose `.claude/hook-packs.json`
    lacks the `spec-audit-optin` row, and expects `UNWIRED  spec-audit` naming
    `spec-audit-optin.js`. Its liveness half, the tree's own settings reading ok, is unchanged.
  Observed by AC2 and AC4.
- **S4** — The page. `help/runtime.md` says the packs go into `.claude/hook-packs.json`, "beside the
  settings file" (`help/runtime.md@3de238dca62b:689`). That clause reads: at the target root's
  `.claude/hook-packs.json`, whatever settings file `GOV_SETTINGS_JSON` names, which is where
  `check-wiring.sh --check` reads it. Observed by AC5.

## 3. Non-goals (OUT)

- No edit to spec 94 or any CLOSED spec (P19). Deviation 943, AC18's case name, is spec-only and has
  no unit.
- No print verb on `settings-merge.py` for the table path. `matchers_of` builds its view with no
  python, and a subprocess at session start costs every session for a value that does not change.
- No change to the other root-relative readers, `tools/govkit/govkit.py#run_fragment_merges`,
  `tools/runtime/dispatch.js@007233a5ae4a:47` and `tools/codebase-map/map_extractors.py`, which already
  read the root's table and are held by their own suites.
- No change to how the settings file resolves: `settings_json` and its refusals stay as they are.

### Edges

- **consumes-from** external — unit 94's landed writer, `tools/settings-merge.py#resolve_pack_table`, which puts the table at the cwd's `.claude/hook-packs.json`, and `check_table_root`, which renders through it from a scratch root; each at base 7155164ce

## 4. Design

### Evidence

Probes run for this spec at base 7155164ce, 2026-12-18:

- `git grep -n "hook-packs" 7155164ce -- tools/check-wiring.sh` prints `:407`, `:410`, `:1102` and
  `:1408`, as deviation 942 records at 24b57d475; blob `4e833a2b3bc0` is unchanged between the two.
- `resolve_pack_table` returns `Path.cwd() / ".claude" / PACK_TABLE` and ignores its argument
  (`tools/settings-merge.py#resolve_pack_table`).
- The checker binds `ROOT` to `git rev-parse --show-toplevel` and `cd`s there before any arm
  (`tools/check-wiring.sh@4e833a2b3bc0:258`, `:259`), so its cwd is the root settings-merge resolves
  under when the checker runs it, and `settings_json`'s preference rung already spells
  `$ROOT/.claude/settings.json` (`tools/check-wiring.sh@4e833a2b3bc0:101`).
- `tools/process-monitor/adopt-process-monitor.sh` already reads the table as
  `$ROOT/.claude/hook-packs.json` in a shell view of the same shape.
- Arm 17 lifts `matchers_of` by the regex `^matchers_of\(\) \{.*?^\}` and stubs only `settings_json`;
  it runs while the selftest's swapped resolver keeps each fixture's table beside its settings file
  (`tools/settings-merge.py#check_render_arms`).
- In this worktree at base, `bash tools/check-wiring.sh --check` run with `GOV_SETTINGS_JSON` naming a
  scratch copy of `.claude/settings.json` prints ten `UNWIRED  packs` lines, nine of the form "the
  <Event> dispatcher entry in <copy> has no pack in <copy dir>/hook-packs.json" and one `unarmed`, and
  `UNWIRED` for every spawn, scratch, spec-audit, recall and card entry the in-tree run reads ok
  (PINNED 2026-12-18). Each run took about one minute.
- `.claude/settings.json` names `spec-audit-optin` 0 times and `.claude/hook-packs.json` 3 times at
  base (PINNED 2026-12-18), which is why FH16 AC9 passes only through the defect (S3).

### The resolver, and why the shell spells the path

```sh
resolve_pack_table() { # the pack table: the target root's, whatever the settings path (TOOL-dWellOiledMachine-94 S17)
  printf '%s\n' "$ROOT/.claude/hook-packs.json"
}
```

The shell copy derives from nothing at run time. It agrees with the Python resolver because both
are rooted at the same directory, the checker's `ROOT`, which is its cwd, and settings-merge's cwd.
S2's lift in `check_table_root` re-derives the agreement on every selftest run: the real Python
resolver writes the file, and the real shell bytes must print its path. A resolver keyed on the
settings path prints `<t>/config/hook-packs.json` there and reds.

`matchers_of` keeps building its view once per shell (TOOL-aBriskPreflight-2 S2). The resolver is a
`printf` with no fork, so a call inside the view's pipeline adds no process.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `resolve_pack_table` | shell function, `tools/check-wiring.sh` | `sh.function`, OK |

The verdict is `python tools/lexicon/lexicon.py --suggest resolve_pack_table --as sh.function` at the
base, 2026-12-18. It shares its name with the Python resolver on purpose: one concept, one name.

### Files touched (estimate)

- S1: `tools/check-wiring.sh`
- S2: `tools/settings-merge.py`
- S3: `tools/check-wiring.test.sh`
- S4: `help/runtime.md`

### Alternatives rejected

- **A `--resolve-table` print verb on `settings-merge.py`, called by the checker.** The derivation would
  be single-sourced, but `matchers_of` reads no python today, a node without python would lose the
  table from every wiring arm, and the call costs a process at every session start.
- **A path read from the settings file's directory with a fallback to the root.** Two places to look
  is the ambiguity unit 94 removed; a stale table beside a relocated settings file would win.
- **A parity arm in `tools/check-wiring.test.sh`.** That suite cannot run the Python resolver as its
  callers run it without rebuilding `check_table_root`'s scratch root; the settings-merge selftest
  already has the root and the real resolver, and already lifts this file's bytes.

## 5. Production-readiness checklist

- security — N/A — the checker reads one more fixed path under its own root and writes nothing.
- perf / scale — no new process: the resolver is a builtin `printf`, and the view is still built once
  per shell.
- error / empty / loading states — an absent table reads as today: `matchers_of` skips it, and
  `check_packs` skips only when there is no table and no dispatcher entry.
- observability — `check_packs`'s skip line and its red lines name the root table's path, so an
  operator sees which table was read.
- risks — an adopter with a relocated settings file and a table left beside it from before unit 94
  now sees the root's table graded; the stale file is no longer read. Under the default
  `.claude/settings.json` the two paths are one, so nothing changes.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no data moves; unit 94's pass already writes the table at the root.
- user docs — S4's clause in `help/runtime.md`.

## 6. Acceptance criteria

- **AC1** — When `git grep -n 'dirname[^|]*hook-packs' -- tools/check-wiring.sh` runs, it prints
  nothing, and `git grep -c '"$ROOT/.claude/hook-packs.json"' -- tools/check-wiring.sh` prints
  `tools/check-wiring.sh:1`.
  Red when: a site still derives the table from the settings file's directory, or the path is
  spelled a second time beside the resolver.
- **AC2** — When `bash tools/check-wiring.sh --check` runs in the tree, and again with
  `GOV_SETTINGS_JSON` naming a scratch copy of `.claude/settings.json`, the lines of the arms packs,
  spawn, scratch, spec-audit, recall and card, each cut at `sed 's/ in [^ ]*settings\.json.*//'`,
  are identical between the two runs, which `diff` shows by printing nothing.
  Red when: the relocated run reads a table beside the copy, so its packs lines say "has no pack in"
  and its matcher arms read `UNWIRED`, as at base.
  cost: two checker runs, about one minute each on this node.
- **AC3** — When `python tools/settings-merge.py --selftest` runs, it prints
  `settings-merge selftest: PASS` and no SKIP line for `check_table_root`'s lift; and with
  `resolve_pack_table`'s body in `tools/check-wiring.sh` edited in the working tree to print
  `$(dirname -- "$(settings_json)")/hook-packs.json`, the same run fails naming the table path, and
  `git checkout -- tools/check-wiring.sh` restores it.
  Red when: the lift is absent or skipped, or it passes over a resolver keyed on the settings path.
  cost: two selftest runs.
- **AC4** — When `bash <tree>/tools/check-wiring.sh --check` runs from a `git clone -q --shared` of
  the tree whose `.claude/hook-packs.json` lacks the `spec-audit-optin` row, it prints a line opening
  `UNWIRED  spec-audit` naming `spec-audit-optin.js`; with the row in place the same run prints
  `ok       spec-audit`.
  Red when: the view reads no table at the root, so a table without the row reads as one with it.
  fixture: a scratch clone of the tree's HEAD; the tree holds none.
  cost: two checker runs.
- **AC5** — When `grep -c "beside the settings" help/runtime.md` runs, it prints 0, and
  `grep -c "whatever settings file .GOV_SETTINGS_JSON. names" help/runtime.md` prints 1.
  Red when: the page still places the table beside the settings file.

## 7. Gates

`check-wiring self-test` · `settings-merge selftest` · `straggler-guard arms` · `transition-audit arms` · `govkit selftest` · `docs` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/check-wiring.test.sh · covers AC2 · the DW10 fixture's render read through `GOV_SETTINGS_JSON` from `config/settings.json`, red while the checker reads the table beside it · none
New arm: tools/check-wiring.test.sh · covers AC4 · FH16 AC9's break moved from a settings copy to the `spec-audit-optin` row of a shared clone's table · none
New arm: tools/settings-merge.py · covers AC3 · `check_table_root`'s lift of `resolve_pack_table`, red against a resolver keyed on the settings path · none

What these gates do not check: the spawn arm's `--only` branch is reached only when a wired spawn
command carries the flag, and no arm plants that under a relocated settings file, so site
`:1408` is observed by AC1's static read alone. S2's lift proves the shell body and the Python
resolver name one file under one root; it does not prove the checker's `ROOT` is settings-merge's
cwd at run time, which holds by the `cd "$ROOT"` at `tools/check-wiring.sh@4e833a2b3bc0:259`. The
other root-relative readers named in §3 are not joined to either resolver here.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-18 · initial draft, by the brief 2026-12-18-prompt-TOOL-dWellOiledMachine-993-adopt-brief:
  deviation 942's reader re-pointed as S1, its agreement with the Python resolver as S2, the suite's
  two cases as S3 and the page as S4, each read at base 7155164ce.

## 10. Reuse audit

The source is spec 94 rev-6, `2026-10-27-spec-TOOL-dWellOiledMachine-94` at 7155164ce, whose S16 and
S17 moved the table; its deviation `2026-12-17-build-TOOL-dWellOiledMachine-94-deviation-942`, which
names the three sites; and its acceptance ledger,
`memory/builds/dWellOiledMachine/build/2026-12-06-build-TOOL-dWellOiledMachine-94-acceptance-ledger.md`,
which records what unit 94's pass built.

The seams extended: `settings_json`'s spell-it-once resolver in `tools/check-wiring.sh`, which S1's
resolver sits beside in the same shape; the `$ROOT/.claude/hook-packs.json` spelling
`tools/process-monitor/adopt-process-monitor.sh` already reads; arm 17's lift of `check-wiring.sh`
bytes into the settings-merge selftest; and `check_table_root`, unit 94's scratch root, as the live
re-derivation S2 compares against. The reuse-scout record
`2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b` names `settings-merge.py` and
`check-wiring.sh`'s `matchers_of` as the two readers of the fragment schema that must change together,
the pairing S2 holds for the table's path. The probe
`python tools/codebase-map/reuse_lookup.py "resolve the pack table path at the target root in a shell checker"`
ranked name-stem hits only, `resolve`, `check`, `resolve_kit_dir`, `repo_root` and
`resolve_memory_root`, none of which resolves the table, so no existing seam beyond those above fits.

Recall terms used: `python tools/memory-recall/query.py "where does check-wiring read the pack table under a relocated settings file" --terms "pack table hook-packs resolve_pack_table matchers_of check_packs GOV_SETTINGS_JSON settings_json target root check_table_root arm 17 lift"`
