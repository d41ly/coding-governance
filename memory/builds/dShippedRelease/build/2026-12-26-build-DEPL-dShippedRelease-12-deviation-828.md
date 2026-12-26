# DEPL-dShippedRelease-12 deviation 828 — the lander's fixtures are plants of the loop kit which the lander's suite runs

**Serves:** deviation DEPL-dShippedRelease-12

- **Departs from:** `DEPL-dShippedRelease-12@rev-6` [7]
- **Hand-off:** spec-to-code
- **Before:** The arm of `tools/push-main.test.sh` covers AC5 to AC8 over two clones and a bare remote of its own, while AC5 to AC7 name `--plant` cases.
- **After:** `two-nodes-one-turn`, `turn-released-on-failure`, `stale-holder`, `no-turn-claims-off` and `no-turn-no-kit` are plants of `deploy_items.py --fixture`, each running the lander over two clones and a bare remote, and rows 92 to 97 of the lander's suite run them and `class-queue`.
- **Cause:** builder discovery
- **Reason:** Both readings hold with one fixture: the criteria's commands exist, and the suite observes them without a second copy of the world.
- **Evidence:** `tools/loop/deploy_items.py#LANDING_PLANTS`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-12
- **Made-by:** lease-dShippedRelease
- **Origin:** written
