# DEPL-dShippedRelease-57 deviation 1218 — the files the pass repairs beyond the one of the spec

**Serves:** deviation DEPL-dShippedRelease-57

- **Departs from:** `DEPL-dShippedRelease-57@rev-6` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** One file is touched, `tools/integrations/ci/ci_emit.py`.
- **After:** Also `deploy_items.py` and `deploy_fixture.py` of the loop kit, `release.py` and `release_fixture.py` of the integrations kit, `govkit.py`, `kit_release.py`, `kit_walk.py` and `registry.toml` of the deployer, `settings-merge.py`, `gate-legs.json`, `core-pending.txt` of the playbook kit, `memory/project/unread-params.txt`, and what the commit hook renders.
- **Cause:** builder discovery
- **Reason:** The build's own units left legs of the closing bar red that no pass runs, and the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-build-brief gives their repair to this pass. No open unit holds one of these paths.
- **Evidence:** `tools/loop/deploy_items.py#render_runner_argv`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-57
- **Made-by:** lease-dShippedRelease
- **Origin:** written
