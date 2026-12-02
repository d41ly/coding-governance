# TOOL-aDeferredReader-1 — acceptance ledger

**Serves:** journal TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

Every reading below is the main loop's, node a, 2026-11-28, at the built commit `dbb85e5e7` over the base
`9dcc07a99`, with `origin/main` at `9dcc07a99` for both. No merge bar ran. The staged breaks ran in detached
scratch worktrees of `dbb85e5e7`, removed afterwards.

AC1's diff shows three lines beyond the three changes it names. `arm_summaries`, `arm_reader_join` and
`arm_purposes` name their base `origin/main tip` at the base and `merge-base of HEAD and origin/main` here, and
`arm_on_invalid` names the commit it read, `9dcc07a9` there and `dbb85e5e` here. All four read HEAD, which is
`origin/main` itself at the base and is not on this branch, so no edit of this unit moves them. The
`arm_reader_coverage` lines move exactly as AC1 names.

**Evidences:** TOOL-aDeferredReader-1
- AC1 — `python tools/policy/check_policy.py` — exit 0 at `dbb85e5e7`, exit 1 at `9dcc07a99`. In the diff, `arm_reader_coverage · 3 finding(s)` reads `0 finding(s)`, the three `has no reader` lines for `help.atlas`, `memory.map-budget` and `memory.map-overflow` are gone, and three `every spec carrying it is DEFERRED` lines follow the summary in catalogue order, `help.atlas` naming the TOOL-dTotalRecall-26 spec and the other two the TOOL-dTotalRecall-14 spec. The summary reads `graded 135 of 277` with the same twelve landed owners at both.
- AC2 — `python tools/policy/check_policy.py` — on a scratch worktree of `dbb85e5e7` with TOOL-dTotalRecall-26's token set to `INPROGRESS`, uncommitted, exit 1 with `  reader coverage: help.atlas (owner dTotalRecall, landed at 9dcc07a9) has no reader`, no `help.atlas` disposition line, and the two TOOL-dTotalRecall-14 disposition lines still printed.
- AC3 — `--fixture reader-coverage-deferred` — run alone, exit 0, `grep -c WRONG` 0, and three case lines in order: `carrier-deferred: green`, `carrier-inprogress: red`, `carrier-mixed: red`.
- AC4 — `--fixture reader-coverage-carried` — each of `reader-coverage`, `reader-coverage-declared`, `reader-coverage-relocated`, `reader-quoted-pattern` and `reader-coverage-carried` run alone exits 0 with `WRONG` 0, and `case carried-landed: red` prints once. At `9dcc07a99` the same lone `reader-coverage-carried` run reported 9 `WRONG`, each `No module named 'legacy_ledger'`.
- AC5 — `grep -n "every spec carrying it is DEFERRED" help/policy.md tools/policy/README.md` — prints `help/policy.md:341`, inside a bare fence between the section's heading at line 287 and `## Who may change the policy file` at line 360, and `tools/policy/README.md:558` and `:665`. The `## The arms` row at line 558 holds `**Carries:**` too, and the adopter row at line 976 is byte-equal to the `9dcc07a99` line 964.
- seen-red — `policy fixtures` — red `dbb85e5e7` — green `dbb85e5e7` — `reader-coverage-deferred` run alone: the disposition branch's condition replaced by `False` (`carrier-deferred` WRONG); `any` for `all` (`carrier-mixed` WRONG); the token comparison replaced by `True` (`carrier-inprogress` and `carrier-mixed` WRONG); each exit 1
- seen-red — `policy check` — red `dbb85e5e7` — green `dbb85e5e7` — TOOL-dTotalRecall-26's status set to `INPROGRESS` in the working tree: `help.atlas` reds again, exit 1
