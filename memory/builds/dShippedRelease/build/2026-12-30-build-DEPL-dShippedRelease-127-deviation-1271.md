# DEPL-dShippedRelease-127 deviation 1271 — the liveness term is a function over the answers and descriptors it is given, and the case ends where it is false

**Serves:** deviation DEPL-dShippedRelease-127

- **Departs from:** `DEPL-dShippedRelease-127@rev-6` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The case adds the plant to the `integrations` descriptor, committed with the move, and calls `target_context` on the clone. Without a refusal naming `answers.stream_ownership` it prints `not armed · deploy.toml refuses nothing`.
- **After:** `check_answers_armed(deploy, descs)` holds the term, under the name and arguments of S3 of DEPL-dShippedRelease-140, and the case hands it the clone's own two. The plant is on every kit with a regenerate row, in the commit before the move. A refusal of something else prints `not armed` with that refusal's text. The case ends there and runs no `mint`.
- **Cause:** builder discovery
- **Reason:** Read on the clone, a fixture written over gov's file is seen, which a read of the root would miss. The function plants nothing itself, so a clone that lost its plant is seen too, and a caller with no clone hands it a planted copy. S17 of DEPL-dShippedRelease-144 widens it to every answer, which AC2 of this unit does not admit.
- **Evidence:** tools/govkit/matrix.py#check_answers_armed
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-127
- **Made-by:** lease-dShippedRelease
- **Origin:** written
