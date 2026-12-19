# TOOL-dFreeFlow-14 deviation 8 — the cutoff-unfolded plant exits 0 in PLANT_EXITS and carries no derive_plant_needle entry, its needle asserted by the cutoff host arm

**Serves:** deviation TOOL-dFreeFlow-14

- **Departs from:** `TOOL-dFreeFlow-14@rev-2` [Design]
- **Hand-off:** spec-to-code
- **Before:** §4 M2 "The check (S3)": the plant `cutoff-unfolded` joins `PLANTS` and `CUTOFF_PLANTS`, with exit 1 in `PLANT_EXITS` and its own needle, `is not folded into its spec`.
- **After:** `PLANT_EXITS` grades the join's own render, which never calls `read_unfolded_records` since the spec places that call in `read_host_lines`; so `cutoff-unfolded` exits 0 there, has no `derive_plant_needle` entry, and the cutoff host arm asserts its host exit 1 and one line carrying the needle `UNFOLDED_NEEDLE`, its record and `FIX-dFixE-1@rev-1`.
- **Cause:** builder discovery
- **Reason:** with exit 1 and a needle, the plant arms' refuse and report arms read the non-host render, which prints no unfolded line and counts no finding, so both arms would red on a correct join; AC5 observes the host, where the needle lives.
- **Evidence:** `tools/memory-tree/deviation_join.py#run_plant_arms`, its cutoff host arm; a scratch probe over `build_fixture` printed refuse-findings 0, host rc 1 and the unfolded line for `cutoff-unfolded`.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-14
- **Made-by:** lease-dFreeFlow
