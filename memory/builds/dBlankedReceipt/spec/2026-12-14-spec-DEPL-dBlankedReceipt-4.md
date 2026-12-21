# DEPL-dBlankedReceipt-4 — arm 3e grades a missing or misspelled reader as missing, arms its undeclared-key branch, states what its reader check proves, records the owed writers grep, and holds the govkit selftest guard to its arms' inputs

**Status:** CLOSED · rev-3 · 2026-12-19 · node d · Tier-2 · base 85bb5374 · streams deployer · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-DEPL-dBlankedReceipt-4-1-acceptance-ledger.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-4-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-4-deviation-8.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-4-deviation-8.md) | deviation | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-4-deviation-9.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-4-deviation-9.md) | deviation | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-4-override-1.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-4-override-1.md) | override | — |
| [2026-12-14-build-DEPL-dBlankedReceipt-4-red-fix-1.md](../build/2026-12-14-build-DEPL-dBlankedReceipt-4-red-fix-1.md) | red-fix | — |
| [2026-12-15-build-DEPL-dBlankedReceipt-4-widen-3.md](../build/2026-12-15-build-DEPL-dBlankedReceipt-4-widen-3.md) | widen | — |
| [2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-agent-ledger.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2 DEPL-dBlankedReceipt-3 DEPL-dBlankedReceipt-5 DEPL-dBlankedReceipt-6 |
| [2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-1-runlog-ecf0239f.md) | log | DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2 DEPL-dBlankedReceipt-3 DEPL-dBlankedReceipt-5 DEPL-dBlankedReceipt-6 |
| [2026-12-19-build-DEPL-dBlankedReceipt-4-disposition-4.md](../build/2026-12-19-build-DEPL-dBlankedReceipt-4-disposition-4.md) | disposition | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-4-1-prompt-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-4-2-spec-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-4-3-prompt-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-4-4-spec-writer.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-4-spec-writer.md) | log | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-4-promotion-brief.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-promotion-brief.md) | research | — |
| [2026-12-14-prompt-DEPL-dBlankedReceipt-4-revision-brief.md](../prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-4-revision-brief.md) | research | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-4-5-prompt-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-4-5-prompt-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-4-6-spec-writer.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-4-6-spec-writer.md) | log | — |
| [2026-12-19-prompt-DEPL-dBlankedReceipt-4-fold.md](../prompts/2026-12-19-prompt-DEPL-dBlankedReceipt-4-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review of this build, round 1, confirmed one MEDIUM item and three LOW items against
DEPL-dBlankedReceipt-2's arm 3e. This unit closes all four. A cited reader that is missing, or is
cited under a misspelled kit segment, is reported `does not exist` instead of being counted ungraded.
The undeclared-key branch gets an arm that reaches it, the `DESCRIPTOR_KEYS` comment states what the
reader check proves, and the writers grep that spec 2 owed is run and recorded. It owns the brief's
D7 and its testing criterion T5.

Round 2 of that review confirmed one MEDIUM and one LOW item against DEPL-dBlankedReceipt-3's fix,
closed here at the class the skeptics named, D7's last two clauses. An arm derives every input the
selftest's run loads or names by a literal path and names each one the `govkit selftest` guard
misses. The comments and the runbook sentence that overstate the catalog join are corrected.

## 2. Scope (IN)

- **S1** — `check_descriptor_keys` in `tools/govkit/govkit.py` records each `(table, key)` pair its
  descriptor walk grades. The pairs are the carried set that S2 reads. Observed by AC1 and AC2.
- **S2** — The absent-kit skip is narrowed (review M1, ids 1, 4 and 6). A cited reader whose file
  does not exist is skipped into `ungraded` only when all three of these hold. Its top path below
  the tool root does not exist. The registry selfcheck loads names nothing at that top path. No
  walked descriptor carries the key at the table it is cited for. Every other missing reader is the
  finding `does not exist`. Observed by AC1, AC2, AC3 and AC4.
- **S3** — Selfcheck arm 3e's note names the skipped readers by the narrowed rule's terms. Observed
  by AC5.
- **S4** — `check_descriptor_key_arms` in `tools/govkit/selftest.py` gains the staged breaks of M1
  and L1: its `GOV_ROOT` call passes a list and asserts it comes back empty, and it holds the plants
  of AC1, AC2, AC3, AC4 and AC6. NOT OBSERVED by a criterion of this pass: it is a suite arm, declared
  under §7 and observed RED then GREEN by the main loop at the close.
- **S5** — `add_leg_reader` in `tools/govkit/selftest.py` gives a scratch gov the reader of its
  `[[gate_leg]]` keys, with every other reader `DESCRIPTOR_KEYS` cites under the run-gates kit. Each
  scratch-gov builder whose descriptor carries a `[[gate_leg]]` row and whose tree selfcheck grades
  calls it. Observed by AC7.
- **S6** — The comment above `DESCRIPTOR_KEYS` states that a key a table takes from a declared tuple
  is satisfied by that tuple's own quoted spelling, so for it the reader check proves less (review
  L2). Observed by AC8.
- **S7** — The writers-of-descriptor-keys grep that spec 2 §4 marked UNVERIFIED is run, and its
  commands and result are recorded in this unit's acceptance ledger (review L3). Observed by AC9.
- **S8** — Two live readings of the selftest's inputs, in `tools/govkit/selftest.py` (round 2, M1,
  ids 1 and 2). `scan_literal_inputs` reads the selftest's own source for every literal path join.
  `derive_loaded_inputs` reads every module the run registered from gov or from a gov copy. Observed
  by AC10, AC11 and AC12.
- **S9** — `derive_guard_misses` names each input that exists in gov and that the guard does not
  cover, through the runner's own guard predicate (round 2, M1). Observed by AC11 and AC12.
- **S10** — `check_selftest_guard_inputs`, a selftest arm called last in `main`, and `GOV_COPIES`,
  the gov-copy roots that `main` registers as it builds them (round 2, M1). Observed by AC13 for its
  wiring. Its arm is declared under §7 and observed RED then GREEN by the main loop at the close.
- **S11** — The `govkit selftest` guard in `tools/govkit/registry.toml` gains every input of S8's
  census that it misses, and its comment names the arm that holds it. `tools/gate-legs.json` is
  re-rendered, and `memory/guides/SESSION-KICKOFF.md`'s `last-audit` is re-stamped (round 2, M1).
  Observed by AC11 and AC13.
- **S12** — The two catalog-join comments in `tools/govkit/govkit.py`, and the sentence in
  `WIRE-INTO-PROJECT.md` that says the same, state what the join checks (round 2, L1, id 3). Observed
  by AC14.

