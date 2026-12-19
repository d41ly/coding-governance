# TOOL-dLinkedLibrary-39 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-39
**Caused-by:** TOOL-dLinkedLibrary-39

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. Its probes ran on
2026-12-07 from base `e249c12473cad3f44bbf972b28b955aa4efb3906`, at spec rev-3, each the criterion's own command
at the worktree root or the unit's own `--fixture` CLI, scratch repositories built by the kit's own scratch
directory. Every line marked OWED is the main loop's at the close, as are the legs of the spec's Gates section,
the `New arm:` arm's RED on its staged break, and the kit version moves the lander mints.

**Evidences:** TOOL-dLinkedLibrary-39
- AC1 — `proposed-unanchored` — `python tools/memory-tree/annotations.py --fixture --plant proposed-unanchored` exited 0 printing the proposal record's path at line 0 with `proposed alpha.1 · anchor gov:feature feature.alpha not yet in the tree`; `--plant accepted-unanchored`, the same part `alpha.1` accepted under the map, exited 1 naming `memory/map/features/alpha.1.reuse.toml` and `its accepted anchor gov:feature feature.alpha is carried by no line` (DERIVED by the criterion's own command, through `tools/memory-tree/annotations.py#check_feature_anchors`). OWED: the `New arm:` arm of `tools/memory-tree/annotations.py` observed RED with `proposed` entries graded in the entry direction, and the `--selftest` run of the plants.
- AC2 — `0 findings · 1 proposed awaiting an anchor` — the `proposed-unanchored` plant's summary line read `annotations: feature: 1 rows · 0 findings · 1 proposed awaiting an anchor` (DERIVED by the plant, through `tools/memory-tree/annotations.py#check_feature_anchors`). OWED: the same `New arm:` arm's RED, and the `--selftest` run of the plants.
- AC3 — `check --only feature` — `python tools/memory-tree/annotations.py check --only feature` at the pass tip printed `annotations: feature: unarmed: no anchor line outside memory/ and no reuse entry` and exited 0: the tree holds no proposal record and no part (DERIVED from `tools/memory-tree/reuse_entries.py#read_reuse_entries` at the pass).
- AC5 — `proposed` — `grep -n "proposed" help/annotations.md` found the `feature` arm's sentence that the entry-to-anchor direction binds an accepted entry only and lists and counts a proposed one, never red (DERIVED by the criterion's own command).

The plants' existing feature cases (`feature-joined`, `entry-no-anchor`, `feature-no-entry`, `feature-twice`, `feature-no-pack`) still held their wants by `tools/memory-tree/annotations.py#check_wants` over `tools/memory-tree/annotations.py#run_plant` in a direct probe. No new function name was minted, and `tools/lexicon/lexicon.py --check` answered OK.
