# TOOL-dLinkedLibrary-48 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-48
**Caused-by:** TOOL-dLinkedLibrary-48

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-05 from
base `47f4f453a5a0c5ff0632d1ad3476d9e2137f3569`, each a run of the criterion's own command at the
worktree root or a scratch probe that composed fixture repositories under the run's temp directory and
called `tools/memory-tree/annotations.py#check_marker_words` over them, the plants the `--selftest`
cases of `tools/memory-tree/annotations.py#run_selftest` now compose. Every line marked OWED is the main
loop's at the close, as are the legs of the spec's Gates section that this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-48
- AC1 — `python tools/memory-tree/annotations.py check --only markers` — run from the worktree root at the pass's edits it exited 0 and printed its `unread` notes and the OK line, and no `not installed` line and no `owned outside` line (DERIVED by the criterion's own command).
- AC2 — `not installed — fixed-verifiers:` — over a fixture tree holding the shipped registry, a tracked stub at the `one-extractor` row's reader carrying no word and a tracked file carrying the kit word, the check exited 0 printing a `not installed` line for every reader outside the memory-tree kit, the `fixed-verifiers` one among them, and the `owned outside` count line naming the `none` row and the stub's row (DERIVED from the builder's probe). OWED: the `New arm:` case `adopter-memory-tree-only`, seen RED at the close.
- AC3 — `never-written is registered and appears nowhere` — with a tracked scratch spec defining `TOOL-dLinkedLibrary-12` and a conf whose `FAMILIES` declares `TOOL`, the check exited 1 printing that line; with the row's owner `TOOL-dLinkedLibrary-48`, which no scratch spec defines, it exited 0 printing the `owned outside` count line (DERIVED from the builder's probe). OWED: the `New arm:` cases `never-written` and `never-written-elsewhere`, seen RED at the close.
- AC4 — `unregistered gov: word planted-word` — the AC2 tree plus a tracked file carrying the planted word, composed at run time, exited 1 printing that line (DERIVED from the builder's probe). OWED: the `New arm:` case `adopter-planted-word`, seen RED at the close.
- AC5 — `not installed — alpha-word:` — a well-formed untracked `{prefix}/probe/gone.sh` reader exited 0 printing that line; a reader climbing out by a `..` segment exited 1 printing `is not a path under the tool root`, as did an empty, an absolute and a backslash rest; an untracked repository-path reader exited 1 printing `is neither none nor a tracked path` (DERIVED from the builder's probe). OWED: the `New arm:` cases `untracked-prefix-reader` and `escaping-prefix-reader`, seen RED at the close, and `annotations.py --selftest` run whole at the close until the `annotations` leg of `TOOL-dLinkedLibrary-7` lands.
- AC6 — `git grep -n -e "not installed" -e "owned outside"` — over `tools/memory-tree/README.md` and `tools/memory-tree/annotations.py` at the pass's edits, each file printed at least one line (DERIVED by the criterion's own command). OWED: the `memory hygiene` and `spec tokens (a spec's own names resolve)` legs at the close.