## 3. Non-goals (OUT)

- The `gate_leg` key sets in `DESCRIPTOR_KEYS` and their join to leg_factory's catalogs. They are
  DEPL-dBlankedReceipt-3's.
- The review's left-shift gates. Making arm 3e fail on a non-empty ungraded list belongs to a later
  unit, because selfcheck cannot tell gov's own tree from a scratch gov (§4). Listing the
  undeclared-key `continue` as a fail branch of `harness arms (fail branches armed or pinned)` is out
  of scope too. So is a spec-token or memory-hygiene refusal of a CLOSED spec with an undischarged
  UNVERIFIED line.
- Excluding a key's own declaring line from the reader check. §4, Alternatives rejected, says why.
- Value grading, and any key added to or removed from a descriptor.
- Any write into an adopter repository, govkit blanking values at install, `check-receipt.py`'s role
  scope, and the install semantics of any other kit.
- Editing DEPL-dBlankedReceipt-2's CLOSED spec. Its UNVERIFIED writers line is discharged by this
  unit's ledger, not rewritten.
- Editing DEPL-dBlankedReceipt-3's CLOSED spec, whose summary and §4 data-model block carry the
  wording round 2's L1 corrects. A landed spec is a frozen record. The code comments and the runbook
  are the live statements, and §4 "The catalog-join wording" records the corrected one.
- The inputs of a child process the selftest spawns, and the gov copy's whole tree that selfcheck
  reads there. Selfcheck's own leg grades that tree.

### Edges

- **hands-off** external — the review's left-shift gates: a selfcheck red on a non-empty ungraded list
  over gov's own tree, the fail-branch listing in the harness-arms leg, and a refusal of a CLOSED spec
  whose UNVERIFIED line no ledger entry discharges. Each is left for a later build.
- **hands-off** external — round 2's left-shift gates: widening the guard arm of
  `tools/run-gates/py_reads.py` to follow a by-file load and a data file a suite reads, and the two
  bug-class checklist entries, a selftest guard that omits its arms' inputs and a comment that claims
  more coverage than its check. Each is left for a later build.

## 4. Design

### The defect, measured at `85bb5374`

`tools/govkit/govkit.py#check_descriptor_keys` resolves each cited reader and takes
`kit = rel.split("/", 1)[0]` (`tools/govkit/govkit.py@47261ce7:1890`). When
`<tool root>/<kit>` does not exist, it appends the path to `ungraded` and continues
(`tools/govkit/govkit.py@47261ce7:1891`-`1894`). Two readers pass that test without being in an
absent kit:

- A reader directly under the tool root. For `{prefix}/check-kit-placeholders.py`, `kit` is the file
  name, so the absent-kit test is the reader's own existence test.
- A misspelled kit segment. That segment never exists, even over gov's full tree.

Selfcheck arm 3e fails only on findings and notes the ungraded list
(`tools/govkit/govkit.py@47261ce7:2133`-`2139`). The selftest's LIVENESS call passes no list
(`tools/govkit/selftest.py@f4c660b0:1963`). Three probes at `85bb5374`, PINNED on 2026-12-14, each
printed no finding:

| Plant | `ungraded` printed |
|---|---|
| `adopt.argv` cited at `{prefix}/no-such-kit/x.py` | the one resolved no-such-kit path |
| `files.direction` cited at `{prefix}/no-such-kit/x.py` | the one resolved no-such-kit path |
| `adopt.why_no_adopter` and `files.placeholders` cited at `{prefix}/check-kit-placeholderz.py` | the one resolved misspelled tool-root path |

### What the tree can and cannot tell apart

The skip exists for the selftest's minimal scratch govs (deviation
`2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-5`). Such a tree holds govkit and one demo kit,
so the readers in the playbook, run-gates, loop and lib kits are absent from it, and so is the
tool-root `check-kit-placeholders.py`.

A misspelled segment and an absent kit look the same from inside one tree: the directory is missing
and the tree's registry names neither. So the skip cannot be narrowed by the reader path alone. The
review's cure narrows it by two facts the tree does hold:

- **The carried set.** A key that a walked descriptor carries is one that some reader in this tree
  must read. If its cited reader is missing, that is a finding, whatever the path looks like. Over
  gov, 188 of the 191 graded citations are carried. The three that are not, `files.direction`,
  `files.record` and `upgrade.reverted`, all cite readers in the govkit kit. PINNED on 2026-12-14 at
  `85bb5374` by a walk over the registry's descriptors.
- **The registry's names.** Gov's registry names every top path that a cited reader sits under. That
  is an `[[entry]]` descriptor path or an `[[exempt]]` path, resolved through
  `tools/govkit/govkit.py#resolve_prefix_token`: `govkit`, `lib` and `check-kit-placeholders.py` by
  exemption, and `playbook`, `run-gates` and `loop` by entry. This was measured by the same walk. A
  reader the registry names was expected in this tree, so its absence is a finding.

What stays skipped is a missing reader that this tree neither needs nor expects. In a scratch gov,
that is the readers of kits it does not hold. Over gov, it is only a misspelled segment cited for a
key no descriptor carries. Such a reader still prints in arm 3e's note, and the selftest's assertion
that the list is empty over gov reds on it.

### `check_descriptor_keys`, after this unit

The signature stays `check_descriptor_keys(root, descs, ungraded=None) -> tuple[list[str], int]`, so
selfcheck, the selftest and every probe keep their calls.

- The walk adds each graded `(table, key)` pair to a set, `carried`. The occurrence count and the
  findings are unchanged.
- Before the reader half, the function reads `load_registry(root)` and collects `named`. This is the
  set of first path segments below the tool root of every `[[entry]]` `descriptor` and every
  `[[exempt]]` `path`, each resolved through `resolve_prefix_token` against `derive_tool_root(root)`.
  A path outside the tool root contributes nothing.
- A reader is skipped into `ungraded` only when all three hold: `<tool root>/<top>` does not exist,
  `<top>` is not in `named`, and `(table, key)` is not in `carried`. `<top>` is
  `rel.split("/", 1)[0]` as now. For a tool-root reader, that is the file name. Otherwise the reader
  is read, and a missing file is the existing finding
  `DESCRIPTOR_KEYS table <table> key '<key>': its reader <path> does not exist`.
- The skip is decided per citation. The same reader path can be graded for one key and skipped for
  another. It is appended to `ungraded` once, as now.

The docstring's paragraph on absent kits is rewritten to state the three conditions.

