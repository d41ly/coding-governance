# Fix brief 2 — aBusyIdler unit 2: the policy README describes the absent-mirror check

**Serves:** research TOOL-aBusyIdler-2
**Caused-by:** TOOL-aBusyIdler-2

## The prompt

> Fix what the closing review confirms

## The brief

### Goal
The sentence of `tools/policy/README.md` on `mirror-landed-once` says all that the case checks.

### Items
The source is memory/builds/aBusyIdler/reviews/2026-12-25-review-TOOL-aBusyIdler-1-closing-diff-review-round2.md, item 3.
1. The sentence also says that two keys are read over the clone, whose landed revision carries no mirror, and that each `git cat-file` form
   must start twice there too, with the clone's id reads answered with exit 0.

### Acceptance
- The sentence agrees with the case and its docstring in `tools/policy/check_policy.py`, and nothing else in the README changes.

### Gates
`docs` · the legs guarded by `tools/policy/`.

### Non-goals
- Any code change, and any run of a self-test suite.

### Limitations
- No sentence of the spec becomes untrue, so no deviation record is owed unless Files touched omits this page.

### Reuse
The docstring of `run_mirror_landed`.
