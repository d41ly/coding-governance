# TOOL-dSteadyHold-7 — the drift-audit selftest green: the gate-health fixture copies every module build_records.py imports

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-dQuietDisk-48

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 TOOL-dSteadyHold-11 |
| [2026-12-23-build-TOOL-dSteadyHold-7-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-7-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-7-deviation-24.md](../build/2026-12-23-build-TOOL-dSteadyHold-7-deviation-24.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-7-2-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-7-2-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-7-3-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-7-3-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-7-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-7-fold.md) | research | — |
| [2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md) | diff-review | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 reds ten drift-audit selftest checks at dcfa9270, all in the five
`--gate-health --fixture` cases. Each case's scratch repository holds a typed list of memory-tree modules,
and `build_records.py` now imports `record_causes`, which the list lacks. This unit derives the copied set
from the module's own imports, so the next import cannot red the fixture.

## 2. Scope (IN)

The held-step log is `held_drift-audit_selftest.txt` under the build's scratch `jobs/` folder, read at
writing time. Its ten failures are PINNED to that log.

- **S1** — `run_gate_health_fixture` in `tools/drift-audit/drift_report.py` copies into its scratch
  repository's `memory-tree/` folder every module `import_walk.derive_module_closure` returns for
  `build_records.py` over that kit's directory, in place of the typed tuple of five names. It loads
  `import_walk` through `load_memory_tree`, the one loader drift reads memory-tree modules by.
  Observed by AC1.
- **S2** — The ten checks go green with S1: `reads every case as planted` and the `prints` check, for
  each of `differs`, `lower`, `short`, `write` and `held`. Each case's subprocess fails at
  `build_records.py` line 242, `from record_causes import ACT_RE`, with `ModuleNotFoundError: No module
  named 'record_causes'`. Observed by AC2.
- **S3** — A closure the walk cannot read, a module that does not parse, is a refusal of the fixture
  naming the module, exit 2 as `run_gate_health_fixture` exits where no factory resolves. Observed by AC3.

## 3. Non-goals (OUT)

- The other drift-audit arms the log prints green.
- `build_records.py`'s imports, which are that module's to choose.
- A dynamic or computed import, which `import_walk` states it does not see; `build_records.py` makes
  none at module level.

### Edges

none

## 4. Design

The fixture in `tools/drift-audit/drift_report.py@929b016e4e30`, at `def run_gate_health_fixture`,
writes `drift_report.py` and the tuple `("backlog.py", "build_records.py", "design_lib.py",
"id_grammar.py", "tree_lib.py")` into a scratch repository, then runs the mode there as a subprocess.
`build_records.py@d031be55bc90:242` gained `from record_causes import ACT_RE` for
`TOOL-dWellOiledMachine-35`, so the subprocess dies at import in every case. The tuple was a second
answer to the question "what does `build_records.py` import", and it went stale at the first new import.

`import_walk.derive_module_closure(path, dirs)`, lifted for the tag index's extractor versions
(`tools/memory-tree/import_walk.py@c3821cf5d35b`), returns the sorted paths of a module and of every
module its static imports reach under `dirs`. Run over `build_records.py` at writing time, it returns 27
memory-tree modules, `record_causes.py` among them. The walk includes imports nested in functions,
which is the right population: a lazy import runs the moment the fixture reaches its function. Copying
the closure costs bytes, not processes.

S3 keeps the fixture's refusal shape. A closure the walk cannot read is the fixture failing to build,
which is not the case being judged.

### Files touched (estimate)

- `tools/drift-audit/drift_report.py`
- `memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-7-1-acceptance-ledger.md`, the
  acceptance ledger that evidences a closed unit's criteria

### Alternatives rejected

- Adding `record_causes.py` to the tuple. It mends this instance and leaves the class open for the next
  import, the outcome the charter's gate-the-class rule refuses.
- Copying the whole memory-tree directory. It copies the kit's fixtures and caches too, and hides
  whether the factory's closure is what a mode needs.

## 5. Production-readiness checklist

- security — N/A: the fixture copies kit modules into its own temporary repository.
- perf / scale — the copy grows from five modules to the closure's 27 at writing time, a DERIVED count.
- error / empty / loading states — S3: a closure that does not read is a named refusal, exit 2.
- observability — the refusal names the module the walk could not read.
- risks — a module the closure misses through a computed import; `import_walk` states that limit.
- testing — AC1 to AC3 are direct runs of the fixture's own cases.
- migration — N/A: no stored shape changes.
- user docs — N/A: no adopter-facing behaviour changes.

## 6. Acceptance criteria

- **AC1** — When `drift_report.py --gate-health --fixture differs --selection <empty file>` runs, the
  scratch repository's `memory-tree/` folder holds `record_causes.py` and each module
  `derive_module_closure` names.
  Red when: the typed tuple of five names returns.
- **AC2** — When `drift_report.py --gate-health --fixture held --selection <empty file>` runs, it exits
  0 and prints `gate-health fixture held ok`, as the selftest's arm reads it.
  Red when: `record_causes.py` is left out of the copy.
- **AC3** — When the fixture runs over a memory-tree copy holding a module that does not parse, it
  exits 2 naming that module.
  Red when: the walk's `SyntaxError` escapes as a traceback.
  fixture: a scratch copy of the kit with one planted unparsable module the closure reaches.

## 7. Gates

`drift-audit selftest` · `drift-audit records` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

The close runs the bar once. The acceptance ledger in §4's files touched trips the guards of the last two
legs. The drift-audit selftest is a held suite: it runs only on the owner's typed `slow suites:`, and
until then it is named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.
- rev-2 · 2026-12-23 · §4 · §7 · the fold of `2026-12-23-prompt-TOOL-dSteadyHold-7-fold`, folding
  `2026-12-23-build-TOOL-dSteadyHold-7-deviation-24` (§4: the acceptance ledger joins Files touched).
  §7 names the two recall-floor legs that path trips.

## 10. Reuse audit

The seam is `import_walk.derive_module_closure`, the closure the tag index and recall already derive
versions from, reached through `load_memory_tree`. Beyond it, no existing seam fits: no other helper
answers which modules a module imports.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
