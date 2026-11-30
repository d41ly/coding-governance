# TOOL-aDeferredReader-3 — acceptance ledger

**Serves:** journal TOOL-aDeferredReader-3
**Caused-by:** TOOL-aDeferredReader-3

The main loop took every reading below on node a, 2026-11-29, at the built commit `2c12297b8`. That commit sits on
`b2f01bffb`, the merge of `origin/main` at `115895f7a`, so the tree holds the four dBoundRoles readers. No merge
bar ran. The staged breaks and the fixture runs ran in detached scratch worktrees of `2c12297b8`, removed
afterwards.

AC7 has a defect the builder named, and it stands. Two of its greps can never go red, because each phrase they
count wraps across a line break:
- "one of three shapes", in `help/policy.md`;
- "a key passed through any other variable reads as unread", in `tools/policy/README.md`.

The builder checked that both phrases are gone by joining the lines first. A one-line `grep -c` prints 0 on the
base tree too.

**Evidences:** TOOL-aDeferredReader-3
- AC1 — the spec's `keys.py`, over the tree at `2c12297b8`, with the built kit and with a `915b31f13` worktree's kit — `diff` prints exactly four `>` lines and no `<` line: `prompts.author`, `roles.effort.<role>`, `roles.effort.<workflow>.<stage>` and `roles.effort.default`.
- AC2 — `python tools/policy/check_policy.py` — exit 0, `0 WRONG`. It prints `policy-check: arm_reader_coverage · 0 finding(s) · 145 of 277 catalogue key(s) graded for a reader`, and no arm prints a non-zero finding count. At `b2f01bffb`, before the build, the same command exited 1. That run's `arm_reader_coverage` printed 4 findings: `prompts.author`, `roles.effort.<role>`, `roles.effort.<workflow>.<stage>` and `roles.effort.default`, owner dBoundRoles, landed at `115895f7`.
- AC3 — `grep -c "every spec carrying it is DEFERRED"` over AC2's output — `3`, for `help.atlas`, `memory.map-budget` and `memory.map-overflow`.
- AC4 — `--fixture reader-coverage` — exit 0, `0 WRONG`, `124 assertion(s)`. It prints 20 case lines. `reader-js-constant`, `reader-local`, `reader-local-joined` and `reader-for-tuple` read `green`, and `constant-unread` reads `red`.
- AC5 — `python "$S/onecase.py" <sub-case>` — each of the spec's eight breaks was staged alone, uncommitted. Each printed its named sub-case `red · … WRONG … has no reader` and `(1, 1)`. The breaks: the by-name row `.py`-only, the old lookbehind, `MODULE_CONSTANT` without `const`, and the binding map `.py`-only (each `reader-js-constant`); the `LOCAL_BINDING` loop removed (`reader-local`); the join group and splice removed (`reader-local-joined`); the `FOR_BINDING` loop removed, and `re.search` for `re.findall` (each `reader-for-tuple`). Unbroken, each of the four sub-cases prints `(1, 0)`.
- AC6 — the five reader fixtures, each run alone — `reader-coverage-declared` 111, `reader-coverage-relocated` 105, `reader-quoted-pattern` 106, `reader-coverage-carried` 119 and `reader-coverage-deferred` 119 assertions. Each exits 0 with `0 wrong`.
- AC7 — the spec's greps — `for source in (` is at `help/policy.md:317` and `const KEY = 'budgets.enforce'` at `:313`, both in the **A reader** bullet. The three new sub-case names are at `tools/policy/README.md:894-896`, in the fixture paragraph. `thirteen repositories` counts `0`. `LOCAL_BINDING` and `FOR_BINDING` are named in the module docstring (`:24`), in `scan_reader_keys`' docstring (`:986-987`) and on the patterns' own lines (`:719`, `:724`). The two wrapped phrases count `0` on a one-line grep at both commits. Counted with the file's lines joined, each counts `1` at `915b31f13` and `0` at `2c12297b8`: `one of three shapes` in `help/policy.md`, and `a key passed through any other variable reads as unread` in `tools/policy/README.md`.
- seen-red — `policy fixtures` — red `2c12297b8` — green `2c12297b8` — `reader-coverage` run with one sub-case under each AC5 break in turn: each break makes its sub-case WRONG, and the unbroken run is green.
- seen-red — `policy check` — red `b2f01bffb` — green `2c12297b8` — the merged tree before the build reds `arm_reader_coverage` on the four dBoundRoles keys, exit 1.
