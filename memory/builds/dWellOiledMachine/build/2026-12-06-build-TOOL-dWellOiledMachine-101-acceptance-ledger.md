# TOOL-dWellOiledMachine-101 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-101
**Caused-by:** TOOL-dWellOiledMachine-101

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `df357992d`. It writes no product path: by S1 to S4 the fixture, the
superseding AC6 and the testing line are this spec's own text, and spec 95 is CLOSED and stays frozen. This pass
observes AC1 to AC3 at HEAD on 2026-12-18 and closes the spec. `<spec 101>` is the spec §6 names. Every command
below ran from the repository root.

**Evidences:** TOOL-dWellOiledMachine-101
- AC1 — `grep -c "^### The fixture"`, `grep -c '^  place: "\*\*AC6\*\* — When'` and
  `grep -c "^- \*\*S3\*\* — 95 §5's testing line would have read"` over `<spec 101>` each printed `1`
  (PINNED 2026-12-18).
- AC2 — the script under `<spec 101>`'s `### The fixture`, cut verbatim from the spec's fenced block and run with
  `bash`, printed `before 0`, `after 1`, `unbuilt 1`, then
  `spec(dWellOiledMachine): TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-90`, and exited 0 in about 5 s
  (PINNED 2026-12-18). Its `abb95.XXXXXX` directory under `%TEMP%` was gone afterwards: a listing of
  `abb95.*` there counted `0` (PINNED 2026-12-18). The red case is observed, not argued: the late and unbuilt
  orders exit 1 on the same predicate that exits 0 on the in-order case.
- AC3 — `for c in cd9a7e690 01fb6edd9 9a3f2457e eba3fa9b6; do git merge-base --is-ancestor 24ceb3147 $c || echo $c; done`
  printed nothing (PINNED 2026-12-18).

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
Setting spec 101 CLOSED leaves the build's renders stale; this dispatch does not declare them, so the main loop
re-renders them.
