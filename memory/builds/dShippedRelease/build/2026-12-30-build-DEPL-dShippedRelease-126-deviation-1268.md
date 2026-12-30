# DEPL-dShippedRelease-126 deviation 1268 — the engine is left as it was, and the other files are those of the case and of two repairs

**Serves:** deviation DEPL-dShippedRelease-126

- **Departs from:** `DEPL-dShippedRelease-126@rev-8` [2 S2, 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** S2 changes `tools/govkit/govkit.py`, and the fixture is in `tools/integrations/ci/ci_emit.py`.
- **After:** Neither file is changed: DEPL-dShippedRelease-122 built S2 in its own pass. Written are `tools/govkit/matrix.py` for the case, `tools/loop/loop.toml`, `tools/loop/guard.py` and `tools/loop/README.md` for the first repair, and `tools/run-gates/selftest-budgets.txt` for the second. `tools/integrations/README.md`, which no open unit holds, follows the first. `help/tracker-mirror.md` needed no word changed.
- **Cause:** builder discovery
- **Reason:** The brief of this pass asks for the repair of two reds that DEPL-dShippedRelease-22 left: a shipped row that spelled a kit folder, and a budget row whose count of plants was behind.
- **Evidence:** tools/govkit/govkit.py#cmd_mint
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-126
- **Made-by:** lease-dShippedRelease
- **Origin:** written
