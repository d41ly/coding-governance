# DEPL-dShippedRelease-114 deviation 1006 — a deferred return is told apart after the landing is read, and a finished review outranks it

**Serves:** deviation DEPL-dShippedRelease-114

- **Departs from:** `DEPL-dShippedRelease-114@rev-5` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 holds every return that reads deferred-platform and leaves the field pending.
- **After:** A return whose report is null and whose exit is deferred-platform is held, exit 3, before any other key is read. One that holds a report, or no report key, is refused by that key, exit 2. A landing disposed already is printed as it stands, exit 0, over a deferred return too. The line ends on a dash where the return names no agent.
- **Cause:** builder discovery
- **Reason:** The table of section 4 gives the row to a null report alone. A late or repeated return must not tell a session to hold on a review that is finished, and an empty list of agents would leave a line with nothing after its last separator.
- **Evidence:** `tools/loop/deploy_items.py#derive_deferred_agents`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-114
- **Made-by:** lease-dShippedRelease
- **Origin:** written
