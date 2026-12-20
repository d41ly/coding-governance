# TOOL-dWellOiledMachine-977 — unit 21's tag-index loader fix: `load_extractors` registers an extractor module before it runs it

**Status:** CLOSED · rev-1 · 2026-12-13 · node a · Tier-1 · base dc630854 · streams tooling · order 32 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-977-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-977-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-977-deviation-1620.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-977-deviation-1620.md) | deviation | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-977-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-977-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-977-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-977-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-977-loader-brief.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-977-loader-brief.md) | journal | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dWellOiledMachine-21 (CLOSED, `db3975404`) added `tools/playbook/instruction_units.py` as a tag-index
extractor. The shared loader `tools/playbook/tag_index.py#load_extractors` runs the module without first
registering it in `sys.modules`, so the module's `@dataclass` raises inside `dataclasses` and every tag-index
read crashes at HEAD, `gov_record.py show` and `gov_record.py find` among them. This unit adds the one line
that registers the module, in the loader every extractor routes through.

## 2. Scope (IN)

- **S1** — The registration. `load_extractors` sets `sys.modules[spec.name] = mod` after
  `importlib.util.module_from_spec` and before `spec.loader.exec_module(mod)`, with a trailing comment saying
  why. Observed by AC1, AC2.
- **S2** — The bound. The unit's commit touches `tools/playbook/tag_index.py` and no other path under
  `tools/`. Observed by AC3.

## 3. Non-goals (OUT)

- No change to `tools/memory-tree/record_find.py` or to the served view's record scan. Its cost is a
  separate defect (§8).
- No change to `tools/playbook/instruction_units.py`: its `@dataclass` is legal Python, and the loader is
  what breaks it.
- No edit to spec TOOL-dWellOiledMachine-21, which is CLOSED and frozen.
- No new suite case (§7).

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-21` — the `instruction_units` extractor and its two
  `tools/playbook/namespaces.toml` rows, committed at `db3975404`; without them no extractor carries a
  `@dataclass`, and AC1 has no red to observe

## 4. Design

One line in the shared loader. A `@dataclass` under `from __future__ import annotations` resolves its
string annotations through `sys.modules[cls.__module__]` while the class body runs. A module that
`exec_module` runs unregistered is absent from `sys.modules`, so that lookup returns `None`. Registering the
module under its spec name, `tag_extractor_<module>`, before `exec_module` is the import system's own
order, and it fixes every extractor at once rather than one module.

The patch, applied as it stands (`git apply --check` exits 0 at `dc6308540`, PINNED 2026-12-13):

```diff
--- a/tools/playbook/tag_index.py
+++ b/tools/playbook/tag_index.py
@@ -244,6 +244,7 @@ def load_extractors(namespaces, registry_dir) -> dict:
             if spec is None or not src.is_file():
                 raise TagError(f"extractor {name}: no module {src.as_posix()}")
             mod = importlib.util.module_from_spec(spec)
+            sys.modules[spec.name] = mod  # a @dataclass resolves its module through sys.modules at exec
             spec.loader.exec_module(mod)
         fn = getattr(mod, fn_name, None)
         if not callable(fn):
```

### Evidence

- The loader builds the spec as `tag_extractor_<module>` at `tools/playbook/tag_index.py@0f5eff45:243` and
  runs `spec.loader.exec_module(mod)` at `tools/playbook/tag_index.py@0f5eff45:247` with no registration
  between them.
- `tools/playbook/instruction_units.py` opens `from __future__ import annotations` at
  `tools/playbook/instruction_units.py@b12f5505:119` and declares `@dataclass(frozen=True)` at
  `tools/playbook/instruction_units.py@b12f5505:279`.
- Two registry rows name the extractor: `instruction_units:extract_unit` at
  `tools/playbook/namespaces.toml@62b450cf:36` and `instruction_units:extract_repo` at
  `tools/playbook/namespaces.toml@62b450cf:116`.
- At HEAD `dc6308540`, AC1's probe raised `AttributeError: 'NoneType' object has no attribute '__dict__'`
  from `dataclasses` (PINNED 2026-12-13). Against a scratch copy of `tag_index.py` with the patch applied, it
  printed the three keys AC1 names (PINNED 2026-12-13).
- The loader has two callers, `tools/playbook/tag_index.py#derive_context` and
  `tools/playbook/overlay_rows.py@a0cd76bf:429`, so the fix in the loader covers both.
- Unit 34's builder observed the crash through `gov_record.py show TOOL-dWellOiledMachine-34` in run
  wf_9c9b7cbd-244 (PINNED 2026-12-13). With the fix applied in memory, `show` then ran past a 900 s timeout
  inside `record_find.scan_records` (PINNED 2026-12-13), which is why no criterion runs `show` or `find`.

### Inventory

The unit mints no named identifier. The module name `tag_extractor_<module>` already exists at
`tools/playbook/tag_index.py@0f5eff45:243`.

### Files touched (estimate)

- `tools/playbook/tag_index.py`

## 5. Production-readiness checklist