### Selfcheck arm 3e's note

The note keeps its three counts. Its fourth clause, today `reader(s) of a kit absent from this tree
not graded`, becomes `reader(s) that no descriptor here carries a key for and no registry row
names, not graded`. It is still followed by `: ` and the paths when the count is not zero. Arm 3e
still fails only on findings, as §3 states.

### The scratch govs that carry `[[gate_leg]]` rows

The carried rule reds every scratch gov whose descriptor carries a `[[gate_leg]]` row while its tree
lacks the run-gates kit. Its `name`, `argv`, `guard` and `subject` keys cite
`{prefix}/run-gates/leg_factory.py`. These builders, measured at `85bb5374`, each run selfcheck over
such a tree and assert it green:

| Builder | Where | Selfcheck asserted green |
|---|---|---|
| `scratch_gov`, the convergence ratchet's | `tools/govkit/selftest.py@f4c660b0:8832` | `r0` at `:8895` |
| `scratch_gov`, the subject ratchet's | `tools/govkit/selftest.py@f4c660b0:10877` | `good` at `:10987`, and `rg`'s `selfcheck --write` from `:11373` |
| `build_scratch_gov_conf` | `tools/govkit/selftest.py@f4c660b0:11160` | its `run_in` calls from `:11217` |
| `a6_gov` | `tools/govkit/selftest.py@f4c660b0:19251` | `_g6ok` at `:19350` |

Each one gets the readers. The new module-level helper is
`add_leg_reader(g: pathlib.Path) -> str`. It copies each reader `DESCRIPTOR_KEYS` cites under the
run-gates kit from `KIT_DIRS["run-gates"]` to the same name under `g / PFX / KIT_NAMES["run-gates"]`:
`leg_factory.py`, `product_tests.py`, `remote_verdict.py` and `verdict_backends.py`. It reads the
list from `DESCRIPTOR_KEYS`. All are needed, because once `leg_factory.py` is copied the run-gates
directory exists, so arm 3e grades every reader cited under it. The helper returns the registry text
`[[exempt]]\npath = "{prefix}/<run-gates name>"\nwhy = "the reader of the fixture's gate_leg keys"\n`,
which each builder appends to the registry it writes. The `[[exempt]]` row keeps selfcheck's surface
arm from refusing an unclaimed tracked path, and it also puts `run-gates` in `named`.

The builder finds any further builder by listing every `[[gate_leg]]` plant in `selftest.py` and
keeping those whose tree a `selfcheck` run grades. `govkit.py` imports nothing from the run-gates
kit, so the copied files are read only as text by arm 3e. That no other selfcheck arm changes verdict
over these trees is UNVERIFIED. The close's run of `govkit selftest` observes it.

### The staged breaks in `check_descriptor_key_arms`

These arms are added after the existing AC5 block, with `DESCRIPTOR_KEYS` restored in a `finally` as
now:

- The LIVENESS call passes `u = []` and also asserts `u == []`.
- The adopt break cites `adopt.argv` at `{prefix}/no-such-kit/x.py`. It expects exactly one finding,
  which names `no-such-kit/x.py` and ends `does not exist`, and an empty list.
- The undeclared-reader break cites `files.direction` at `{prefix}/no-such-kit/x.py`. It expects no
  finding and a list holding the one resolved no-such-kit path. This pins that the skip still exists for a
  reader no descriptor needs and no registry row names.
- The tool-root break works in the gov copy. It renames `gcopy / PFX / "check-kit-placeholders.py"`
  aside, reads the copy's descriptors, and calls the function over the copy. It expects two findings,
  naming `why_no_adopter` and `placeholders`, each ending `does not exist`, and an empty list. Then,
  with `files.direction` also cited at `{prefix}/check-kit-placeholders.py`, it expects a third such
  finding and still an empty list. The file is restored before the arm continues.
- The table-valued break (review L1) plants `gaurd = {"argv": [], "why": "x"}` at the top of a deep
  copy of one descriptor and calls the function on that copy alone. It expects exactly one finding,
  naming `undeclared key 'gaurd'`.

### The comment above `DESCRIPTOR_KEYS`

The sentence that says the bare spelling makes the reader check find each key "quoted in its READER
and never in this declaration" is replaced. The new comment says:

- A key spelled bare here is quoted nowhere in this declaration, so the reader check finds it only
  where its reader quotes it.
- A table built from a declared tuple takes its keys from that tuple: `upgrade` from
  `upgrade_steps.STEP_KEYS`, `outcome.probe` from `OUTCOME_PROBE_KEYS`, and the fork-rule keys from
  `FORK_RULE_KEYS`. The tuple's own quoted spelling satisfies the reader check. For `must_exist`,
  `must_not_exist` and every `STEP_KEYS` key, that spelling is the only one
  (`tools/govkit/govkit.py@47261ce7:3862`, `tools/govkit/upgrade_steps.py@5a4cdd83:177`).
- For those keys, the check proves only that the cited file declares the key, not that it reads it,
  and only the descriptor walk grades them.

If DEPL-dBlankedReceipt-3 lands a table built from leg_factory's catalogs, the comment names it among
the tuple-built tables. The builder reads the declaration as it stands after that unit. The block's
closing sentence on `CATALOG_JOINS` is rewritten by S12, as §4 "The catalog-join wording" states.

### The writers grep owed by spec 2

Spec 2 §4 "Writers of descriptor keys" marked UNVERIFIED that no tool other than
`tools/loop/factories.py#write_hook` writes a descriptor key. Two greps answer it:

```bash
git grep -n -E 'kit\.toml' -- 'tools/*.py' 'tools/**/*.py' 'tools/*.sh' 'tools/**/*.sh' 'tools/*.js' 'tools/**/*.js' \
  | grep -E 'write_text|write_bytes|\.write\(|open\([^)]*, *.[wa]'
git grep -n -E 'render_row_after\(' -- tools | grep -v 'def render_row_after'
```

At `85bb5374`, PINNED on 2026-12-14, the first printed 66 lines in 13 files. Each writes a fixture
descriptor into a temporary tree: in-module self-tests, `tools/govkit/selftest.py` and the govkit
fixtures. The second catches a write whose path is joined on an earlier line. It printed 10 call
sites, all in `tools/loop/factories.py` (blob `e6ea8237`). Three of them write a kit descriptor:

| Writer | Rows | Keys written |
|---|---|---|
| `tools/loop/factories.py#write_command` | `[[command]]` | `verb`, `run` |
| `tools/loop/factories.py#write_hook` | `[[files]]` | `include`, `role`, `to` |
| `tools/loop/factories.py#write_hand_plant`, case `command-hand` | `[[command]]` | `verb`, `run` |

