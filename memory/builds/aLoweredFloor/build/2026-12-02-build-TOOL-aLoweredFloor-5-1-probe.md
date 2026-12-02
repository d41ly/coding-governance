# TOOL-aLoweredFloor-5 — the F1 probe: the fork counter with the agent marker absent

**Serves:** research TOOL-aLoweredFloor-5
**Made-by:** agent
**Caused-by:** TOOL-aLoweredFloor-5

Run by the main loop on node `a` on 2026-12-02 at a1f697141, with no other bar on the node, after the owner approved the scrub. The command is the one the spec's F1 names. Its whole output follows.

```
fork-count: calibrated — the specimen's 5 fork(s) counted exactly
fork-count: ok unattended-status · measured 51 · ceiling 51 · base 57
fork-count: ok unattended-plan-handover · measured 216 · ceiling 216 · base 1100
fork-count: RED check-unattended · measured 834 · ceiling 809 · delta +25 · base 709 — the sites the most forked subshells first traced at:
    141 check-unattended.sh:5730
    75 check-unattended.sh:6381
    54 check-unattended.sh:6380
    48 check-unattended.sh:5603
    36 check-unattended.sh:5591
    34 check-unattended.sh:5527
    27 check-unattended.sh:5725
    18 _:44
    16 _:21
    12 check-unattended.sh:5697
fork-count:   a site that grew by one can tie below these ten: run --only check-unattended --sites here and at the parent, and diff the two
fork-count: ok run-gates-1leg · measured 58 · ceiling 58 · base 72
fork-count: ok run-gates-2leg · measured 60 · ceiling 60 · base 97
fork-count: ok memory-hygiene · measured 193 · ceiling 193 · base 219
fork-count: ok manifest-check · measured 76 · ceiling 76 · base 108
fork-count: ok check-wiring · measured 46 · ceiling 46 · base 55
fork-count: 7 passed · 1 red · 0 skipped — a skipped row is not a pass
exit 1
```
