# TOOL-dGradedGrowth-4 — the true reason for one row of dFreeFlow's widen record 8

**Serves:** log TOOL-dGradedGrowth-4 TOOL-dFreeFlow-14
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-4

This record corrects `2026-12-14-build-TOOL-dFreeFlow-14-widen-8`, which is landed and stays as it was written.

- **Key corrected:** `tools/unattended/check-unattended.test.sh`, class `pure-fn-subst`.
- **What the old record says:** that the suite arms dFreeFlow added fork per their existing helpers' idiom, and
  that the bar-and-suites follow-up build converts those sites.
- **What is true:** the widen took the row from 1 to 20 (PINNED, 2026-12-14, commit `beca153ebc`), and none of the
  nineteen sites added (PINNED, 2026-12-14) forks. They are `$(declared_list …)`, `$(declared_scalar …)` and `$(fact …)`
  inside single-quoted sed patterns that were in the suite already. One new arm sources `unattended.sh`,
  which taught the scanner those names, and the scanner did not read quoting. Eighteen of them remained
  at base `4ee3c011` (PINNED, 2026-12-20).
- **What follows:** the follow-up build has nothing to convert at this key. The scanner reads quoting since
  TOOL-dGradedGrowth-4, and the row is lowered to 1 (DERIVED: the `--spawn-idioms` scan), its one real fork.
- **What stands:** the old record's reason for its other two keys, `tools/roles/adopt-roles.test.sh` `var-pipe`
  and `tools/workflows/unattended-build.test.sh` `printf-subst`.
