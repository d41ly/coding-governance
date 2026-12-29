# DEPL-dShippedRelease-17 deviation 1173 — install refuses an answer that says something else, and asks for a release before it writes the descriptor

**Serves:** deviation DEPL-dShippedRelease-17

- **Departs from:** `DEPL-dShippedRelease-17@rev-7` [2 Scope S2]
- **Hand-off:** spec-to-code
- **Before:** install runs intake where the target holds no deploy.toml, then apply.
- **After:** Where the file stands, an --answer equal to what it says is taken and any other is refused by its key. The question of install.from is asked before intake writes, and gov's own tree is refused.
- **Cause:** builder discovery
- **Reason:** An answer that is dropped in silence reads as taken. A refusal of apply after intake would leave a descriptor behind, against DEPL-dShippedRelease-62.
- **Evidence:** `tools/govkit/govkit.py#cmd_install`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-17
- **Made-by:** lease-dShippedRelease
- **Origin:** written
