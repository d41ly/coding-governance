# TOOL-dWellOiledMachine-32 deviation 1654 — TOOL-dWellOiledMachine-32's §8 F7 mark joined to a record

**Serves:** deviation TOOL-dWellOiledMachine-32

- **Departs from:** `TOOL-dWellOiledMachine-32@rev-7` [§8 F7]
- **Hand-off:** spec-revised
- **Before:** the record door mints only for a process whose session id equals the build lease's.
- **After:** the door also admits a writer with no session id, under this node's own live lease on the build.
- **Cause:** design defect
- **Reason:** the supervisor holds no session id, so without this every act record is refused under a live lease; the other options were refused by a veto or made the door read a forged id.
- **Evidence:** the `Decided:` trailer of c7ac65f4e and spec 32's §8 F7.
- **Risk:** additive
- **Approver:** author, the run's main loop, which wrote the choice and this record, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Surface:** the record door's mint authority admits a session-less writer under this node's live build lease (read_mint_authority, read_lease_class session)
- **Caused-by:** TOOL-dWellOiledMachine-62
