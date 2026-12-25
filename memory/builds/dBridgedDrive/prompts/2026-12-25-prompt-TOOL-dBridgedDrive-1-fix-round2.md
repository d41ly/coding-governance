# Fix record — dBridgedDrive: the closing review's round 2

**Serves:** research TOOL-dBridgedDrive-1
**Caused-by:** 2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round2

## The brief

### Goal
The one item of the closing review's round 2, `memory/builds/dBridgedDrive/reviews/2026-12-25-review-TOOL-dBridgedDrive-1-diff-review-round2.md`, is fixed as its Fix paragraph says.

### Items
1. The `outside-kit` plant of `gov_tag.py --fixture` also counts the `tree_built` rows stored under the outside kit's digest, as the `two-versions` plant does. It reads both counts before `--gc` and requires each to be above zero, so an empty index never passes.

### Acceptance
The plant exits 0 on the shipped code. It exits 1 with the `tree_built` delete loop of `remove_dead_versions` taken out, where the plant of `65ad04c7b2` exits 0.

### Gates
`lexicon naming predicates` is the builder's. The seen-red line and the full bar are the main loop's.

### Non-goals
Any change to `remove_dead_versions` or to another plant; anything round 1 settled.

### Limitations
- The change is to `tools/playbook/gov_tag.py` and what its commit re-derives.
- No held suite runs without the owner's typed `slow suites:`.
