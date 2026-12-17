# TOOL-dLinkedLibrary-25 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-25
**Caused-by:** TOOL-dLinkedLibrary-25

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-04 from
base `31450a001`, each a run of the criterion's own command at the worktree root or a fixture under
the run's scratch directory. S3 and S4 landed in the records commit
`ed387fcd104d0ac9cbe0d7749f2ff89547645c8e` (`Pass: none`), which AC4 to AC6 read; every other item
lands in the pass commit. Every line marked OWED is the main loop's at the close.

**Evidences:** TOOL-dLinkedLibrary-25
- AC1 — `gen_map.py --check` — before the README joined the artifacts' render it printed `STALE:` for `memory/map/README.md` and exited 1; after `--write` it exits 0, and `grep -cE "(^|[^/])codebase-map/" memory/map/README.md` prints `0` (DERIVED at the pass). OWED: the `codebase-map coverage + freshness` leg at the close.
- AC2 — `STALE:` — with the README's first `tools/codebase-map/` turned back into `codebase-map/`, `python tools/codebase-map/gen_map.py --check` exited 1 printing `STALE:` and the README's path, and `--write` restored it byte for byte (`cmp` silent). OWED: the `New arm:` in `tools/codebase-map/selftest.py#test_remedy_paths_are_real`, seen RED by the main loop with `_artifacts()`'s README entry removed, and the `codebase-map kit selftest` leg, at the close.
- AC3 — `BACKLOG_MODE` — `sed -n 1,30p tools/memory-tree/backlog.py` carries no "SHIPS DARK" (`grep -c` prints `0`, DERIVED at the pass) and names `BACKLOG_MODE`, its blank or absent reading `shards`, and `.memory-tree.conf.example` as the shipped value.
- AC4 — `## DEPL` — in records commit `ed387fcd1` the awk count over `## DEPL` to `## TOOL` prints `0`, and the headings read PLAY line 8, KICK line 30, DEPL line 36, TOOL line 53 (DERIVED at the pass), DEPL below KICK and above TOOL.
- AC5 — `1f80ac23` — the diff against `git show 1f80ac23:memory/DECISIONS.md`'s rows prints ten changed lines (DERIVED at the pass), the five surplus rows and their re-keyed twins `-5b`, `-6b`, `-1b`, `-1c`, `-1d`, each pair differing only in the id's suffix, which the transform asserted row by row; no row lost.
- AC6 — `duplicates   : 0` — `python tools/memory-tree/row_grammar.py --report` prints `duplicates   : 0`; `grep -vc '^#' memory/project/row-duplicates.txt` prints `0`; `grep -c "the three are rows" .memory-tree.conf` prints `0` (each DERIVED at the pass).
- AC7 — `security model` — `grep -n "security model"` over `tools/memory-tree/SPEC-TEMPLATE.template.md` and `memory/TEMPLATE-SPEC.md` prints one identical line in each naming the §5 `security` row, and `grep -c "decision log"` prints `0` in both (DERIVED at the pass). OWED: the `kit/dogfood doc parity` leg at the close.
- AC8 — `gen_build_index.py --check` — the loop over every `memory/builds/*/README.md` carrying `status:` printed nothing, since none of their builds holds a parsed spec header (DERIVED at the pass), so no README key was removed; `python tools/memory-tree/gen_build_index.py --write` ran over the staged pass without the "Delete the 'status:' key" refusal. TOOL-dLinkedLibrary-53 plants this criterion's failing case.
- AC9 — `source_cited_ids_resolving_to_no_record` — the grep prints line 14 of both the template and `memory/guides/ANNOTATION-STYLE.md`, inside `## A1`, naming it and `open_asks_cited_by_product_source`, the render differing from its template only in the header and footer lines it always did (DERIVED at the pass). OWED: the `kit/dogfood doc parity` leg at the close.
- AC10 — `kind: class` — `gotchas.py --check` over a scratch repository holding a copy of `memory/gotchas/` plus one `kind: note` record exited 1 printing the record's path and the remedy `kind: class` with `No machine gate.`; over the tree it exits 0; `grep "record(s):" memory/gotchas/INDEX.md` prints a summary line with no `note` count; `grep -c "kind: note" tools/memory-tree/check-memory-hygiene.test.sh` prints `0` (DERIVED at the pass), the `treader-quote` fixture now `kind: class` closing with `No machine gate.`. OWED: the `New arm:` in `tools/memory-tree/gotchas.py#cmd_selftest` "a `kind: note` record is refused", seen RED by the main loop with `parse_front_matter`'s `note` refusal removed and `note` restored to `KINDS`, and the `gotchas selftest` and `memory-hygiene self-test` legs, at the close.
