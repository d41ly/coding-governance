# TOOL-dHeldStamp-2 deviation 1 — the unparsable-base staged break reds the plant at its first render, not at step 8

**Serves:** deviation TOOL-dHeldStamp-2

- **Departs from:** `TOOL-dHeldStamp-2@rev-1` [4. Design, staged-break table; 6. AC3 Red when]
- **Hand-off:** spec-to-code
- **Before:** read_base_list raising ti.TagError(_why) wherever read_base_rows answers None turns the unparsable base row red, so step 8 exits 2
- **After:** the plant is built as specced; that break also fires at step 1 where no base resolves, so the plant dies on a missing list before step 8 and prints no unparsable base line, and the break that reds that row alone raises only where _why says does not parse
- **Cause:** builder discovery
- **Reason:** read_base_rows answers None for no base, no home and an unparsable home alike, and the first render of check_held has no remote, so a break keyed on None alone fires there first; the arm itself is sound and reds on the narrowed break
- **Evidence:** tools/memory-tree/ratchet.py#read_base_rows answers (None, why) at its three exits; a probe of the literal break ended in FileNotFoundError inside check_held read_rows at step 1, and the narrowed break printed arm FAIL code-enrich held unparsable base with the refusal naming the count x
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dHeldStamp under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dHeldStamp-2
- **Made-by:** lease-dHeldStamp
- **Origin:** written
