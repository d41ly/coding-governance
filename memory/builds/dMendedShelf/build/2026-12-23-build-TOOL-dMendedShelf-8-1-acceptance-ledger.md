# TOOL-dMendedShelf-8 — acceptance ledger

**Serves:** log TOOL-dMendedShelf-8
**Made-by:** lease-dMendedShelf
**Caused-by:** TOOL-dMendedShelf-8
**Origin:** written

Observed by the gov-builder pass on node d, 2026-12-23, over base `6daf7fc515`, by one probe script run
from the worktree root under `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=init.defaultBranch
GIT_CONFIG_VALUE_0=master`, this node's own `init.defaultBranch` also reading `master`. The probe
imported each module and called its plant functions alone. No gate, suite or bar ran in the pass: the
annotations and review-replay selftests whole, and each new arm's RED-first observation, are the main
loop's at the close.

**Evidences:** TOOL-dMendedShelf-8
- AC1 — `annotations.run_plant` over every plant of `derive_plants`, each variant graded by `check_wants` — at BASE 23 of 66 variants held, `span-definition` among the reds, and every red exited 2 with `main is only the fallback` in its lines; at the tip all 66 hold.
- AC2 — `replay_scorer.check_code_plant` for each of `CODE_PLANTS` — at BASE each of `counts`, `slot`, `verdict`, `unpaired` and `corpus` raised `Refusal` naming `refs/heads/main names no commit in this` repository; at the tip each returns `why` of `None`.
- AC3 — `grep -n "\"init\"" tools/memory-tree/annotations.py tools/workflows/replay_scorer.py` — four hits, annotations.py's one and replay_scorer.py's three, each carrying `-b` and `main` on its line.
