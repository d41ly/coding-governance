# DEPL-dShippedRelease-17 deviation 1164 — one order decides between two words, and a state that fits none keeps the run's own exit

**Serves:** deviation DEPL-dShippedRelease-17

- **Departs from:** `DEPL-dShippedRelease-17@rev-7` [2 Scope S1]
- **Hand-off:** spec-to-code
- **Before:** Each run closes on one of eight words, lock-reclaimed among them, the table gives no order, and a run that reads none is a refusal.
- **After:** The words are read in the order of KIT_WALK_OUTCOMES: a refused downgrade, a refused edge and a failed step end the read, then what waits for the owner, then a held edit, then a harness with no place, then applied. Every other word that fits follows the first on the same line, and lock-reclaimed only ever does. A state that fits none prints no outcome and says why, and the exit stays the one the run gave.
- **Cause:** builder discovery
- **Reason:** What waits for the owner is the one word whose route goes on, so it stands before the two that end; the item rows say the run goes on past a reclaimed lock; and an exit of 2 where a run wrote and exits 1 today would read as nothing written, to an offer among others.
- **Evidence:** `tools/govkit/kit_walk.py#derive_walk_words`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-17
- **Made-by:** lease-dShippedRelease
- **Origin:** written
