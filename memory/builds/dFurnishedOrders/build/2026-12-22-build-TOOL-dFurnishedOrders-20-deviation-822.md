# TOOL-dFurnishedOrders-20 deviation 822 — the namespace reader takes whole namespace names and maps the leases alone

**Serves:** deviation TOOL-dFurnishedOrders-20

- **Departs from:** `TOOL-dFurnishedOrders-20@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S1 fetches each namespace by a refspec of its own name and leaves the scratch directory's failure reason as it stood
- **After:** read_gov_namespace takes the source of the lease refspec from derive_store_ref, as the landed claims fetch does, and of no other namespace; it also takes the feed's sightings and the for-each-ref, and its scratch reason says the read and not the claim read
- **Cause:** builder discovery
- **Reason:** The landed read_claims had gained the store mapping and the sightings since the spec's lines were read, and a runtime-kit call for a namespace nothing maps would cost each render a process
- **Evidence:** `tools/unattended/unattended.sh#read_gov_namespace`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-20
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
