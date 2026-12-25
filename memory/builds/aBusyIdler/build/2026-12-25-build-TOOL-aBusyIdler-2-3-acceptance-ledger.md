**Serves:** log TOOL-aBusyIdler-2
**Caused-by:** TOOL-aBusyIdler-2

# Acceptance ledger — TOOL-aBusyIdler-2, the fix pass after round 2 of the closing review

Node `a`, 2026-12-25. Observed by the builder over `dfef7639ce` and this pass's changes, before its commit. This pass
changes one sentence of `tools/policy/README.md` and no code, so it answers AC4 alone. AC1 and AC2 stand on the first
ledger, and AC3 on the second: `git diff --stat 90d088e9a6 HEAD -- tools/policy` printed nothing.

**Evidences:** TOOL-aBusyIdler-2

- AC4 — `grep -c "TOOL-aBusyIdler-2" tools/policy/policy-mirror.js tools/policy/README.md` — each file prints 2
  (PINNED 2026-12-25). The greps for `Each read spawns git` and for `const LANDED` in `tools/policy/policy-mirror.js`
  each print 0.

## The acceptance of the fix brief

The new text was read against the docstring and the body of `run_mirror_landed` in `tools/policy/check_policy.py`.
The case was not run again.

| The README now says | The case |
|---|---|
| two keys are read over the clone | `readPolicy` is called over the clone with the agents key and with `budgets.enforce` |
| the clone's landed revision carries no mirror | the clone's reason must open with `mirror absent at` its own L |
| each `git cat-file` form must start twice there too | the last two lines assert `cloned.mirror == 2` and `cloned.ids == 2` |
| the clone's id reads are answered with exit 0 | `countRead` returns status 0 for an id read counted in `cloned` |

`git diff` of the README shows this one sentence and nothing else. No sentence of the spec becomes untrue, and its
Files touched names the page, so this pass owes no deviation record.

OWED until the owner types `slow suites:`: `policy fixtures` whole.
Not observed here, because a builder runs no gate: `docs` and the other legs guarded by `tools/policy/`.
