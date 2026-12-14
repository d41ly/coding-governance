# TOOL-dEarlyRed-6 deviation 1 — three more passages named the head count line as what two runs rewrite

**Serves:** deviation TOOL-dEarlyRed-6

- **Departs from:** `TOOL-dEarlyRed-6@rev-1` [S3]
- **Hand-off:** spec-to-code
- **Before:** S3 rewrites the module docstring's byte-parity claim and the render_view docstring, and names no other passage
- **After:** the module docstring's findings list, the check_view_merge docstring and its finding message now say the amended rows two runs rewrite, not the head count line
- **Cause:** builder discovery
- **Reason:** with the count out of the head the view has no head count line, so three passages naming it as the merge conflict line would state a false fact
- **Evidence:** `tools/memory-tree/asbuilt_view.py#check_view_merge`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-6
- **Made-by:** lease-dEarlyRed
