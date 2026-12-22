# TOOL-dFurnishedOrders-10 deviation 785 — a listing that ends its command is a second divergent row

**Serves:** deviation TOOL-dFurnishedOrders-10

- **Departs from:** `TOOL-dFurnishedOrders-10@rev-6` [6. Acceptance criteria AC2]
- **Hand-off:** spec-to-code
- **Before:** the two classifiers agree on every fixture call but the `Write` whose content names `LIVE.md`
- **After:** a listing of the builds folder with nothing after it is a divergent row too: `locate` here and `content` for the instrument; every other row agrees
- **Cause:** builder discovery
- **Reason:** AC1 asks for `locate` on that call, and the instrument matched the JSON text, where the closing quote follows the path and its alternation wants a space or the end
- **Evidence:** `tools/runlog/extract.py#ORIENTATION_LOCATE_RE`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-10
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
