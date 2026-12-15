# TOOL-dLinkedLibrary-106 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-106
**Caused-by:** TOOL-dLinkedLibrary-106

No merge bar, no self-test suite and no gate leg ran in this pass except `lexicon naming predicates`,
the one leg the builder's role admits: `python tools/lexicon/lexicon.py` once, and `gotchas.py --observe`
for its one class, which runs that leg clean and planted. The harness's task overrides the brief's leave
to observe all ten. The probes ran on 2026-12-06 from base `792fb8118c7fc89a17d3db3b10e5431e74da8294`, rev-2
of the spec: `gotchas.py --check` and `--report` at the worktree root, the `git grep` and `git ls-files`
counts the criteria spell, `git apply --check` of the ten plants against the base, and a probe of the new
`not-records` glob through `tools/memory-tree/record_kinds.py#read_not_record_globs` and
`tools/memory-tree/record_kinds.py#check_glob_path` over the tracked plants. The S1 and S2 populations
were re-derived with the module's `extract_gated_scope` read from `165108ea`, the read the spec's
figures name, over the records at the base, and they match the spec and the `gate:` lines written:
10 leg-named, 39 naming a script one leg runs, 9 naming a script several legs run (PINNED, DERIVED).
Every line marked OWED is the main loop's at the close, as are the legs of the spec's Gates section.

**Evidences:** TOOL-dLinkedLibrary-106
- AC1 — `python tools/memory-tree/gotchas.py --check` — exits 0 at the pass tip (DERIVED); `git grep -l "^observed: refused" -- memory/gotchas/` lists 1 of the 10 classes (DERIVED), `naming-leg-grades-what-python-named`, observed `refused` by `lexicon naming predicates`, and no class reads `passed`. `git ls-files -- 'memory/gotchas/*.patch'` lists the 10 plants (DERIVED), one per class of the population table, flat, and `git ls-files -- 'memory/gotchas/*/*'` lists none (DERIVED). The `memory/gotchas/*.patch` glob admits each of the 10 plants and no nested path (DERIVED by the probe above). `python tools/lexicon/lexicon.py` exits 0 and prints no `UNDECLARED EXTENSIONS` line, `.patch=dark` in its coverage. OWED: `python tools/memory-tree/gotchas.py --observe --all` at the close, which runs the other nine legs (PINNED in the spec's population table) clean and planted and writes their `observed:` lines, after which the `git grep` lists all ten; a plant that cannot be made to fail its leg leaves its class `partly-gated` with the reason `--observe` prints, and the close says so. OWED: `python tools/memory-tree/record_kinds.py --check` and its `homeless records` line ending `· 0 homeless`, refused to this role as the `record-kinds` leg.
- AC2 — `python tools/memory-tree/gotchas.py --report` — its `gate status` line reads `gated 1 · partly-gated 48 · ungated 137` at the pass tip (DERIVED), each of the 39 S2 classes listed `partly-gated` with the reason `no tracked plant`, and `git grep -c "^gate: " -- memory/gotchas/` totals 49 (DERIVED): 10 S1 and 39 S2 lines, with the body line of `name-search-resolves-a-namesake` that opened `gate:` rewrapped so its prose stays word for word. No class whose script several legs run carries `gate:`. OWED: the `gated 10` count, after the close's `--observe --all`.
- AC3 — `git grep -l "^shape: syntactic" -- memory/gotchas/` — lists 17 records (DERIVED), each named with its reason in the pass commit's body; `python tools/memory-tree/gotchas.py --check` prints no `class fields:` line at the pass tip.
