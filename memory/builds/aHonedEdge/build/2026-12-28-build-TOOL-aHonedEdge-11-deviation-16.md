# TOOL-aHonedEdge-11 deviation 16 — the closure holds 558 gate files and not 555

**Serves:** deviation TOOL-aHonedEdge-11

- **Departs from:** `TOOL-aHonedEdge-11@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the closure holds 555 files at c75b0b7145, 252 more than the rule of before, and all matches of a name's end count
- **After:** 558 files at c75b0b7145, 255 more, PINNED on 2026-12-28, since all matches count; tools/lib/commit_trailers.py, tools/lib/pyrun.sh and tools/playbook/fixtures/composition.py are the three beside the 555
- **Cause:** builder discovery
- **Reason:** the figure 555 comes out only where the end of a path counts when it has one match, which is looser than the rule the section states
- **Evidence:** tools/improve/prove.py#scan_named
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-11
- **Made-by:** lease-aHonedEdge
- **Origin:** written
