# Fix brief — aBusyIdler unit 2: a test notices when an absent mirror starts being kept

**Serves:** research TOOL-aBusyIdler-2
**Caused-by:** TOOL-aBusyIdler-2

## The prompt

> Fix what the closing review confirms

## The brief

### Goal
Dropping the `!!doc` term from the policy reader's `whole` field turns the `policy fixtures` leg red.

### Items
The source is memory/builds/aBusyIdler/reviews/2026-12-24-review-TOOL-aBusyIdler-2-diff-review-round1.md, item M1.
1. In the case `mirror-landed-once` of `tools/policy/check_policy.py`, `countRead` also counts the clone's `cat-file` starts, apart from
   the repository's. A second key is read over the clone after `other`. The case asserts that `cat-file blob` and
   `cat-file --batch-check` each start twice over the clone.
2. The case's docstring says what the case stages now, this failure included.

### Acceptance
- On a scratch copy of the reader with `whole: ids.status === 0` the new lines are WRONG, each count reading one. On the shipped reader they hold.
- The other lines of the case answer as before.

### Gates
`policy fixtures` · `spec tokens (a spec's own names resolve)` · the legs guarded by `tools/policy/`.

### Non-goals
- Any change to `tools/policy/policy-mirror.js`.
- Any run of a self-test suite.

### Limitations
- Section 4 of the spec names what the case leaves out. Where that list is no longer true, leave a deviation record for the spec writer.

### Reuse
`countRead` and the clone of the case `mirror-landed-once`.
