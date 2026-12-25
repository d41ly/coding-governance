# TOOL-dRedeemedHarness-1 leg-tail 3 — spawn budget (forks per hot entrypoint) failed in run unattended-17981796902453626617-1263374

**Serves:** leg-tail TOOL-dRedeemedHarness-1

- **Leg:** spawn budget (forks per hot entrypoint)
- **Hash:** f1888aab9e4050cd7e84f24e864ceb0037d3295b
- **Run:** unattended-17981796902453626617-1263374
- **Sha:** 5613188226b183c47aab20a19cb79d97c493c7b5
- **Cause:** run:dRedeemedHarness

```
# run-gates | leg spawn budget (forks per hot entrypoint) | exit 1
fork-count: calibrated — the specimen's 5 fork(s) counted exactly
fork-count: ok unattended-status · measured 51 · ceiling 51 · base 57
fork-count: ok unattended-plan-handover · measured 216 · ceiling 216 · base 1100
fork-count: RED check-unattended · measured 838 · ceiling 834 · delta +4 · base 709 — the sites the most forked subshells first traced at:
    144 check-unattended.sh:5906
    66 check-unattended.sh:6573
    52 check-unattended.sh:5779
    48 check-unattended.sh:6572
    39 check-unattended.sh:5767
    37 check-unattended.sh:5703
    30 check-unattended.sh:5901
    18 _:44
    16 _:21
    13 check-unattended.sh:5873
fork-count:   a site that grew by one can tie below these ten: run --only check-unattended --sites here and at the parent, and diff the two
fork-count: ok run-gates-1leg · measured 60 · ceiling 60 · base 72
fork-count: ok run-gates-2leg · measured 62 · ceiling 62 · base 97
fork-count: ok memory-hygiene · measured 193 · ceiling 193 · base 219
fork-count: ok manifest-check · measured 76 · ceiling 76 · base 108
fork-count: ok check-wiring · measured 46 · ceiling 46 · base 55
fork-count: 7 passed · 1 red · 0 skipped — a skipped row is not a pass
```
