# DEPL-dShippedRelease-76 deviation 1153 — the grant goes to each git call that asks the adopter's remote, and to no other

**Serves:** deviation DEPL-dShippedRelease-76

- **Departs from:** `DEPL-dShippedRelease-76@rev-3` [2 Scope S1]
- **Hand-off:** spec-to-code
- **Before:** Only git clone and the push of write_offer_branch run under the environment that holds the grant's helper.
- **After:** The question whether a secret resolves, the reads of the remote's branches, the fetch of a branch that is already there, and the probe's push and its removal run under it as well. Every git call that asks no remote, which DEPL-dShippedRelease-16 ran under it too, now runs under derive_update_env, a commit with gov's identity beside it. The case secret-path reds a call on either side.
- **Cause:** builder discovery
- **Reason:** The proof of the grant's scope and the look for an earlier offer ask the remote, so they need the grant. A git that stages, commits or reads in the clone of the adopter's tree does not.
- **Evidence:** `tools/govkit/offer.py#check_grant_scope`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-76
- **Made-by:** lease-dShippedRelease
- **Origin:** written
