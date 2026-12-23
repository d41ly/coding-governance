# TOOL-dSteadyHold-3 — acceptance ledger

**Serves:** log TOOL-dSteadyHold-3
**Made-by:** lease-dSteadyHold
**Caused-by:** TOOL-dSteadyHold-3
**Origin:** written

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe on 2026-12-23, node d, in the worktree of branch `branch/records-kits-highs-9fb91f`
from base `87a0091065`, in Git Bash with Python 3.15, one scratch script importing the kit's own module and
calling the verbs through `_read_mode`, with fixture repositories under `D:/tmp/sh3`. The fixture is the
scaffold arms' home tree, `aFoo` with one ask and the contract registry, rebuilt from the suite's
module-level helpers and `_build_backlog_fixture`; the build-index selftest itself, and its new arm, are owed
to the owner's `slow suites:` run. Red was staged by patching `derive_status` to refuse any `status:` key
beside a spec header, the rule `e0f261ed` held. Three deviations are recorded: deviation 10, the kit README
outside Files touched; deviation 11, the README holding no front-matter table; deviation 12, the regenerated
symbol map and this ledger, which the commit hooks require.

**Evidences:** TOOL-dSteadyHold-3
- AC1 — `gen_build_index.py --write` — after `cmd_placed_build` scaffolded the patch `zHeldPatch` of `aFoo`,
  whose README held `status: OPEN` and no `<!-- gen:build-units -->`, and one spec
  `EXMP-zHeldPatch-1` with an `OPEN` header was staged, `cmd_write` returned 0 and the README held the units
  pair and no `status:` line, its front matter otherwise unchanged; `cmd_check` then returned 0. Staged
  break: with the `e0f261ed` rule restored, `cmd_write` returned 1 with `front matter declares 'status: OPEN'`
  and the README kept its `status: OPEN` line.
- seen-red — `build-index selftest` — red `9bca92245167` — green `9bca92245167` — the derive_status of e0f261ed restored, the arm's own lines run alone over a scratch clone
- AC2 — `gen_build_index.py --check` — over the same tree before the `--write`, `cmd_check` returned 1 and
  `memory/builds/zHeldPatch/README.md` was listed under `build-index DRIFT`.
- AC3 — `gen_build_index.py --write` — with the README's key rewritten to `status: DEFERRED` beside the same
  staged spec, `cmd_write` returned 1 and its output held `Delete the 'status:' key.`
- AC4 — `gen_build_index.py --write` — after `cmd_new_build` scaffolded `zFreshDocket` for `EXMP-aFoo-3`, its
  README holding `status: OPEN`, and one `OPEN` spec was staged under it, `cmd_write` returned 0 and the
  README held no `status:` line.
- Over this repository's own tree, `collect` flagged no build `status_retired`, so the change re-renders no
  tracked README.
