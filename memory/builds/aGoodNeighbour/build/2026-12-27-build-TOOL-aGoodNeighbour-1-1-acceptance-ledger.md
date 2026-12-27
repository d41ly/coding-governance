# TOOL-aGoodNeighbour-1 — acceptance ledger

**Serves:** journal TOOL-aGoodNeighbour-1
**Made-by:** lease-aGoodNeighbour
**Caused-by:** TOOL-aGoodNeighbour-1

Every observation is of 2026-12-27 on node a. Each plant ran alone, in its own scratch repository. No self-test suite, no gate
and no bar ran: `tags bundle selftest`, which runs the new row beside the others, is owed, and so are the other legs of section 7.

**AC9 is owed.** Its two commands are the legs `tags (the resolver's checks)` and `recall floor`, which the builder's role may
not run, and the criterion reads the committed unit. The main loop runs them and adds the AC9 line below.

## The plant, red and green

`python tools/playbook/gov_tag.py --fixture --plant neighbour-kit`, over four states of `tools/playbook/tag_index.py`:

| State of the module | Exit | Steps that failed |
|---|---|---|
| the BASE bytes | 1 | 1, 2, 3, 4, 5 and 6 |
| this unit | 0 | none |
| this unit, every stored pair added to the live set of `remove_dead_versions` | 1 | 4: `three's version in 2 ledgers, then in 2` |
| this unit, the fallback of `resolve_extractor_module` taken from `KIT_DIR` again | 1 | 6: `12 ledger rows gone` |

Over the BASE bytes steps 1 to 4 each printed `next build parsed 2 blobs`, step 5 `12 ledger rows gone` and step 6
`16 ledger rows gone`. An earlier run over the BASE bytes, where step 4 edited `fixture_tags.py` in worktree `one`, printed
`two's next build parsed 0 blobs` and held there. Step 4 now edits `tree_lib.py`; deviation 2 says why. (PINNED, 2026-12-27)

**Evidences:** TOOL-aGoodNeighbour-1
- AC1 — `python tools/playbook/gov_tag.py --fixture --plant neighbour-kit` — exit 0; in steps 1 and 2 the next build of `one`,
  then of `two`, parsed 0 blobs and answered `practice.land` with 1 row. Red with the BASE module.
- AC2 — `neighbour-kit` — step 3 printed `memory-tree files equal, tag_index versions differ, one's next build parsed 0 blobs`.
  Red with the BASE module. (PINNED, 2026-12-27)
- AC3 — `tag_index:extract_citations` — step 4 printed `three's version in 2 ledgers, then in 0`. Red with every stored pair
  counted live.
- AC4 — `tag-index — collected nothing:` — steps 5 and 6 each printed one such line naming worktree `two`, the first with
  `no memory-tree kit holding tree_lib.py`, the second with the path of its `fixture_tags.py`; 0 ledger rows gone and 1 row
  answered in each. Step 5 is red with the BASE module, step 6 with it and with the old fallback alone.
- AC5 — `git show` — a probe ran the BASE bytes under the path of `tools/playbook/tag_index.py`: by `KIT_DIR` the two maps of 30
  extractors were equal. By the root git prints, the unit gave that same map with the kit started from `c:` and from `C:`; the
  BASE gave another version for all 30 from `c:`. (PINNED, 2026-12-27)
- AC6 — `python tools/playbook/gov_tag.py --fixture --plant <case>` — `two-versions`, `served-across`, `helper-edit`,
  `extractor-edit`, `outside-kit`, `gc-predates`, `dead-on-build`, `held-open` and `worktree-spelling` each exited 0.
- AC7 — `measure.py` — `wrong-now 0/30` for each of the 21 live worktrees that hold a registry, those whose memory-tree files
  differ from this one's among them. One more, with no registry, printed `no reg`. (PINNED, 2026-12-27)
- AC8 — `grep -c "memory-tree kit cannot be found" tools/playbook/README.md help/tags.md` — 1 in each; the grep for the old
  sentence in `tools/playbook/tag_index.py` printed 0.