Each of those keys is declared under its table. The other seven write `scenarios.toml`, the roles
kit's `workflows.toml`, `loop.toml` or the policy catalogue, none of which is a descriptor. The
builder re-runs both greps at its commit and records the commands, the counts and this
classification in the acceptance ledger. Any hit that writes a key `DESCRIPTOR_KEYS` does not declare
is recorded as a finding of this unit.

### The selftest guard and its inputs (round 2, M1)

The `govkit selftest` leg is the `[[exempt_leg]]` row at `tools/govkit/registry.toml@2ede97be:846`,
and the runner reuses its verdict while nothing its guard names has moved. The catalog-join arm
matches the literal `name = "drift-audit wiring"` in drift-audit's `kit.toml`
(`tools/govkit/selftest.py@5a409dca:2200`-`2210`). The leg factory it loads imports `regen`
(`tools/run-gates/leg_factory.py@718872c3:65`) and `product_tests` (`:458`), and
`tools/lib/legacy_ledger.py` imports five lib siblings (`tools/lib/legacy_ledger.py@07dd80f8:58`-`62`).
None is in the guard. The class the skeptics named is a selftest guard that omits its arms' import
closure and fixtures, so the typed guard is held to the union of two live readings.

- `scan_literal_inputs(source: str) -> set[str]` reads the selftest's own source text. It returns the
  repo-relative path of every literal join. A kit join is `KIT_NAMES["<home>"]` or
  `KIT_DIRS["<home>"]` followed by one or more string-literal segments joined by `/`, mapped to
  `PFX + KIT_NAMES[<home>] + "/" + <segments>`. A root join is `GOV_ROOT` followed by the same, mapped
  to `<segments>`. The chain stops at the first segment that is not a string literal.
- `derive_loaded_inputs(modules: dict, roots: list) -> set[str]` walks `modules`, which is
  `sys.modules` at the call. It returns the path relative to its root of every module whose
  `__file__` lies under one of `roots`. Both sides are compared lexically after
  `os.path.normcase(os.path.abspath(...))`, never `resolve()`, because a gov copy is deleted by the
  time the arm runs. A module with no `__file__` contributes nothing.
- `GOV_COPIES: list[pathlib.Path]` is a module-level list. `main` appends the gov copy's root where
  it builds it with `shutil.copytree(GOV_ROOT, gcopy, ...)` (`tools/govkit/selftest.py@5a409dca:9322`).
  A module the run loads from that copy, such as `product_tests` imported by the copy's leg factory,
  then maps back to its gov path. The arm passes `[GOV_ROOT, *GOV_COPIES]` as `roots`.

**The runner's own predicate.** `derive_guard_misses(inputs: set, guard: list) -> list[str]`
returns, sorted, each input that names a file or directory under `GOV_ROOT` and that no guard entry
covers. It loads `{prefix}/<run-gates name>/precommit.py` through `load_catalog_module`. It resolves
the guard with that module's `derive_trigger`, the runner's `{prefix}` resolution, and tests each
input with its `check_guard_trips`, the runner's guard match, so no second spelling is written. An
input naming nothing in gov, such as a scratch destination, is skipped.

**The arm.** `check_selftest_guard_inputs() -> None` is called once, last in `main`, before its
closing `print()` (`tools/govkit/selftest.py@5a409dca:22484`), when every arm has run. It reads the
`govkit selftest` row of gov's manifest through `precommit.read_manifest`, then checks:

- LIVENESS: the scan of `selftest.py` returns a non-empty set holding drift-audit's `kit.toml`, and
  the loaded set holds the leg factory's `regen.py`.
- The union of both readings has no miss against the row's guard. A miss prints the path and the
  sentence `is an input of the govkit selftest and outside its guard`.
- Staged break: the guard with drift-audit's `kit.toml` and run-gates' `regen.py` removed names
  exactly those two.
- Staged break: a module whose `__file__` sits under a throwaway root maps to its relative path only
  when that root is among `roots`.

**The census, measured at `731f3499`.** PINNED on 2026-12-14 by a one-segment grep of `selftest.py`
for kit joins and root joins, and by probes that ran the catalog join, the leg factory's
`render_rows`, `load_kit_roster` and the precommit load, each diffing `sys.modules`. The guard
misses these inputs, each spelled through `{prefix}` unless it sits at the repo root:

| Reading | Inputs the guard misses |
|---|---|
| loaded, lib | `compare_base.py`, `coverage_join.py`, `resolve_bash.py`, `resolve_kit_dir.py`, `resolve_prefix_token.py`, `resolve_remote.py` |
| loaded, run-gates | `regen.py`, `product_tests.py`, and `precommit.py`, `held_halves.py`, `profile_bar.py`, which S9 itself loads |
| loaded, memory-tree | `id_grammar.py`, imported by the roles kit's `roles_lib.py` |
| scanned, drift-audit | `kit.toml`, `drift_signals.py` |
| scanned, workflows | `kit.toml`, `check_by_design_parity.py`, `check-verifier-fanout.sh`, `check-protocol-parity.test.sh` |
| scanned, memory-tree | `kit.toml`, `tree_lib.py`, `gen_build_index.py`, `kit-dogfood-parity.test.sh`, `check-verdict-epoch.test.sh`, `.memory-tree.conf.example` |
| scanned, playbook | `kit.toml`, `README.md`, `core-pending.txt` |
| scanned, run-gates | `kit.toml`, `run-gates.sh` |
| scanned, other kits | `unattended/kit.toml`, `process-monitor/kit.toml`, `pytest-parallel-guardrails/kit.toml`, `codebase-map/map_extractors.py`, `hooks/scratch-guard.js`, `memory-recall/recall-opened.js` |
| scanned, repo root | `AGENTS.md`, `WIRE-INTO-PROJECT.md`, `.governance/deploy.toml`, `.githooks/pre-push` |

Each of the 39 joins the guard as an exact path after the existing entries. The S7 comment at
`tools/govkit/registry.toml@2ede97be:863` becomes one comment above the entries outside
`{prefix}/govkit/`, naming them the run's inputs that `check_selftest_guard_inputs` holds.
`tools/gate-legs.json` is re-rendered by `leg_factory.py --write`, and
`memory/guides/SESSION-KICKOFF.md`'s `last-audit` moves in the same commit, its `watch:` line naming
the manifest. That no unprobed arm registers a further input is UNVERIFIED: the close's suite run
names any by path, and the cure is to add it.

