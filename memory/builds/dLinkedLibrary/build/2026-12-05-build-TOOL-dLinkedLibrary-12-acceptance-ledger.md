# TOOL-dLinkedLibrary-12 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-12
**Caused-by:** TOOL-dLinkedLibrary-12

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. Its probes
ran on 2026-12-05 from base `040db143c25a8cf318f7222c0b270f44be295ea7`, each a run of the criterion's
own command at the worktree root, a call into the code changed, or a fixture repository composed by
`tools/memory-tree/annotations.py#build_scratch_tree` under the run's scratch directory. The pass
starts from the first pass's draft and brings it to rev-8: the selftest's scratch base is
`tools/memory-tree/history_store.py#build_scratch_dir`, and its plants add an untracked reader spelled
`{prefix}/`, a missing field and a resolved `{prefix}/` reader beside a bare one. The lexicon's
`--suggest` printed `OK` for each name §4's Inventory mints, and its `--list` names no offender in
the module. Every line marked OWED is the main loop's at the close, as are the `memory hygiene`,
`kit version markers`, `spec tokens (a spec's own names resolve)` and `cleanup posture (a tree
removal that swallows its error)` legs of §7.

**Evidences:** TOOL-dLinkedLibrary-12
- AC1 — `unread — bounded-fanout` — `python annotations.py check --only markers` from `tools/memory-tree` exited 0, printing `annotations: markers: unread — bounded-fanout: ...` once and `OK — 35 words outside memory/, each a registered row`; the §4 census command printed the same words once `gov:conf-allow-` is read as `conf-allow` and `root-fixture` is gone (35 members, DERIVED at the pass); the `^reader = ` grep piped through the `none|{prefix}/` filter printed nothing. OWED: `install-prefix (shipped surface)` over the registry, the module and the README at the close.
- AC2 — `unregistered gov: word planted-word` — over a fixture repository holding a clean `{prefix}/` row and a file whose second line carries the planted word, `check_marker_words` returned exit 1 and that line naming the file and line 2. OWED: the `New arm:` in `tools/memory-tree/annotations.py`, its `planted-word` plant seen RED by the main loop, at the close.
- AC3 — `never-written is registered and appears nowhere` — a fixture registry carrying a `never-written` row returned exit 1 and that line. OWED: the `never-written` plant of the same arm, seen RED, at the close.
- AC4 — `{prefix}/` — a fixture registry row whose reader is `src/gone.sh`, one whose reader is `{prefix}/p/gone.sh`, one whose kind is `other` and a second row for one word each returned exit 1 naming `row 1` or `row 2`, the reader as written; a `{prefix}/p/r.sh` row whose resolved path is tracked under the checkout's tool root returned exit 0. OWED: the arm's `untracked-bare-reader`, `untracked-prefix-reader`, `other-kind`, `duplicate` and `missing-field` plants, seen RED, at the close.
- AC5 — `memory/` — a fixture whose `memory/` record quotes the planted word returned exit 0; the same fixture with `MEMORY_ROOT=records` returned exit 1 naming the record, so the population, not the extractor, keeps the quote out. OWED: the arm's `quoted-word-counted` plant, seen RED, at the close.
- AC6 — `gov:root-fixture` — `git grep -n "gov:root-fixture" -- . ':!memory'` printed nothing; `.githooks/pre-commit`'s comment names no marker.
- AC7 — `load_tag_index` — the import grep printed nothing, and the `load_tag_index|MARKER_RE` grep printed one line, the call in `tools/memory-tree/annotations.py#check_marker_words`'s body; with `record_find.load_tag_index` patched to raise `FindError`, the arm returned exit 2 and one `refused` line.
- AC8 — `--census` — `python tools/lib/region.py --census | grep -F annotations.py` printed nothing.
- AC9 — `annotations.py` — the AC9 grep printed one line or more from each of `tools/memory-tree/kit.toml`, `help/tags.md` and `tools/memory-tree/README.md`. OWED: the `policy fixtures` leg `tools/memory-tree/kit.toml` trips, at the close.
