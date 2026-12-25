# TOOL-dRedeemedHarness-3 deviation 12 — the driver's --rescope --act add reads the starting roster by own id, as check 24 now does

**Serves:** deviation TOOL-dRedeemedHarness-3

- **Departs from:** `TOOL-dRedeemedHarness-3@rev-1` [5. Production-readiness checklist]
- **Hand-off:** spec-to-code
- **Before:** the edit there is one removed function and four call sites
- **After:** the already-in-the-roster test of `--rescope --act add` reads `read_row_ids` in place of `id_in`, and region 8 of the gate suite gains one more arm over it, so its floors rise by 4 where the spec says 3
- **Cause:** builder discovery
- **Reason:** a unit added late, and named by a title of the starting roster, owes an add row to check 24's new reading, and the driver refused that row as a transition that did not happen, which left the run no legal move; over one scratch repository the base driver refused it and the changed one records it
- **Evidence:** tools/unattended/unattended.sh#verb_rescope
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-3
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
