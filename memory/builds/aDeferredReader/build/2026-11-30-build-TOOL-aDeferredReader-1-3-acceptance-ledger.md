# TOOL-aDeferredReader-1 rev-8 — acceptance ledger

**Serves:** journal TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

The main loop took every reading below on node a, 2026-11-30, at the rev-8 build `e1eccb6d4`. The fixture
runs and the staged breaks ran in detached scratch worktrees of that commit, removed afterwards, by the
scratch driver `observe6.py`. The greps ran in the session's worktree at that commit. No merge bar ran.
Rev-8 restates AC6, AC7 and AC9. AC1 to AC5 and AC8 are evidenced in the rev-6 and rev-7 ledgers, and
rev-8 changes no verdict on the real tree.

**Evidences:** TOOL-aDeferredReader-1
- AC3 — `python tools/policy/check_policy.py --fixture reader-coverage-deferred` — exit 0, `0 WRONG`, and 12 `policy-fixture: reader-coverage-deferred · ` lines, `RC_DEFERRED`'s length (DERIVED, `len(RC_DEFERRED)` at `e1eccb6d4`).
- AC6 — AC3's run — `case carrier-fenced-header: red · check_reader_coverage · graded 1 · reader coverage: fixture.planted (owner bPlanted, landed at ...) has no reader` and the same line for `case carrier-late-header`, one each.
- AC7 — each body of `read_spec_token` staged alone, uncommitted, then `--fixture reader-coverage-deferred` — `nofence` (`text.split("\n")[:5]`): exit 1, one `WRONG`, on `case carrier-fenced-header: green`, and `carrier-late-header` stays `red`. `nobound` (`list(tree_lib.unfenced(text))`): exit 1, one `WRONG`, on `case carrier-late-header: green`, and `carrier-fenced-header` stays `red`. `rev6` (`text.split("\n")`): exit 1, two `WRONG`, one on each. Each WRONG line holds `every spec carrying it is DEFERRED`. Unbroken, the case exits 0 with `0 WRONG`.
- AC9 — the five counts — `first five unfenced lines`, `status (.carrier-fenced-header.)` and `fifth unfenced line (.carrier-late-header.)` over the collapsed README, and `first five lines outside a fence` over the collapsed help page, each print `1`. The `awk` count before `## The fix` in `two-answers-to-one-question.md` prints `1`.
- seen-red — `policy fixtures` — red `e1eccb6d4` — green `e1eccb6d4` — `reader-coverage-deferred` run alone under each clause's break in turn: the fence rule dropped reds `carrier-fenced-header`, the bound dropped reds `carrier-late-header`, and the unbroken run holds.
