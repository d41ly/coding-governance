# TOOL-dLinkedLibrary-62 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-62
**Caused-by:** TOOL-dLinkedLibrary-62

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-05 from
base `336ea505073d36ef02fa9f094e0d56e0d973099b`, each a run of the criterion's own command at the
worktree root or a scratch probe that composed fixture repositories under the run's temp directory and
called `tools/memory-tree/annotations.py#check_marker_words` over them, the plants the two new cases of
`tools/memory-tree/annotations.py#run_selftest` compose. Every line marked OWED is the main loop's at
the close, as are the legs of the spec's Gates section that this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-62
- AC1 — `reader-gone` — over a tracked scratch spec defining `TOOL-dLinkedLibrary-12`, a conf whose `FAMILIES` declares `TOOL` and a row owned by it whose reader is the untracked `{prefix}/probe/gone.sh`, the check exited 1 printing `registry alpha-word: its reader {prefix}/probe/gone.sh is untracked and its owner TOOL-dLinkedLibrary-12 is a unit of this repository` and no `not installed — alpha-word` line (DERIVED from the builder's probe); the harness's `!` rule was probed to pass on an absent line and fail on a present one. OWED: the `New arm:` case `reader-gone`, seen RED at the close on the HEAD module, and `annotations.py --selftest` run whole at the close until the `annotations` leg of `TOOL-dLinkedLibrary-7` lands.
- AC2 — `reader-gone-elsewhere` — that row with its owner `TOOL-dLinkedLibrary-48`, which no scratch spec defines, exited 0 printing `not installed — alpha-word: {prefix}/probe/gone.sh`; the `untracked-prefix-reader` plant, with no scratch spec and no `families`, exited 0 printing the same line (DERIVED from the builder's probe); `annotations.py check` over gov's own tree exited 0 printing its OK line and no registry refusal (DERIVED by the CLI at the pass's edits). OWED: the `New arm:` case `reader-gone-elsewhere` seen RED at the close, and the `adopter-memory-tree-only` case observed by the `--selftest` run at the close.
- AC3 — `git grep -n "not installed"` — over `tools/memory-tree/README.md` and `tools/memory-tree/annotations.py` at the pass's edits, each prose sentence stating when a reader reads `not installed` names a row owned outside this repository, and `git grep -n "until .TOOL-dLinkedLibrary-62"` over the README printed nothing (DERIVED by the criterion's own commands). OWED: the `memory hygiene` and `spec tokens (a spec's own names resolve)` legs at the close.
