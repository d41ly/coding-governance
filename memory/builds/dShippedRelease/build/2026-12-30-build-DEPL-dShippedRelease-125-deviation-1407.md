# DEPL-dShippedRelease-125 deviation 1407 — a pause or a resume the owner followed with a newer request is not applied late

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `TOOL-dWellOiledMachine-3@rev-6` [2 S7]
- **Hand-off:** spec-to-code
- **Before:** The sweep's wake applies the request that its wait names, whatever the owner asked after it, and is over whatever came of it.
- **After:** The wake is over once the request is applied, waits on a fresh wait or can never be applied, and is run again by the next sweep in any other case. A pause or a resume with a newer request on the life ref ends on a line that says so; a withdrawal and a supersession are applied.
- **Cause:** builder discovery
- **Reason:** The closing review's H1 has a wake that did not complete run again, so a pause that failed once could be applied after the resume that took it back.
- **Evidence:** `tools/runtime/lifecycle.py#wake_request`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
