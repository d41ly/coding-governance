# TOOL-dFurnishedOrders-44 deviation 716 — an exit 1 of `apply` does not fail the arm

**Serves:** deviation TOOL-dFurnishedOrders-44

- **Departs from:** `TOOL-dFurnishedOrders-44@rev-2` [design]
- **Hand-off:** spec-to-code
- **Before:** the sketch fails the arm on any exit of `apply` other than 0
- **After:** the arm fails on a refusal, on any exit other than 0 or 1, and where no receipt was written; on an exit 1 it grades the receipt
- **Cause:** builder discovery
- **Reason:** an adopter with no roots answer and renders with no project layer make `apply` exit 1 on a bare target after its receipt is written, so the sketch is red on the day it lands and AC1 never reaches its compare; S1 fails the arm on a refused `apply`, and a refusal exits 2. TOOL-dFurnishedOrders-47 still owns the final receipt line and the printed problems
- **Evidence:** `tools/govkit/selftest.py#check_receipt_home_parity`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-44
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
