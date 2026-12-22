# TOOL-dFurnishedOrders-8 deviation 618 — a slice of a document the install does not hold renders as not installed

**Serves:** deviation TOOL-dFurnishedOrders-8

- **Departs from:** `TOOL-dFurnishedOrders-8@rev-4` [design]
- **Hand-off:** spec-to-code
- **Before:** a slice tag that does not resolve refuses the render, and only a missing tag resolver degrades.
- **After:** where the document registry places the tag's document at a path the tree lacks, the slice is one not-installed line and one note, in the render and in R3; a missing section of a present document still refuses.
- **Cause:** builder discovery
- **Reason:** the review protocol ships only in the review-harness kit, which is not a default, so a default install would refuse every render over the three reviewing roles.
- **Evidence:** `tools/roles/roles_lib.py#check_slices`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-8
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
