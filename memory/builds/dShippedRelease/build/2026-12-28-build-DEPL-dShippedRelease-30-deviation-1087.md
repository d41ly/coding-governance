# DEPL-dShippedRelease-30 deviation 1087 — an already filed patch is asked of one verb, for a red's patch alone, and leaves the placement as it is

**Serves:** deviation DEPL-dShippedRelease-30

- **Departs from:** `DEPL-dShippedRelease-30@rev-5` [2 S7]
- **Hand-off:** spec-to-code
- **Before:** S7 reads the claim at two sites and prints the line for a filer whose derived slug is claimed under the same content key.
- **After:** Both sites ask `claim.py`'s `derive_red_patch` and `read_filed_patch`, the driver through a verb `filed`. The check fetches the claims first, takes ones that do not read as a failed fact, and writes nothing on the block it finds filed. An answer of `filed` that does not read ends the claim, exit 2, nothing drawn.
- **Cause:** builder discovery
- **Reason:** A second spelling of the rule in shell would drift from the first. A block rewritten there would take the passed placement from the claimant that resumes, and any other request under one slug still owes its route back, as the claim's own plant holds.
- **Evidence:** `tools/loop/claim.py#read_filed_patch`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-30
- **Made-by:** lease-dShippedRelease
- **Origin:** written
