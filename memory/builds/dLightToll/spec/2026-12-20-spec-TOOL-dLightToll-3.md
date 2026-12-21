# TOOL-dLightToll-3 — the index writer computes each conf, module, import walk and region answer once per run

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-1 · base 5de5f342 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-1-agent-ledger.md) | log | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-baseline.md](../build/2026-12-20-build-TOOL-dLightToll-1-baseline.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-1-timings.md](../build/2026-12-20-build-TOOL-dLightToll-1-timings.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-build-TOOL-dLightToll-3-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLightToll-3-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dLightToll-3-deviation-5.md](../build/2026-12-20-build-TOOL-dLightToll-3-deviation-5.md) | deviation | — |
| [2026-12-20-build-TOOL-dLightToll-3-widen-4.md](../build/2026-12-20-build-TOOL-dLightToll-3-widen-4.md) | widen | — |
| [2026-12-20-prompt-TOOL-dLightToll-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-brief.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-prompt-TOOL-dLightToll-1-fold.md](../prompts/2026-12-20-prompt-TOOL-dLightToll-1-fold.md) | research | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |
| [2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md](../reviews/2026-12-20-review-TOOL-dLightToll-1-closing-diff-round1.md) | diff-review | TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6 |

<!-- /gen:spec-records -->

## 1. Goal

One index run asks the same questions thousands of times and runs independent child processes one
after another. Each answer is computed once per process, and the independent children run side by
side, with the same artifacts, the same stderr and the same refusals.

## 2. Scope (IN)

- **S1** — In `tools/memory-tree/id_grammar.py`, `repo_root` and `load_sibling` answer once per
  process, and `derive_slug_grammar` answers a root it has already answered without resolving a
  path. Every answer it keeps sits in `_slug_cache`, so clearing that dict still clears all of them.
  Observed by AC1 and AC2.
- **S2** — `read_slug_policy` starts its three policy reads together and consumes them in today's
  order, so the record and the fallback line are the ones printed today. The reader-coverage scan of
  `tools/policy/check_policy.py` still finds all three keys. Observed by AC3 and AC4.
- **S3** — `tools/memory-tree/import_walk.py` gets `scan_static_names`, which reads a module's static
  imports off its statements alone, once per source text. `derive_module_closure` reads it in place
  of `scan_imports`. Observed by AC5.
- **S4** — `apply_region` in `tools/memory-tree/gen_build_index.py` splices a region directly where
  each marker occurs exactly once and is a whole line, and calls `set_region` for anything else.
  Observed by AC6.
- **S5** — `signal_spec_status` in `tools/drift-audit/drift_report.py` runs one `git grep` per
  distinct live spec id, side by side, and reads the results in today's spec order. Observed by AC7.
- **S6** — The whole render is unchanged, and its time before and after is recorded in this build's
  `build/` folder. Observed by AC8.

## 3. Non-goals (OUT)

- No store on disk and no key: every answer here lives and dies with its process.
- No edit inside the `region_py` block of `tools/memory-tree/tree_lib.py`. It is a gated copy, and
  `set_region` stays the contract the splice is measured against.
- No change to `scan_imports` or `derive_import_closure`. `tools/playbook/check_layers.py` and
  `tools/run-gates/py_reads.py` need the line numbers and the dynamic rows.
- No edit to `tools/policy/`, to `read_policy_value`, or to the other callers of `_marker_index`.
  So the last sentence of `read_policy_value`'s docstring, that each caller passes the key as a
  literal first argument, no longer holds for `tools/memory-tree/id_grammar.py`, whose S2 call passes
  a loop name. A comment at that call says how the policy kit's scan finds the three keys.
- No batching of the spec ids into one `git grep -e`: §4 says why.
- The roster scan is TOOL-dLightToll-2's, and the chain history read is TOOL-dLightToll-1's.

## 4. Design

### What one run pays today

