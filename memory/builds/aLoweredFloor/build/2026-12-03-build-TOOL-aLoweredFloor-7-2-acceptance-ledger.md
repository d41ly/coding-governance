# TOOL-aLoweredFloor-7 — the first proving run of each candidate leg: none can be proven

**Serves:** journal TOOL-aLoweredFloor-7
**Caused-by:** TOOL-aLoweredFloor-7

Run by the main loop on node a on 2026-12-03 at `26dd4fcf0`, each as `python tools/run-gates/py_reads.py --prove-paths <leg>` with no `paths` declared, in sequence. Another session's bar may have been running; no load was recorded. The outputs are too long to keep whole, so this record keeps each run's first line and its counts by gap kind, not the whole output AC9 asks for.

**Evidences:** TOOL-aLoweredFloor-7
- AC9 — `prove-paths: UNPROVEN` — every one of the 14 runs ended in that line. No row of `tools/gate-legs.json` declares `paths`, `tools/run-gates/paths-proof.txt` holds no row, and so no leg is keyed on a path set.

| Leg | Why it cannot prove | read gaps | list gaps | spawn gaps | First spawn outside the admitted forms |
|---|---|---|---|---|---|
| `tags (the resolver's checks)` | the leg exited 1 | 17688 | 20 | 412 | `git -C . remote` |
| `edges (every declared edge parses, is registered and resolves)` | a spawn outside the two admitted git forms | 17106 | 14 | 76 | `git -C . remote` |
| `edge cardinality (per source and per target, over the merged tree)` | a spawn outside the two admitted git forms | 33802 | 11 | 58 | `git -C . remote` |
| `python reads (a name never bound, an import outside its guard)` | a spawn outside the two admitted git forms | 277 | 2 | 2 | `git -C . ls-files -z -- *.py` |
| `record causes (causes and orphans over the legacy population)` | the leg exited 1 | 13493 | 6 | 53 | `git -C . remote` |
| `record-kinds` | the leg exited 1 | 2683 | 9 | 111 | `git -C . remote` |
| `writing practice (records and units)` | the leg exited 1 | 16814 | 5 | 48 | `git -C . remote` |
| `instruction render (one renderer of record)` | a spawn outside the two admitted git forms | 411 | 25 | 95 | `git -C . remote` |
| `product-test contract (tests.product)` | a spawn outside the two admitted git forms | 75 | 13 | 119 | `git -c core.quotepath=off ls-files -z -- *pyproject.toml` |
| `portability (a bare shell name launched)` | a spawn outside the two admitted git forms | 366 | 1 | 1 | `git ls-files -z -- *.py *.js` |
| `layer dependencies (the core never depends on an expansion)` | a spawn outside the two admitted git forms | 363 | 11 | 1 | `git -C . ls-files -z` |
| `portability (the interpreter floor, run for real)` | a spawn outside the two admitted git forms | 323 | 1 | 3 | `uv python find 3.15` |
| `one-owner` | a spawn outside the two admitted git forms | 16793 | 5 | 45 | `git -C . remote` |
| `runlog record schema` | a spawn outside the two admitted git forms | 272 | 5 | 29 | `git -C . remote` |

## The reading

Four legs exit 1 on this tree, and a red run is unproven whatever it read. The other ten each start a child the trace cannot follow: `git config`, `git remote`, `git rev-list`, `git log`, `git cat-file`, `git grep`, a `git ls-files` over a wildcard, or `bash`. The spec admits two git forms and nothing else, so a declared set for any of them would print a `spawn` gap on its second run. No second run was taken.

So the first population yields 0 proven legs of 14, against the spec's upper bound of 475.5 leg-seconds. The mechanism is built and off.

## What would change it

Admitting more git forms is a change to what counts as proof. `git config` and `git remote` read no tracked file, so admitting them loses no read. `git log`, `git rev-list`, `git cat-file` and a wildcard `ls-files` read history or the whole tree, and a leg that needs them reads more than a path set can name. That is the owner's decision, with this table as its evidence, and it is not taken here.
