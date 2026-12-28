# DEPL-dShippedRelease-30 deviation 1086 — a release retry that cannot be drawn waits, and each spent order asks under a new item

**Serves:** deviation DEPL-dShippedRelease-30

- **Departs from:** `DEPL-dShippedRelease-30@rev-5` [2 S6]
- **Hand-off:** spec-to-code
- **Before:** S6 draws before each retry and names one other answer, `exhausted`, which skips the retry and raises the function's owner item.
- **After:** `contention`, the landed build's lease not free, keeps the pass waiting for its next tick, its file saying that a retry is owed. An order over a spent budget raises an item of a new key. A commit the environment already runs draws nothing. A patch build's retry keeps the cause `release-retry` on its root. Two cases of the release fixture plant the landed build's lease as over.
- **Cause:** builder discovery
- **Reason:** The first tick runs inside the landed build's own walk, whose lease is live, so contention is the usual first answer and an attempt without a draw would unbound the retries. An answered item read again under its own key is no new question.
- **Evidence:** `tools/integrations/release.py#run_promote_tries`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-30
- **Made-by:** lease-dShippedRelease
- **Origin:** written