Counted over one in-process `gen_build_index.py --check` on node d, PINNED on 2026-12-20 at 2807755708
with sibling sessions loading the machine. AC8 re-derives the total.

| Call | Calls | Seconds |
|---|---|---|
| `derive_slug_grammar` | 52304 | 10.6 |
| `repo_root` | 7643 | 2.4 |
| `load_sibling` | 1413 | 0.3 |
| `read_slug_policy` | 1 | 1.8 |
| `scan_imports` | 54 | 1.8 |
| `signal_spec_status` | 1 | 3.2 |
| `apply_region` | 4346 | 0.9 |

The rows nest: `derive_slug_grammar` contains the policy read and its own `repo_root` calls. It has a
cache already, but its key is `str(base.resolve())`
(`tools/memory-tree/id_grammar.py@d5560e1d:409`), so every hit resolves a path first.

### The grammar's caches (S1)

`repo_root` and `load_sibling` each get `@functools.lru_cache(maxsize=None)`, the decorator
`tools/memory-tree/deviation_join.py` already uses. `repo_root` depends on this file's location alone.
An `lru_cache` keeps no exception, so a refusal is asked again.

`derive_slug_grammar` looks up the root as it was asked before it resolves anything:

```python
    asked = None if root is None else os.path.abspath(root)
    if asked in _slug_cache:
        return _slug_cache[asked]
```

The resolved key stays, as the second lookup, so two spellings of one root share one grammar. Both
keys are written on a miss, and the asked key is written on a resolved hit. `os.path.abspath` carries
the working directory, so a relative root asked from two directories is two keys. Both keys go into
`_slug_cache` because `run_flip_probe` moves a clone's policy inside one process and clears that dict
by name. A separate dict would survive the clear and answer with the old grammar.

### The policy reads (S2)

```python
    asked = {}
    try:
        load_sibling("backlog")
        with ThreadPoolExecutor(3) as pool:
            for key in ("builds.slug-words", "builds.slug-style", "builds.slug-date"):
                asked[key] = pool.submit(tree_lib.read_policy_value, key, root)
        for key, got in asked.items():
            vals[key] = got.result()
```

The two `except` arms stay as they are. `key` names the first refused read in the old order, which is
what the fallback line prints.

Two details are load-bearing, and the prototype in the baseline record has neither:

- **The keys are a one-line tuple in a `for` statement.** `scan_reader_keys` finds a key by the
  spelling of the call that passes it, and `tools/memory-tree/id_grammar.py` is the one scanned Python
  file that spells these three. Its `FOR_BINDING` shape reads this loop. The prototype's comprehension
  over `SLUG_DEFAULTS` was run through the scan on 2026-12-20 and it found `builds.slug-words` alone,
  so `policy check` would red on the other two.
- **`backlog` is imported on the calling thread first.** `read_policy_value` imports it inside the
  worker, and a worker that waits on an import lock the caller holds never returns. `backlog` derives
  no grammar at import (`tools/memory-tree/backlog.py#LateSlugPattern`), so the call cannot come from
  inside its own import.

One thing changes and prints nothing: after a first refused read, the other two children have still run.

### The import walk (S3)

`scan_static_names(source, path)` returns a tuple of first names. It parses `source` and visits
statements through the fields `body`, `handlers`, `orelse`, `finalbody` and `cases`. An import is a
statement, and no expression can hold a statement, so the expressions are never visited. It skips a
relative import, as `scan_imports` does. `derive_module_closure` opens and reads the file itself and
passes the text in, so an unreadable or unparsable module raises what it raises today. The memo is
keyed on the text, so a module edited while the process runs is walked again.

Run over every tracked `*.py` on 2026-12-20, the two functions gave the same static first names for
346 modules of 346.

### The direct splice (S4)

`apply_region` builds the body as today, then:

```python
    if readme_text.count(mark_open) == 1 == readme_text.count(mark_close) \
            and mark_open not in body and mark_close not in body:
        o, c = f"\n{readme_text}".find(f"\n{mark_open}\n"), readme_text.find(f"\n{mark_close}\n")
        if 0 <= o < c:
            return readme_text[:o + len(mark_open) + 1] + body + readme_text[c + 1:]
```

`set_region` refuses a line that only begins with a marker, a second pair, a reversed pair and a body
line that begins with a marker. One occurrence each, both whole lines and in order, with neither
marker in the body, leaves none of those possible. The rest falls through to `set_region`, whose
answer or `RegionError` is unchanged: a trailing CR, a close on an unterminated last line, or a marker
quoted in prose. On 2026-12-20, 4280 regions of 4346 took the splice.

### The greps (S5)

The loop of `signal_spec_status` splits in two. The first pass reads each spec head, counts `checked`
and `unkeyed`, and submits one grep for an id not yet submitted. The second pass walks the kept rows
in the same order and reads each id's result. The pool is a `with` block of 8 workers, so no thread
outlives the call. The comments above the grep move with it unchanged.

### What stays unproven by the bar

No leg asserts that an answer is computed once. A later edit that loses a cache costs time and reds
only the arms §6 names.

### Inventory

`scan_static_names` is the one new definition. It passes `lexicon.py --suggest` in cell `py.function`.

### Rollout

`id_grammar.py` and `import_walk.py` sit in the import closure of the tag index and of the leg
readers, so the first run on each node after this lands parses every row again. That run is the cold
one the brief's limitations allow. The two kit versions are minted by the lander, not here.

### Files touched (estimate)

- `tools/memory-tree/id_grammar.py`
- `tools/memory-tree/import_walk.py`
- `tools/memory-tree/gen_build_index.py`
- `tools/memory-tree/marker-contract.test.sh`
- `tools/drift-audit/drift_report.py`
- `tools/drift-audit/selftest.py`
- `memory/map/generated/symbols.json`

### Alternatives rejected

- One `git grep` carrying every id. Each hit line would have to be matched back to its ids under `-w`
  in Python, which is a second copy of git's word rule.
- One child process reading three policy keys. `policy.py get` takes one key, and its kit is outside
  this build's files.

## 5. Acceptance criteria

- **AC1** — When a `python -c` probe in `tools/memory-tree` calls `derive_slug_grammar` once each with
  `None`, the root as `str` and the root as `pathlib.Path`, then wraps `pathlib.Path.resolve` in a
  counter and makes the same three calls again, the counter reads 0 and the three answers are one
  object. The same probe over the file at base counts above 0.
  Red when: a hit resolves a path before it looks the root up, or a spelling gets its own grammar.
- **AC2** — When a probe derives the grammar of a fixture repository, rewrites
  `RECALL_NODE_TAG_CLASS` in its `.memory-tree.conf`, calls `_slug_cache.clear()` and derives again,
  the second grammar's `node` is the new class.
  Red when: an answer is kept outside `_slug_cache`, where the clear does not reach it.
- **AC3** — When a probe replaces `tree_lib.read_policy_value` with a stub that sleeps, longest for
  `builds.slug-words`, `read_slug_policy` returns the record and fallback line the base's function
  returns, in four cases: three values, a `ValueError` on the last two keys, a `ValueError` on all
  three and a `LookupError`. The second case names `builds.slug-style`. The stub saw more than one
  call in flight.
  Red when: results are read in completion order, or the reads run one at a time.
- **AC4** — When a probe prints the keys `check_policy.scan_reader_keys` finds that begin
  `builds.slug-`, it prints `builds.slug-date`, `builds.slug-style` and `builds.slug-words`.
  Red when: the pool is fed a key by a spelling no `READER_SHAPES` row reads, as the prototype's was.
- **AC5** — When a probe compares `scan_static_names` with the static first names of `scan_imports`
  for every path `git ls-files '*.py'` prints, the sets are equal for all of them and the count
  compared is above 0. A second `derive_module_closure` of one module calls `ast.parse` 0 times, and
  the same call after that module gained an import of a sibling holds the sibling.
  Red when: a statement field is left out, or the memo is keyed on the path alone.
  figure: the count compared is DERIVED at observation time.