### What the guard check does not check

- A path the selftest builds from a variable or an f-string, such as the `kit_rel` join in the
  `when`-forms arm. `CATALOG_JOINS`' `{prefix}` rows are reached by the loaded reading once loaded.
- A by-file load that never registers in `sys.modules`, such as the `render_playbook_parity` and
  `tree_lib_conf_parity` loads. Each is read only where it is spelled as a literal kit join.
- What a child process loads or reads, and the gov copy's tree as a whole.
- A literal join in a govkit module other than `selftest.py`.
- The reverse direction, a guard entry that no reading names.
- Whether an input moves the verdict: a literal join may name a file the arm only copies.
- A run without the held leg. A new input arrives by an edit to a guarded file, which re-runs it.

### The catalog-join wording (round 2, L1)

Both comments are DEPL-dBlankedReceipt-3's (`tools/govkit/govkit.py@1fd8a34e:3870`-`3871` and
`:3890`). `tools/govkit/selftest.py#derive_catalog_gaps` loops over every table a row names, so a
key missing from either `gate_leg` table is already a finding. Its docstring lists a catalog no row
names as unchecked. The corrected statements:

- Above `LEG_RENDERED_KEYS`: govkit selftest's catalog join reds when the factory's `KEY_ORDER` or
  `LEG_KEYS` holds a member that either table does not declare.
- In the `DESCRIPTOR_KEYS` block S6 rewrites: `CATALOG_JOINS` joins each reader catalog it lists to
  this table, and a reader catalog that no row lists is not joined.
- The runbook paragraph "Authoring a kit" (`WIRE-INTO-PROJECT.md@8001a785:231`-`233`) says that a
  table whose reader keeps its own key catalog is joined by `govkit selftest`. It becomes: a reader
  catalog that `CATALOG_JOINS` lists, such as the leg factory's `LEG_KEYS`, is joined to each table
  its row names, so a key added to it is declared there in the same change. A new reader catalog is
  joined only once its row is added to `CATALOG_JOINS`.

At `731f3499` a `git grep` for the two old phrasings over `tools`, `help` and the runbook finds only
the two `govkit.py` lines.

### What the arm does not check

- That a cited reader reads the key from that table. The reader check is a floor.
- A key built from a declared tuple. The tuple's own quoted spelling satisfies the reader check, and
  only the descriptor walk grades the key.
- A misspelled reader cited for a key no descriptor carries, in a tree whose registry does not name
  its segment. Arm 3e notes it and does not fail. Over gov, the selftest's empty-list assertion reds
  on it.
- Whether a scratch gov's registry describes the kits a real install holds.
- A value's type or shape, the registry, `steps.toml` and `deploy.toml`, as before.

### Inventory

| Minted | Kind | Cell |
|---|---|---|
| `add_leg_reader` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by `tools/lexicon/lexicon.py --suggest` |
| `carried`, `named` | locals of `check_descriptor_keys` | none declared for locals |
| `scan_literal_inputs` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by `tools/lexicon/lexicon.py --suggest` |
| `derive_loaded_inputs` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by the same |
| `derive_guard_misses` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by the same |
| `check_selftest_guard_inputs` | function in `tools/govkit/selftest.py` | `py.function`, answered OK by the same |
| `GOV_COPIES` | constant in `tools/govkit/selftest.py` | none declared for constants |

### Alternatives rejected

- **Grading every tool-root reader, the finder's fix for id 1, which the skeptic judged UNSOUND.**
  Every scratch gov lacks `check-kit-placeholders.py`, so every scratch gov's selfcheck would red.
- **The registry's names alone, with no carried set.** A misspelled segment cited for a carried key,
  such as the `adopt.argv` break, would still be skipped and counted ungraded. That fails D7.
- **The carried set alone, with no registry names.** A tool-root reader whose keys no descriptor
  carries would still be skipped over gov. That fails D7's tool-root half for any future such reader.
- **A declared list of gov's kit directories in govkit.py, to tell a known absent kit from a typo.**
  It is a second spelling of the population the registry owns, which the charter's one-fact rule
  refuses, and it would drift as kits are added.
- **Excluding a key's declaring line from the reader check, the review's other L2 fix.** Every
  `STEP_KEYS` key and `must_exist` and `must_not_exist` are quoted only at their declaration, so the
  check would red them all. Each would then need a reader that spells it, which is a redesign of the
  tuple-built tables that D7 does not ask for. D7 asks that the comment state what the check proves.
- **Making arm 3e fail on a non-empty ungraded list.** Selfcheck cannot tell gov's own tree from a
  scratch gov, whose list is legitimately non-empty. §3 lists it as a hand-off.
- **Round 2's finders' fix, the named files alone.** Judged INSTANCE-ONLY; the census found 27 more.
- **Generating the guard from the two readings.** The loaded reading exists only inside a selftest
  run, so every manifest render would need the slow suite.
- **A selfcheck or leg-factory check, or `py_reads.py`'s static walk.** None sees what the selftest
  loads by file or which literals it joins. Widening the walk is a §3 hand-off.
- **Planting into a fixture leg made in the gov copy.** It cures drift-audit's `kit.toml` alone.
- **`{prefix}/lib/` as one entry.** Exact paths keep the leg's reuse on an unrelated lib change, and
  a new sibling still reds the arm.
- **An audit hook on `open`.** `shutil.copytree` opens every file, so it would name the whole tree.

### Rollout

DEPL-dBlankedReceipt-3 edits the same two files, so this unit is ordered after it (`order 4`). The
narrowed skip and `add_leg_reader` land in one commit: either one alone reds the selftest's scratch
govs or leaves them unrepaired. S10's arm and S11's widening land in the same commit, with
`tools/gate-legs.json` re-rendered and the `last-audit` stamp moved. The arm without the widening
reds the selftest at the close, and the widening without the arm is held by nothing. The govkit version is not hand-bumped: the
lander mints it, as DEPL-dBlankedReceipt-3's rollout records.

### Files touched (estimate)

- `tools/govkit/govkit.py`: S1, S2, S3, S6, S12
- `tools/govkit/selftest.py`: S4, S5, S8, S9, S10
- `tools/govkit/registry.toml`: S11
- `tools/gate-legs.json`: S11, re-rendered by `leg_factory.py --write`
- `memory/guides/SESSION-KICKOFF.md`: its `watch:` line names `tools/gate-legs.json`, so its
  `last-audit` stamp moves in the same commit