- security — N/A: no write path or surface changes, and the loaded modules are the registry's own.
- perf / scale — one dictionary assignment per extractor module loaded.
- error / empty / loading states — a module that raises during `exec_module` stays in `sys.modules` under
  its `tag_extractor_` name until the process exits. The loader raises in that case anyway, so no caller
  reads it.
- observability — N/A: the crash becomes a successful load, and nothing new prints.
- risks — a second `load_extractors` call in one process re-runs the module and replaces the entry, which is
  what it does today without the entry.
- testing — AC1 to AC3. No suite case is added (§7).
- migration — N/A: no stored data. The tag index's cached rows are keyed by extractor version, which this
  unit does not change.
- user docs — N/A: no user-facing change. The commands that crashed return to their documented behaviour.

## 6. Acceptance criteria

- **AC1** — When the probe below runs from the repository root, it calls `load_extractors` over the
  `tools/playbook/namespaces.toml` rows whose extractor is in `instruction_units`, and it prints
  `['instruction_units:extract_repo', 'instruction_units:extract_unit', 'tag_index:extract_citations']`.
  Red when: the registration line is absent or follows `exec_module`, and the call raises
  `AttributeError: 'NoneType' object has no attribute '__dict__'`.
  figure: the three keys are DERIVED by the probe at run time from `namespaces.toml` plus the loader's
  built-in citations extractor, and were PINNED 2026-12-13 against the patched scratch copy.

  ```sh
  python -c "import sys, pathlib; sys.path.insert(0, 'tools/playbook'); import tag_index as t; p = pathlib.Path('tools/playbook'); rows = [r for r in t.read_namespaces(p / 'namespaces.toml') if r['extractor'].startswith('instruction_units:')]; print(sorted(t.load_extractors(rows, p)))"
  ```

- **AC2** — When `grep -n -A1 'sys.modules\[spec.name\] = mod' tools/playbook/tag_index.py` runs, it prints
  exactly one match, and the line after it is `spec.loader.exec_module(mod)`.
  Red when: the registration is missing, duplicated, or placed after `exec_module`.
- **AC3** — When `git show --name-only --format= <unit commit> -- tools/` runs on this unit's build commit,
  it prints `tools/playbook/tag_index.py` and no other path.
  Red when: the commit touches `record_find.py`, `instruction_units.py` or any other file under `tools/`.

## 7. Gates

`policy fixtures` · `install-prefix self-test` · `check-wiring self-test` · `push-main self-test` · `settings-merge selftest` · `lexicon naming predicates` · `build-index selftest` · `corpus-ids selftest` · `gotchas selftest` · `row-grammar selftest` · `backlog migration selftest` · `check-arms selftest` · `routed-commits selftest` · `playbook render selftest` · `code record` · `recall floor` · `recall floor arms` · `spec-tokens self-test` · `chain-packet self-test` · `dead-path carriers self-test` · `python resolver (behaviour + inline parity + idiom ban)` · `run-gates gov canary` · `govkit acceptance matrix` · `kit-placeholders self-test` · `foreign-prefix parity (every self-test at three prefixes)` · `leak shapes (every leftover ends within its bound)` · `memory-recall kit selftest` · `run-gates canary` · `run-gates evidence`

The list is every leg `python tools/check-spec-tokens.py --legs-for tools/playbook/tag_index.py` printed
at `dc6308540` (PINNED 2026-12-13). `policy fixtures` is the one leg whose guard names the file itself; the
rest trip through the broad guards `tools/` and `tools/playbook/`.

No suite gains a case, so this unit declares no `New arm:` line. AC1's direct probe stands alone: it is red
at HEAD and green after the patch, and a pass runs it without a suite.

## 8. Open questions

none. The record scan's cost, `record_find.scan_records` running past 900 s (PINNED 2026-12-13) under `gov_record.py show`
(PINNED 2026-12-13), is out of scope: it is a separate defect, and this unit does not touch it.

## 9. Revision log

- rev-1 · 2026-12-13 · initial draft. The defect is TOOL-dWellOiledMachine-21's, CLOSED at rev-6, and this
  unit carries its repair: the write gate refused a fix pass on unit 21's files (run wf_bbafaff2-d0c), so the
  build adopted the fix by the brief 2026-12-13-prompt-TOOL-dWellOiledMachine-977-loader-brief.

## 10. Reuse audit

The defect is TOOL-dWellOiledMachine-21's, and this unit carries its repair. The seam extended in place is
`tools/playbook/tag_index.py#load_extractors`, the one loader every extractor and both its callers route
through. Registering a module in `sys.modules` before `exec_module` is the standard library's documented
order for importing a source file directly, and the repository already spells it inline in loaders such as
`tools/govkit/govkit.py@150df66e:137` and `tools/govkit/steps/conf_pins_to_ledger.py@3f2c3ea1:68`. No shared helper exists to call
instead, and one line does not warrant extracting one. The probe
`python tools/codebase-map/reuse_lookup.py "register a dynamically loaded module in sys.modules before exec_module"`
ranked `before`, `load` and `load_conf` first; none loads a module from a file.

Recall terms used: `python tools/codebase-map/reuse_lookup.py "register a dynamically loaded module in
sys.modules before exec_module"`, `grep -rn "sys.modules\[.*\] = " tools/ --include=*.py`
