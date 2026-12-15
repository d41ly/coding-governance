# TOOL-dLinkedLibrary-13 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-13
**Caused-by:** TOOL-dLinkedLibrary-13

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-05 from
base `47598c5ce7feaf718cb5896059e684524f03f592`, each a run of the criterion's own command at the
worktree root, or of `tools/memory-tree/research_returns.py#run_fixture`, which composes its case's
repository under the system temp directory. Every line marked OWED is the main loop's at the close,
as are the legs of the spec's Gates section that this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-13
- AC1 — `read_declared_kind` — `research_returns.py --fixture --plant kind-line` printed `PASS`: the kind read on line 5, nothing inside a fence or past `BIND_HEAD_LINES`, and two lines read as a reason naming line 5 and line 7 (DERIVED from the fixture's run). OWED: the `New arm:` case seen RED at the close, and `build-index selftest` run whole there.
- AC2 — `read_research_returns` — the `select` case printed `PASS`: the returns declaring the kind alone, each with build `fRet`, its date and its H1 text, the unmarked design record and the log record left out (DERIVED from the fixture's run); over gov's tree the selector returned every backfilled return (DERIVED by `--population HEAD` at the pass). OWED: the `New arm:` case at the close.
- AC3 — `design-unmarked` — that case and `instruments-unmarked` each printed one `(d)` finding naming its planted path and `PASS`, and `--fixture` with no plant exited 0 printing `PASS`; with `tools/memory-tree/research_returns.py#scan_predicate_population` stubbed empty in a scratch probe, `design-unmarked` printed `FAIL` (DERIVED from the builder's probe). OWED: the `New arm:` RED-first observation at the close on the HEAD module.
- AC4 — `marker-on-journal` — that case, `instruments-marked` and `kind-unregistered` each printed one finding of arm (a), (b) and (c) in turn naming its path, and `PASS` (DERIVED from the fixture's run). OWED: the `New arm:` cases at the close.
- AC5 — `not-backfilled` — that case printed one `(d)` finding reading `not backfilled` and `PASS`; `cutoff-blank` printed `research-return: dated arm off — RESEARCH_RETURN_CUTOFF is blank`, no finding, and `PASS` (DERIVED from the fixture's run). OWED: the `New arm:` cases at the close.
- AC6 — `backfill` — that case printed `PASS`: its first run printed the three unmarked returns and `backfilled 3`, `git diff --numstat` read two added lines and none removed per file, the instruments record and a head-window record unchanged with the latter listed `not backfilled`, and the second run printed `backfilled 0` (DERIVED from the fixture's run). OWED: the `New arm:` case at the close.
- AC7 — `record_kinds.py --check` — the `research-return` row was appended to `tools/memory-tree/record-kinds.toml` by hand in the `gotcha` row's shape, its purpose citing the layer-memory record's `research return` row by `git grep -n` at the pass, and `record_kinds.py --write` re-rendered the view, which then read the row (DERIVED by the writer at the pass); `research_returns.py --check` exited 0 over the tree after the backfill (DERIVED by the CLI at the pass). OWED: `record_kinds.py --check`, the `record-kinds` leg, and `memory hygiene` at the close.
- AC8 — `--population 1b759b620` — printed `research returns at 1b759b620: 72 files in 10 builds` (DERIVED by the CLI at the pass; the figure PINNED by the clause).
- AC9 — `missing 0` — `--backfill` wrote every record the predicate selects at the pass, each path inside the dispatch's declared set and each file two added lines and none removed, and a second run printed `backfilled 0` (DERIVED by the CLI at the pass). OWED: `--population 1b759b620 --missing` and the `git grep -c "^kind: research-return$"` total, read at the pass commit, since `--missing` reads the HEAD blobs.
- AC10 — `build-index VERDICT — research-return` — the `host` case printed `PASS`: `gen_build_index.py --check` in its rendered tree exited 0 with no such heading, and with the `marker-on-journal` plant printed the heading, the `(a)` finding and no drift, and exited 1 (DERIVED from the fixture's run). OWED: the `New arm:` case at the close.
