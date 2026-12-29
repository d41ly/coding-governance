# DEPL-dShippedRelease-96 deviation 1125 — the clause this unit supersedes is no longer in its parent, and a second userinfo already reads null

**Serves:** deviation DEPL-dShippedRelease-96

- **Departs from:** `DEPL-dShippedRelease-96@rev-2` [4 Design Supersedes]
- **Hand-off:** spec-to-code
- **Before:** Section 4 supersedes the words `of any non-ssh scheme` of DEPL-dShippedRelease-63 S1, and S1 leaves a second userinfo in the value for DEPL-dShippedRelease-99 to find.
- **After:** Nothing is superseded: the parent says that the predicate alone decides, on every scheme. A second userinfo that is a credential already makes the whole value null, by the re-read DEPL-dShippedRelease-25 landed, and that stays as it is.
- **Cause:** builder discovery
- **Reason:** The parent was revised when its own deviation records were folded. The re-read is what DEPL-dShippedRelease-99 states as its S1, but for the words of the line it prints.
- **Evidence:** `tools/govkit/govkit.py#derive_public_remote`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-96
- **Made-by:** lease-dShippedRelease
- **Origin:** written
