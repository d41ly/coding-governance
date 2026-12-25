# TOOL-dFurnishedOrders-61 deviation 878 — the matrix still reads its own repository one directory too high at a root install

**Serves:** deviation TOOL-dFurnishedOrders-61

- **Departs from:** `TOOL-dFurnishedOrders-61@rev-2` [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** S11 names the prefix as what is wrong in the matrix run from a root install
- **After:** The five descriptors and every path under a target are spelled through derive_target_prefix, as S11 says. ROOT is left as it was: it climbs two directories from the kit, which at a root install is the parent of the repository, so the arms that read gov's registry through it still fail there
- **Cause:** builder discovery
- **Reason:** S11 does not name ROOT, and no criterion reads it; the role-move arm, which does not read it, holds at a root install with this change and dies without it
- **Evidence:** `tools/govkit/matrix.py#ROOT`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-61
- **Made-by:** owner
- **Origin:** written
