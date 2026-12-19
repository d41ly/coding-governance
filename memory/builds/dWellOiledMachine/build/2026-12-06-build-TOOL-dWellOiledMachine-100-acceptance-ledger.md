# TOOL-dWellOiledMachine-100 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-100
**Caused-by:** TOOL-dWellOiledMachine-100

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `28fedde39`. It writes no product path: by S1 and S2 the superseding
AC2 is this spec's own text, and spec 95 is CLOSED and stays frozen. This pass observes AC1 to AC3 at HEAD on
2026-12-18 and closes the spec. `<spec N>` and `<S1 of 100>` are as the spec's §6 defines them, and the predicate
was loaded as spec 98's §6 states. Every command below ran from the repository root.

**Evidences:** TOOL-dWellOiledMachine-100
- AC1 — `<S1 of 100>` piped to `grep -c "check_amended_before_built 90 95 90"`, to
  `grep -c "check_amended_before_built 93 95 90"` and to `grep -c "design_lib.py"` each printed `1`, and piped to
  `grep -c "head -1"` it printed `0` (PINNED 2026-12-18).
- AC2 — `check_amended_before_built 90 95 90` and `check_amended_before_built 93 95 90` each exited `0`
  (PINNED 2026-12-18). S1's history half, `git log --format=%s <BASE>..HEAD -- tools/memory-tree/design_lib.py`
  piped to `grep -cE "TOOL-dWellOiledMachine-90([^0-9]|$)"`, printed `0` over RUN.md's `base:` fact `1f80ac236`
  and over the spec's writing base `0689e7fa` (PINNED 2026-12-18).
- AC3 — `for c in cd9a7e690 01fb6edd9 9a3f2457e eba3fa9b6; do git merge-base --is-ancestor 24ceb3147 $c || echo $c; done`
  printed nothing (PINNED 2026-12-18).

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
Setting spec 100 CLOSED leaves the build's renders stale; this dispatch does not declare them, so the main loop
re-renders them.
