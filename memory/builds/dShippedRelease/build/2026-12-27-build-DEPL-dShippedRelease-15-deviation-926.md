# DEPL-dShippedRelease-15 deviation 926 — more is read before the lease is asked for

**Serves:** deviation DEPL-dShippedRelease-15

- **Departs from:** `DEPL-dShippedRelease-15@rev-8` [2, S2, S4, S6 and S13]
- **Hand-off:** spec-to-code
- **Before:** The header demands kind, grant, witness-source, probe and fallback, an environment's name is refused where git refuses it, and one lease keeps two passes apart.
- **After:** The header demands run too. A pick runs both adapters' probe and refuses on a dead one before it takes the lease. A name spelled as a day is refused. A lock file keeps two runs of one node apart.
- **Cause:** builder discovery
- **Reason:** Nothing would run a row with no argv, and nothing read the probe the header demands. The cadence row's own daily lease is run/release and the day, the ref an environment of that name would hold. Two ticks of one session read one lease as their own.
- **Evidence:** `tools/integrations/release.py#run_release_pick`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-15
- **Made-by:** lease-dShippedRelease
- **Origin:** written
