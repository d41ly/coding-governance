# TOOL-aDeferredReader-3 rev-2 — acceptance ledger

**Serves:** journal TOOL-aDeferredReader-3
**Caused-by:** TOOL-aDeferredReader-3

The main loop took every reading below on node a, 2026-11-30, at the rev-2 build `39d04aced`. That commit
sits on the merge of `origin/main` at `78dbe002f`. The fixture runs and the staged breaks ran in detached
scratch worktrees of `39d04aced`, removed afterwards, by the scratch driver `observe5.py`. AC1 and the greps
ran in the session's worktree at that commit. No merge bar ran.

**Evidences:** TOOL-aDeferredReader-3
- AC1 — the spec's `keys.py`, the built kit and a `915b31f13` worktree's kit, each over the built tree — `diff` prints exactly four `>` lines and no `<` line: `prompts.author`, `roles.effort.<role>`, `roles.effort.<workflow>.<stage>` and `roles.effort.default`.
- AC2 — `python tools/policy/check_policy.py` — exit 0. It prints `policy-check: arm_reader_coverage · 0 finding(s) · 145 of 277 catalogue key(s) graded for a reader`, no arm prints a non-zero finding count, and no `prompts.author` or `roles.effort.` line ends `has no reader`.
- AC3 — `grep -c "every spec carrying it is DEFERRED"` over AC2's output — `3`.
- AC4 — `--fixture reader-coverage` — exit 0, `0 WRONG`, 22 case lines (DERIVED, `len(RC_CASES)` at `39d04aced`). `reader-js-constant`, `reader-js-constant-commented`, `reader-local`, `reader-local-prefixed`, `reader-local-joined` and `reader-for-tuple` read `green`, and `constant-unread` reads `red`.
- AC5 — `python "$S/onecase.py" <sub-case>`, each of the thirteen breaks staged alone, uncommitted — each of the twelve breaks of a green sub-case printed its sub-case `red`, one `WRONG`, `has no reader` and `(1, 1)`. The rev-1 opening restored printed `constant-unread: green`, one `WRONG`, no `has no reader` and `(1, 1)`. Unbroken, the six green sub-cases and `constant-unread` print `(7, 0)`.
- AC6 — the five reader fixtures, each run alone — `reader-coverage-declared`, `reader-coverage-relocated`, `reader-quoted-pattern`, `reader-coverage-carried` and `reader-coverage-deferred` each exit 0 with `0 WRONG`.
- AC7 — the rev-2 greps — `for source in (` is at `help/policy.md:319` and `const KEY = 'budgets.enforce'` at `:313`, in the **A reader** bullet. `reader-js-constant` and its siblings are at `tools/policy/README.md:898-902`, in the fixture paragraph. `thirteen repositories` counts `0`. `LOCAL_BINDING` and `FOR_BINDING` are named in the module docstring (`:24`), in `scan_reader_keys`' docstring (`:989-990`) and on the patterns' own lines (`:720`, `:725`). The two collapsed absence greps print `0` and `0`, and `base.sh` prints `1`, `1` and `1`.
- AC8 — `bash "$S/docs.sh"` — `1`, `1`, `1`, `1`, `1` and `2`.
- AC9 — the gotcha counts — `**The phrase wraps across a line.**`, `round 3, as item 5` and `whitespace-collapsed joined lines` each count `1`, `phrase-absence grep that cannot see` counts `1` in `INDEX.md`, and `gotchas.py --check` exits 0.
- seen-red — `policy fixtures` — red `39d04aced` — green `39d04aced` — `reader-coverage` run with one sub-case under each of AC5's thirteen breaks in turn: each break turns its sub-case WRONG, and the unbroken run holds.
