# TOOL-dIndexedDesign-1 leg-tail 5 — spawn budget (forks per hot entrypoint) failed in run unattended-17983812595974444880-294053

**Serves:** leg-tail TOOL-dIndexedDesign-1

- **Leg:** spawn budget (forks per hot entrypoint)
- **Hash:** eb1671ef10c635d7f24c01491714be3af11afeae
- **Run:** unattended-17983812595974444880-294053
- **Sha:** 6fcd3feb61b798328003330abfd1422e12650724
- **Cause:** run:dIndexedDesign

```
# run-gates | leg spawn budget (forks per hot entrypoint) | exit 1
fork-count: calibrated — the specimen's 5 fork(s) counted exactly
fork-count: ok unattended-status · measured 51 · ceiling 51 · base 57
fork-count: ok unattended-plan-handover · measured 216 · ceiling 216 · base 1100
fork-count: RED check-unattended · measured 838 · ceiling 834 · delta +4 · base 709 — the sites the most forked subshells first traced at:
    150 tools/unattended/check-unattended.sh@8491aa62:5906
    66 tools/unattended/check-unattended.sh@8491aa62:6573
    52 tools/unattended/check-unattended.sh@8491aa62:5779
    48 tools/unattended/check-unattended.sh@8491aa62:6572
    39 tools/unattended/check-unattended.sh@8491aa62:5767
    37 tools/unattended/check-unattended.sh@8491aa62:5703
    30 tools/unattended/check-unattended.sh@8491aa62:5901
    18 _:44
    16 _:21
    13 tools/unattended/check-unattended.sh@8491aa62:5873
fork-count:   a site that grew by one can tie below these ten: run --only check-unattended --sites here and at the parent, and diff the two
fork-count: ok run-gates-1leg · measured 60 · ceiling 60 · base 72
fork-count: ok run-gates-2leg · measured 62 · ceiling 62 · base 97
fork-count: RED memory-hygiene · measured 194 · ceiling 193 · delta +1 · base 219 — the sites the most forked subshells first traced at:
    4 tools/memory-tree/check-memory-hygiene.sh@937c445c:1015
    4 tools/memory-tree/check-memory-hygiene.sh@937c445c:1107
    4 tools/memory-tree/check-memory-hygiene.sh@937c445c:1234
    4 tools/memory-tree/check-memory-hygiene.sh@937c445c:1514
    3 tools/memory-tree/check-memory-hygiene.sh@937c445c:899
    3 tools/memory-tree/check-memory-hygiene.sh@937c445c:900
    3 tools/memory-tree/check-memory-hygiene.sh@937c445c:901
    3 tools/memory-tree/check-memory-hygiene.sh@937c445c:902
    3 tools/memory-tree/check-memory-hygiene.sh@937c445c:908
    3 tools/memory-tree/check-memory-hygiene.sh@937c445c:1037
fork-count:   a site that grew by one can tie below these ten: run --only memory-hygiene --sites here and at the parent, and diff the two
fork-count: ok manifest-check · measured 76 · ceiling 76 · base 108
fork-count: ok check-wiring · measured 46 · ceiling 46 · base 55
fork-count: 6 passed · 2 red · 0 skipped — a skipped row is not a pass
```
