# DEPL-dShippedRelease-4 deviation 885 — a queued claim yields and a new one is refused tombstone

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [6, AC8]
- **Hand-off:** spec-to-code
- **Before:** AC8 has the replay of a queued claim by `--lease flush` print `tombstone`.
- **After:** The flush prints `yield`, the lost compare-and-swap, and writes nothing. `tombstone` is what `--lease acquire` prints after it.
- **Cause:** builder discovery
- **Reason:** The landed queue pushes on the tip it was queued on and reads no status, so the tombstone refuses it by the lease and never by that word.
- **Evidence:** `tools/loop/deploy_fixture.py#check_engine_landed`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
