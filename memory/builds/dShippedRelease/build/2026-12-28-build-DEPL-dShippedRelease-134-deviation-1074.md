# DEPL-dShippedRelease-134 deviation 1074 — the line is the remote's own, so a clone that is only behind reads no dead probe

**Serves:** deviation DEPL-dShippedRelease-134

- **Departs from:** `DEPL-dShippedRelease-134@rev-4` [1, 2 S1 and 6 AC1 AC2]
- **Hand-off:** spec-to-code
- **Before:** read_first_parent_line returns the local default branch's first-parent line, and a clone behind the remote, with a release on a commit it lacks, prints nothing and dead probe.
- **After:** read_first_parent_line is not minted. read_release_line, as DEPL-dShippedRelease-124 left it, fetches the line the remote advertises after the records, so a clone that is only behind stops at the newest release as every other clone does. The dead read is left for a release on a commit no first-parent commit of that line is, which a rewritten default branch or a release of another branch leaves. The case pick-stale-clone drives both, over a clone that lacks the commit.
- **Cause:** builder discovery
- **Reason:** The defect the criteria are red on, a promotion over a release that was dropped, is still reachable by a rewritten branch alone. A refusal of a clone that is only behind would stop a tick that has every fact it needs.
- **Evidence:** `tools/integrations/release.py#read_release_line`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-134
- **Made-by:** lease-dShippedRelease
- **Origin:** written
