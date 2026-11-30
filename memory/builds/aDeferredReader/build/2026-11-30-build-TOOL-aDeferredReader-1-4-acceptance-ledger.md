# TOOL-aDeferredReader-1 rev-9 — acceptance ledger

**Serves:** journal TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

The main loop took every reading below on node a, 2026-11-30, at the rev-9 build `fd2f33431`. The fixture
runs, the staged break and the checker run ran in detached scratch worktrees of that commit, removed
afterwards, by the scratch driver `observe7.py`. The greps ran in the session's worktree at that commit. No
merge bar ran. Rev-9 adds AC10 to AC13, and AC10 re-runs AC3 and AC8. The other criteria are evidenced in
the rev-6, rev-7 and rev-8 ledgers.

**Evidences:** TOOL-aDeferredReader-1
- AC3 — `python tools/policy/check_policy.py --fixture reader-coverage-deferred` — exit 0, `0 WRONG`, and 12 `policy-fixture: reader-coverage-deferred · ` lines, `RC_DEFERRED`'s length (DERIVED, `len(RC_DEFERRED)` at `fd2f33431`).
- AC8 — `python tools/policy/check_policy.py` — exit 0. It prints `policy-check: arm_reader_coverage · 0 finding(s) · 145 of 277 catalogue key(s) graded for a reader` and 3 `(owner dTotalRecall) has no reader, and every spec carrying it is DEFERRED: ` lines, and no arm prints a non-zero finding count.
- AC10 — `python tools/policy/check_policy.py --fixture reader-coverage-carried` — exit 0, `0 WRONG`. It prints one `case kit-root-threaded: red · check_reader_coverage · graded 1 · reader coverage: fixture.planted (owner bPlanted, landed at ...) has no reader` line.
- AC11 — the `design_lib` line of `read_key_carriers` staged alone as `design_lib = load_or_refuse(policy.load_design_lib, KIT)`, uncommitted, then `--fixture reader-coverage-carried` — exit 1, one `WRONG`, on the line `case kit-root-threaded: refused · check_reader_coverage · WRONG: ...`, which holds `is not the kit copy's root`.
- AC12 — the two collapsed greps — `check_policy's and policy's .resolve_kit_dir. both refusing` over the README and `swaps check_policy's and policy's resolvers` over `kit-argument-dropped-at-an-inner-call.md` each print `1`.
- AC13 — the three `awk` counts over `rule-stated-with-no-check-that-fails.md` — `round 4, as item 1` and `round 5, as item 1` under `## Where it bit`, and `One full revert of the rule does not count` under `## The fix`, each print `1`. `python tools/memory-tree/gotchas.py --check` exits 0.
- seen-red — `policy fixtures` — red `fd2f33431` — green `fd2f33431` — `reader-coverage-carried` run alone with the `design_lib` load resolved from `KIT`: `kit-root-threaded` reads `refused` and WRONG, and the unbroken run holds.

## The owner's answer on F2

The spec's F2 records its pick as resolved by the agent under delegation. The owner then ratified it on
2026-11-30, before the rev-9 build, answering the question "Which should the builder build?" with
"(a) Swap both (Recommended)". The build at `fd2f33431` is option (a). The round-6 closing review
(`2026-11-30-review-TOOL-aDeferredReader-1-diff-review-round6`, item 2) asked for that answer to be held in a
record, not only in commit `4c30c00c1`'s message.

The full bar has not run at this ledger's commit. Spec §7 places it before the unit closes, and the round-6
review's item 1 notes the gap. The bar runs at the build's close, over its final commit, and its result is
recorded beside this ledger.
