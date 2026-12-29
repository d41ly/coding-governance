# DEPL-dShippedRelease-97 deviation 1113 — the address grammar takes the two other names of ssh, since AC2 reads a git+ssh address as correct

**Serves:** deviation DEPL-dShippedRelease-97

- **Departs from:** `DEPL-dShippedRelease-97@rev-3` [6 Acceptance criteria AC2]
- **Hand-off:** spec-to-code
- **Before:** AC2 has the check exit 0 over a git+ssh address with its user, and section 2 names no change but the block and its read. At HEAD such an address fails before either is asked, as no https, ssh or scp address.
- **After:** PUBLIC_REMOTE_RE takes git+ssh and ssh+git beside https and ssh. The deployer grades by the same grammar, so derive_public_remote now records such an address, its password taken out, where it recorded null.
- **Cause:** builder discovery
- **Reason:** AC2 cannot hold without it, and AC2 of DEPL-dShippedRelease-96 asks the same of the writer. One grammar serves both, so no other change to the writer is needed.
- **Evidence:** `tools/run-gates/receipt_fields.py#PUBLIC_REMOTE_RE`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-97
- **Made-by:** lease-dShippedRelease
- **Origin:** written
