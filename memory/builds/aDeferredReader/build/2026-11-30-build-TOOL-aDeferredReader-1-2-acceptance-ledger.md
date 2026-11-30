# TOOL-aDeferredReader-1 rev-7 — acceptance ledger

**Serves:** journal TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

The main loop took every reading below on node a, 2026-11-30, at `39d04aced`. That commit holds the rev-7
build `4b24b0c68` and TOOL-aDeferredReader-3's rev-2 build on top of the merge of `origin/main` at
`78dbe002f`. Each run was made in a detached scratch worktree of that commit, removed afterwards, by the
scratch driver `observe5.py`. No merge bar ran. AC1, AC2 and AC5 are rev-6's criteria, evidenced in
`2026-11-28-build-TOOL-aDeferredReader-1-1-acceptance-ledger`, and rev-7 does not restate them.

**Evidences:** TOOL-aDeferredReader-1
- AC3 — `python tools/policy/check_policy.py --fixture reader-coverage-deferred` — exit 0, `0 WRONG`. It prints 11 `policy-fixture: reader-coverage-deferred · ` lines, `RC_DEFERRED`'s length (DERIVED, `len(RC_DEFERRED)` at `39d04aced`). `carrier-deferred` reads `green`, and `carrier-inprogress` and `carrier-mixed` read `red`.
- AC4 — the five other reader fixtures, each run alone — `reader-coverage`, `reader-coverage-declared`, `reader-coverage-relocated`, `reader-quoted-pattern` and `reader-coverage-carried` each exit 0 with `0 WRONG`. `reader-coverage-carried` prints `case carried-landed: red`.
- AC6 — AC3's run — `case carrier-fenced-header: red · check_reader_coverage · graded 1 · reader coverage: fixture.planted (owner bPlanted, landed at 15f54557) has no reader`, one line.
- AC7 — the rev-6 line restored in `read_spec_token`, uncommitted, then `--fixture reader-coverage-deferred` — exit 1, one `WRONG`. The line reads `case carrier-fenced-header: green · check_reader_coverage · WRONG: graded 1 · ...` and holds the disposition `every spec carrying it is DEFERRED`. No other sub-case turned.
- AC8 — `python tools/policy/check_policy.py` — exit 0. It prints `policy-check: arm_reader_coverage · 0 finding(s) · 145 of 277 catalogue key(s) graded for a reader` and 3 `(owner dTotalRecall) has no reader, and every spec carrying it is DEFERRED: ` lines. The same run with the rev-6 line restored exits 0, and `diff` over the two runs' `^reader coverage: ` lines prints nothing.
- AC9 — the four counts — `first five unfenced lines` and `carrier-fenced-header` over the collapsed README, and `first five lines outside a fence` over the collapsed help page, each print `1`. The `awk` count of `TOOL-aDeferredReader-1` lines before `## The fix` in `two-answers-to-one-question.md` prints `1`.
- seen-red — `policy fixtures` — red `39d04aced` — green `39d04aced` — `carrier-fenced-header` read WRONG under the rev-6 `read_spec_token` body, staged uncommitted, and holds under S6's.