- `WIRE-INTO-PROJECT.md`: S12
- `memory/map/generated/symbols.json`: re-rendered by `gen_map.py --write` in the same commit, naming
  the five new selftest functions that S5, S8, S9 and S10 mint

## 5. Production-readiness checklist

- security — no new write path or surface. The function reads the registry and reader files it
  already reads. `add_leg_reader` writes into a selftest's own temporary tree only. The guard arm
  writes nothing.
- perf / scale — one extra registry read per call and two set lookups per citation. That is
  milliseconds beside selfcheck's other arms. The guard arm is one regex pass and one `sys.modules`
  walk. The widening adds held-leg runs only.
- error / empty / loading states — a registry row with no `descriptor` or `path` contributes nothing
  to `named`. A citation that resolves outside the tool root has its first segment as `<top>`, as
  now.
- observability — every newly graded reader is the existing `does not exist` finding, naming the
  table, the key and the path. The note names each skipped path.
- risks — a scratch builder carrying `[[gate_leg]]` rows that §4 did not list reds the selftest at
  the close, naming `leg_factory.py does not exist`. The copied readers may change another selfcheck
  arm's verdict over a scratch gov: UNVERIFIED, observed by the close's suite run. An input of the
  run that §4's census did not probe reds the guard arm at the close, naming it. Loading
  `precommit.py` puts the run-gates directory on `sys.path` (`tools/run-gates/precommit.py@245c835e:45`);
  the arm runs last in `main`, so no later arm imports by bare name.
- testing — S4's arms in `check_descriptor_key_arms`, S10's arm, and the direct probes of §6.
- migration — none. selfcheck runs only in gov, and govkit ships to no target.
- user docs — the runbook paragraph at `WIRE-INTO-PROJECT.md` "Authoring a kit" changes by S12. Its
  statement that selfcheck checks each cited reader exists and spells its key is still true. No page
  under `help/` names `DESCRIPTOR_KEYS`, descriptor keys or `CATALOG_JOINS`, measured by `git grep` at
  `85bb5374` and, for `CATALOG_JOINS`, at `731f3499`.

## 6. Acceptance criteria

The commands run from the worktree root at the unit's commit, with these names set. `FIX` is a short
directory under `%TEMP%`, outside the worktree. `K <root> [<table> <key> <reader>]...` first cites
each listed key at the listed reader. It then prints the findings of `check_descriptor_keys` over
`<root>`, and a last line `graded <n> ungraded <list>`. It always imports the worktree's own
`govkit.py`.

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
FIX="$TEMP/dbr4"
K() { "$PY" - "$@" <<'EOF'
import pathlib, sys
sys.path.insert(0, "tools/govkit")
import govkit as g
root = pathlib.Path(sys.argv[1]).resolve()
plants = sys.argv[2:]
for i in range(0, len(plants), 3):
    g.DESCRIPTOR_KEYS[plants[i]][plants[i + 1]] = plants[i + 2]
descs = g.read_descriptors(root, g.load_registry(root), g.Report())
ungraded = []
found, graded = g.check_descriptor_keys(root, descs, ungraded)
print(*found, sep="\n")
print(f"graded {graded} ungraded {ungraded}")
EOF
}
git worktree add --detach "$FIX/del" HEAD && rm "$FIX/del/tools/check-kit-placeholders.py"
```

- **AC1** — When `K . adopt argv '{prefix}/no-such-kit/x.py'` runs, it prints exactly one finding,
  which opens `DESCRIPTOR_KEYS table adopt key 'argv': its reader`, names the resolved no-such-kit
  path and ends `does not exist`, and its last line ends `ungraded []`.
  Red when: the skip still keys on the missing kit directory alone, so no finding prints and the
  last line lists the resolved no-such-kit path as ungraded, as the base printed.
  figure: the base output PINNED on 2026-12-14 at `85bb5374`.
- **AC2** — When `K "$FIX/del"` runs, it prints exactly two findings, one for
  `table adopt key 'why_no_adopter'` and one for `table files key 'placeholders'`. Each names
  `tools/check-kit-placeholders.py` and ends `does not exist`. Its last line ends `ungraded []`.
  Red when: a tool-root reader's file name is taken as its kit, so the missing file is skipped and
  listed as ungraded with no finding.
  fixture: the `$FIX/del` worktree the setup block adds; the tree holds none today.
- **AC3** — When `K "$FIX/del" files direction '{prefix}/check-kit-placeholders.py'` runs, it prints
  AC2's two findings and a third for `table files key 'direction'` naming the same path and ending
  `does not exist`. Its last line ends `ungraded []`.
  Red when: the registry's names are not read, so a reader the `[[exempt]]` row names is skipped for
  a key no descriptor carries.
  fixture: the same `$FIX/del` worktree.
- **AC4** — When `K . files direction '{prefix}/no-such-kit/x.py'` runs, it prints no finding, and
  its last line's ungraded list holds exactly the resolved no-such-kit path, the tool root joined to
  that citation.
  Red when: the skip is deleted outright instead of narrowed, so a reader no descriptor needs and no
  registry row names is a finding, and every scratch gov that lacks the playbook kit reds.
- **AC5** — When `K .` runs, it prints no finding and its last line ends `ungraded []`. And
  `grep -n "no registry row names" tools/govkit/govkit.py` prints the arm 3e note line and no line
  holding `of a kit absent from this tree`.
  Red when: a reader is cited under a segment gov's registry does not name, for a key no descriptor
  carries, so the list comes back non-empty over gov.
- **AC6** — When a `python -` probe deep-copies the `settings-merge` descriptor from
  `read_descriptors` over `.`, sets its top-level `gaurd` to `{"argv": [], "why": "x"}`, and calls
  `check_descriptor_keys` on that copy alone, it prints `1` and one finding naming
  `entry 'settings-merge' table <top>: undeclared key 'gaurd'`.
  Red when: the `continue` after an undeclared key (`tools/govkit/govkit.py@47261ce7:1871`) is
  removed, so the value is walked as table `gaurd` and three findings print.
- **AC7** — When a `python -` probe imports the govkit selftest as a module, calls
  `add_leg_reader` on a fresh directory under `$FIX`, and compares the `leg_factory.py` it wrote
  under that directory's run-gates kit with gov's, it prints `True` and a returned row that opens
  `[[exempt]]` and names `{prefix}/run-gates`. And `grep -c "add_leg_reader(" tools/govkit/selftest.py`
  prints at least `5`: the definition and the four builders of §4.
  Red when: a builder that plants `[[gate_leg]]` rows and runs selfcheck does not call the helper,
  so its scratch gov reds naming `leg_factory.py does not exist`.
  figure: 5 PINNED at writing from §4's four builders measured at `85bb5374`. Any further builder the
  builder finds raises it, and the ledger records the count.
- **AC8** — When a `python -` probe prints the contiguous `#:` comment block directly above
  `DESCRIPTOR_KEYS: dict` in `tools/govkit/govkit.py`, the block names `STEP_KEYS`,
  `OUTCOME_PROBE_KEYS` and `FORK_RULE_KEYS` and the phrase `descriptor walk`. It holds no
  `never in this declaration`.
  Red when: the comment still says every key is found quoted in its reader and never in the
  declaration.