- **AC6** — When a probe builds random documents from the marker lines, a marker with a trailing CR, a
  space or text, a marker inside prose, and plain lines, with random bodies, `apply_region` equals the
  base's `apply_region` on each, the `Problem` text included. At least 1000 of them take the splice.
  Red when: the single-occurrence test is dropped, so a malformed or second marker is spliced past.
- **AC7** — When a probe runs the base's `signal_spec_status` and this one over the same tree, the two
  records are equal and `of` is above 0. A wrapper on `ctx.git.run` counts one `grep` per distinct id
  and more than one in flight.
  Red when: a result is joined to another spec's row, or the greps still run in turn.
  fixture: the base's code is `git show <base>:<path>`, executed as a module whose `__file__` is the
  live path, so both read one tree. This was run on 2026-12-20 and works.
- **AC8** — When a probe calls `plan(root, load_conf(root))` once with the unit's four product files
  and once with their bytes at the unit's parent commit, loaded as AC7 loads them, the two artifact
  dicts are equal, hold more than 0 entries, and came with the same stderr. Both wall times go into a
  record under `memory/builds/dLightToll/build/`.
  Red when: any artifact byte or stderr line differs, or the new run is not the faster one.
  cost: two renders, about a minute and a half at today's speed.
  figure: the times are DERIVED at observation time. One trial of this design on 2026-12-20 rendered
  3582 equal artifacts: 51.7 s at base and 33.6 s with it, both PINNED.

## 6. Gates

`memory hygiene` · `marker contracts` · `build-index selftest` · `drift-audit records` · `drift-audit selftest` · `policy check` · `policy fixtures` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `govkit selftest` · `tier2-review self-test`

New arm: tools/memory-tree/marker-contract.test.sh · covers AC6 · `apply_region` against `set_region`, bytes for an accepted document and refusal for a refused one, over a plain pair, a CR pair, a pair at the first line, a close on the last line, an empty region and a body quoting a marker; RED with the single-occurrence test dropped · none
New arm: tools/memory-tree/gen_build_index.py · covers AC2 AC3 AC5 · the cleared grammar, the refused second policy read and the static names of one planted module holding an import under each statement field; RED with the asked key in its own dict, the results read in completion order and `handlers` left out · none
New arm: tools/drift-audit/selftest.py · covers AC7 · two live specs, one cited by product source, its grep the slower one; RED with the results read in completion order · CHECK_FLOOR rises by the checks added

The last two arms live in self-tests that run only on the owner's typed `slow suites:` line, so each
is observed RED and GREEN by a direct check at the close and its suite run is named owed.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-20 · initial draft.
- rev-2 · 2026-12-20 · §3 · folds `2026-12-20-build-TOOL-dLightToll-3-deviation-5`: with
  `read_policy_value` untouched, its docstring's literal-key sentence no longer holds for
  `id_grammar.py`, and a comment at the S2 call says how the scan finds the keys.

## 9. Reuse audit

The seams are extended in place: `_slug_cache` in `tools/memory-tree/id_grammar.py`, `set_region` as
`apply_region`'s fallback, and `derive_module_closure`, whose callers already hold its answer in
`_LEG_CLOSURES` per process. For a shared per-process memo or a shared thread pool no existing seam
fits: `deviation_join.py` and `retrofit_progress.py` each use `functools.lru_cache` directly, and
`deviation_join.py` and `check_policy.py` each open their own `ThreadPoolExecutor`. The standard
library is the seam. The recall query surfaced no earlier ruling against a cache here. It did surface
the closure cost §4 states under Rollout, from the aPrunedIndex briefs.

Recall terms used: `gen_build_index id_grammar derive_slug_grammar import_walk closure cache apply_region set_region signal_spec_status grep policy read memo`
