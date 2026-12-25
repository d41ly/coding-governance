# Fix record — dBridgedDrive: the closing review's round 1

**Serves:** research TOOL-dBridgedDrive-1
**Caused-by:** 2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round1

## The brief

### Goal
The four items of the closing review's round 1, `memory/builds/dBridgedDrive/reviews/2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round1.md`, are fixed as its Fix paragraphs say, each with its own arm.

### Items
1. H1: the tag index's conf key names the kit path. `tools/playbook/tag_index.py#derive_conf_key` takes the kit path `derive_context` derives, and `read_live_versions` passes the same value for each worktree, so an index built by a kit outside the repository is never served to a normal caller. No build or read of the index gains a refusal. `gov_tag.py --fixture` gains a case that builds with an absolute kit first, then with the relative one over the same index, and resolves a tag of `practices.toml`.
2. M1: `tools/lib/rel_path.py#scan_bare_calls` clears a block's call only where the block's text, CR stripped, is the canonical text read from its own file. Any other marked block's call is a hit. In part 3e the plant that owes one call in the block holds the real block, and a new plant holds the block with its `try` removed and owes exit 1.
3. M2: `scan_bare_calls` raises `OSError`, naming the module's directory and the root, where the prefix it leaves out is outside the root, as `region.py#scan_census` does. Part 2u gains that row beside `region`.
4. M3: part 2u runs its whole outside-the-root table a second time under a `relpath` that answers a path led by two dots, and the adopter's `KIT_REL` lines the same way. `cat README.md` under the real `relpath` is the positive control.
5. The bug classes the review names gain what it says to add: `content-key-omits-a-supplied-input` and `path-identity-compared-by-its-spelling` under `memory/gotchas/`.

### Acceptance
Item 1: the new fixture case is red on the code of `f8b48c9747` and green on the fix, and every key `--gc` derives for a live worktree is one a build in it writes. Item 2: the block without its `try` exits 1, and the tree reads clean with the calls of all eight copies in the block. Item 3: the new row answers `OSError`, where `f8b48c9747` answers two hits. Item 4: each caller's row is red with its two-dot test removed. Item 5: `gotchas.py --write` leaves nothing to render.

### Gates
`lexicon naming predicates` is the builder's. The new leg, the full bar and every seen-red line are the main loop's. The held resolver suite is not started: its arms run from their own lines in a scratch file.

### Non-goals
Finding 4, which was refuted; the region census's own site in the held suite; a refusal in `build_index`, `build_overlay` or `load_view`, since `tools/runtime/selftest.py` builds a clone's index from a registry outside it; any other caller's answer.

### Limitations
- The eight copies of the block stay one text, so the block itself does not change unless all eight do.
- A change to the spec's own contract, such as what the conf key names, is written as a deviation record of the build.
- No suite under `tools/unattended/` runs, and no held suite runs without the owner's typed `slow suites:`.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen`.
- The commit re-derives what it stales: the codebase map, the indexes, and the acceptance ledger's own lines.