- **AC9** — When the two greps of §4 "The writers grep owed by spec 2" run at the unit's commit, the
  acceptance ledger's AC9 line records both commands, the count each printed, and every descriptor
  writer among the hits with the keys it writes. And a `python -` probe printing whether `verb` and
  `run` are in `DESCRIPTOR_KEYS["command"]`, and `include`, `role` and `to` in
  `DESCRIPTOR_KEYS["files"]`, prints `True`.
  Red when: a hit writes into a gov descriptor a key `DESCRIPTOR_KEYS` does not declare, or the
  ledger carries no AC9 line, which is the review's L3.
  figure: 66 and 10 PINNED on 2026-12-14 at `85bb5374`. The builder's counts are DERIVED at its
  commit.

The round-2 criteria run `python -` probes that open with this preamble, from the worktree root, with
`FIX` as above. `guard` is the `govkit selftest` row's guard as the manifest renders it.

```python
import json, os, pathlib, sys, types
sys.path.insert(0, "tools/govkit")
import selftest as st
gk = st.govkit_module()
src = pathlib.Path("tools/govkit/selftest.py").read_text(encoding="utf-8")
rows = json.loads(pathlib.Path("tools/gate-legs.json").read_text(encoding="utf-8"))
guard = next(r for r in rows if r["name"] == "govkit selftest")["guard"]
```

The AC12 probe, after the preamble:

```python
cut = [g for g in guard if not g.endswith(("/drift-audit/kit.toml", "/run-gates/regen.py"))]
ins = {"tools/drift-audit/kit.toml", "tools/run-gates/regen.py",
       "tools/memory-tree/gen_build_index.renamed.py"}
print(st.derive_guard_misses(ins, cut))
fix = pathlib.Path(os.environ["FIX"])
m = {"x": types.SimpleNamespace(__file__=str(fix / "tools" / "run-gates" / "x.py"))}
print(st.derive_loaded_inputs(m, [st.GOV_ROOT, fix]))
print(st.derive_loaded_inputs(m, [st.GOV_ROOT]))
```

- **AC10** — When the preamble prints `sorted(st.scan_literal_inputs(src))`, the list holds
  `tools/drift-audit/kit.toml`, `tools/workflows/kit.toml`, `tools/unattended/kit.toml`,
  `tools/memory-tree/tree_lib.py` and `.githooks/pre-push`. And
  `st.scan_literal_inputs('KIT_DIRS["lexicon"] / "lexicon.py"\nGOV_ROOT / "a" / "b"\n')` prints
  exactly `tools/lexicon/lexicon.py` and `a/b`.
  Red when: a join shape is not read, so a file an arm matches a literal in, such as drift-audit's
  `kit.toml`, never reaches the guard check.
  figure: 36 kit joins and 4 root joins, PINNED on 2026-12-14 at `731f3499` by a one-segment grep.
  The chain scan's count is DERIVED at the builder's commit and recorded in the ledger.
- **AC11** — When the preamble calls `st.derive_catalog_gaps(st.GOV_ROOT, gk.DESCRIPTOR_KEYS)`, then
  loads the leg factory with `st.load_catalog_module` and calls its `render_rows` over `st.GOV_ROOT`
  with gov's run-gates directory first on `sys.path`, then calls
  `st.load_kit_roster(st.KIT_DIRS["roles"])`, it prints
  `st.derive_guard_misses(st.scan_literal_inputs(src) | st.derive_loaded_inputs(sys.modules, [st.GOV_ROOT]), guard)`
  as `[]`. The loaded set it unions holds `tools/run-gates/regen.py`,
  `tools/run-gates/product_tests.py`, `tools/lib/resolve_remote.py` and
  `tools/memory-tree/id_grammar.py`.
  Red when: the guard is the one `731f3499` renders, so the list names drift-audit's `kit.toml`,
  `regen.py`, `product_tests.py`, the lib siblings `legacy_ledger.py` imports, and the rest of §4's
  census.
  figure: 39 misses PINNED on 2026-12-14 at `731f3499` by §4's census.
- **AC12** — When the preamble runs the AC12 probe below, its first line is a list of
  exactly `tools/drift-audit/kit.toml` and `tools/run-gates/regen.py`, without the renamed scratch
  name. Its
  second line is the stand-in module's path below `FIX`, mapped back to its gov spelling, and its
  third line is `set()`.
  Red when: the coverage test takes a bare prefix or misses the `{prefix}` token, an input naming no
  gov file is reported, or a module loaded from a gov copy is not mapped back, so `product_tests`
  loaded through the copy's leg factory goes unnamed.
  fixture: `FIX` exported to the probe; the module is a stand-in object, and no file is written.
- **AC13** — When `"$PY" tools/run-gates/leg_factory.py --check` runs, it prints its `fresh ·` line.
  And a `"$PY" -c` probe that parses the selftest module with `ast` prints `1` for the calls to
  `check_selftest_guard_inputs` in the body of `main`, and `1` for the calls to `GOV_COPIES.append`.
  And `grep -n "check_selftest_guard_inputs" tools/govkit/registry.toml` prints the guard's comment
  line.
  Red when: the registry row moves and the manifest is not re-rendered, so `--check` prints drift; or
  the arm is defined and never called; or the gov copy is never registered, so a module loaded from it
  is not read.
- **AC14** — When `grep -c "either table does not declare" tools/govkit/govkit.py` runs it prints `1`,
  and `grep -c "each reader catalog it lists" tools/govkit/govkit.py` prints `1`. And
  `grep -n "only once its row is added" WIRE-INTO-PROJECT.md` prints one line of the
  descriptor-authoring paragraph. And
  `git grep -n -e "neither table declares" -e "every reader's own key catalog" -- tools help WIRE-INTO-PROJECT.md`
  prints nothing.
  Red when: a comment still says the join reds only on a key neither table declares, or that it joins
  every reader's catalog, so the next author declares a leg key in one table, or adds a reader
  catalog, and trusts a join that is not there.

## 7. Gates

The close runs the plain bar once, after the last unit is terminal. No pass runs it, and no pass runs
a self-test suite: each criterion above is a probe of this unit's own code.

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `govkit selfcheck` · `govkit selftest` · `govkit acceptance matrix` · `govkit refusal join` · `policy fixtures` · `recall floor arms` · `kit epoch (shipped bytes move, the version moves)` · `kit version markers` · `govkit runbook parity` · `gate-leg conformance` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `recall floor`

`govkit selfcheck` runs arm 3e over gov and must stay green. `govkit selftest` holds S4, S5 and S10
and is a slow suite: its run is owed at the close and starts only on the owner's typed opt-in. The
legs after it are owed because their guards name a file of §4's estimate. Each self-test among them
runs outside any pass.

S7's acceptance ledger is a record under this build's `build/` folder, written by the builder, and
not a product path.

New arm: tools/govkit/selftest.py · covers AC1 AC2 AC3 AC4 AC5 AC6 · check_descriptor_key_arms plants a no-such-kit reader for a carried key, a missing tool-root reader in a gov copy, the same reader for an uncarried key, a no-such-kit reader for an uncarried key, and a table-valued undeclared key, and asserts gov's ungraded list empty; red with govkit.py's skip restored to the kit-directory test, and with the undeclared-key continue removed · none

The main loop observes the arm RED by a direct check. It runs the arm against a scratch copy of
`govkit.py` whose skip is restored to the base's kit-directory test, then again with the `continue`
removed. It observes the arm GREEN against the unit's `govkit.py`.

New arm: tools/govkit/selftest.py · covers AC10 AC11 AC12 · check_selftest_guard_inputs scans the selftest's source for literal joins, reads every module the run registered from gov or a gov copy, and asserts the govkit selftest guard covers each, with a guard missing drift-audit's kit.toml and run-gates' regen.py staged and a copy-rooted module mapped; red with the guard rendered at 731f3499 · none

The main loop observes this arm RED by a direct check. It calls the arm's functions with the guard of
the `govkit selftest` row in `git show 731f3499:tools/gate-legs.json`, and the misses name §4's
census. It observes the arm GREEN against the re-rendered manifest.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the promotion brief
  `2026-12-14-prompt-DEPL-dBlankedReceipt-4-promotion-brief`, closing review
  `2026-12-14-review-DEPL-dBlankedReceipt-2-closing-diff-round1` items M1, L1, L2 and L3, grounded at
  `85bb5374`. The review's composite M1 cure is taken with the registry's names as the "known kit"
  test. The scratch govs that carry `[[gate_leg]]` rows, which that cure reds, are repaired by
  `add_leg_reader`.
- rev-2 · 2026-12-14 · §1 §2 §3 §4 §5 §6 §7 · S8 S9 S10 S11 S12 · AC10 AC11 AC12 AC13 AC14 · folded
  the closing diff review `2026-12-14-review-DEPL-dBlankedReceipt-3-closing-diff-round2`, items M1
  (ids 1, 2) and L1 (id 3), at the class its skeptics named, grounded at `731f3499`. An arm holds the
  `govkit selftest` guard to the selftest's live inputs, the guard gains §4's 39-path census and the
  manifest is re-rendered. The catalog-join comments and the runbook sentence state what the join
  checks.
- rev-3 · 2026-12-19 · §2 S5 · §4 · §5 · folds `2026-12-14-build-DEPL-dBlankedReceipt-4-deviation-8`
  (additive): `add_leg_reader` copies every reader `DESCRIPTOR_KEYS` cites under the run-gates kit,
  not `leg_factory.py` alone; and `2026-12-14-build-DEPL-dBlankedReceipt-4-deviation-9` (editorial):
  Files touched lists the re-rendered `memory/map/generated/symbols.json`. No criterion moves.

## 10. Reuse audit

The seams extended, each read at `85bb5374`: `tools/govkit/govkit.py#check_descriptor_keys` and its
`ungraded` list, which this unit narrows rather than replaces; `tools/govkit/govkit.py#load_registry`
and `tools/govkit/govkit.py#resolve_prefix_token`, which supply `named`; selfcheck arm 3e's note; and
`tools/govkit/selftest.py#check_descriptor_key_arms`, whose in-process and gov-copy plant pattern the
new breaks follow. `add_leg_reader` follows the copy-beside-govkit pattern the scratch builders
already use for `adopters.toml` and `upgrade_steps.py`, and serves four builders, so it is one helper
rather than four copies. `python tools/codebase-map/reuse_lookup.py "skip a reader whose kit is absent
from the tree unless a descriptor needs it"` ranked name-stem helpers (`read_text`,
`resolve_kit_dir`, `kit_dir`, `skip`). None decides whether a cited reader is expected in a tree, so
no existing seam fits that predicate beyond the function itself. The recall probe returned the
deviation `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-5`, which admitted the skip this unit
narrows, and DEPL-aBenchedProbe-3's spec brief, which records that the selftest builds minimal
scratch govs and expects selfcheck green over them. That is the population §4's repair keeps green.

Round 2's seams, read at `731f3499`: `tools/run-gates/precommit.py#check_guard_trips`, the runner's
guard match, with `tools/run-gates/precommit.py#derive_trigger` and
`tools/run-gates/precommit.py#read_manifest`, called rather than spelled again; and
`tools/govkit/selftest.py#load_catalog_module`, which loads `precommit.py`.
`python tools/codebase-map/reuse_lookup.py "whether a leg's guard covers a path, exactly or under a
guard ending slash"` ranked `check_guard_trips` in `tools/memory-tree/design_lib.py` and in
`precommit.py`. design_lib's trips a declared directory symmetrically, which a guard check must not
do. No existing reader derives the modules a process loaded or a suite's literal joins, so for the
two readings no existing seam fits. The recall probe returned round 2's record and
KICK-dKeptSession-69 S9, which widened legs' guards by the static closure `py_reads.py` walks.

Recall terms used: `python tools/memory-recall/query.py "which unit graded a cited reader path as missing instead of skipping it as an absent kit in a scratch gov" --terms "absent kit reader skip ungraded scratch gov exempt registry misspelled segment tool root descriptor key"`

Recall terms used, round 2: `python tools/memory-recall/query.py "a selftest guard that omits a module its arms load by file or a kit file whose literal an arm matches" --terms "guard selftest import closure fixture kit.toml load_catalog_module sys.modules literal join reused verdict held leg"`
