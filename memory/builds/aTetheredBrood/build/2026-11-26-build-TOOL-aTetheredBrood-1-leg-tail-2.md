# TOOL-aTetheredBrood-1 leg-tail 2 — kickoff-manifest ratchet failed in run unattended-179570549259491225845-1512045

**Serves:** leg-tail TOOL-aTetheredBrood-1

- **Leg:** kickoff-manifest ratchet
- **Hash:** 23b45def75b5c692bd67a55f50130885d7e67059
- **Run:** unattended-179570549259491225845-1512045
- **Sha:** b1513d01d97b3368ebe4233d0242f786c50d1c77
- **Cause:** run:aTetheredBrood

```
# run-gates | leg kickoff-manifest ratchet | exit 1
MANIFEST check 5 FAILED — watched files changed since last-audit with no re-stamp at/after the change:
  tools/gate-legs.json
  tools/run-gates/run-gates.sh
  For each file, re-check the §B claims derived from it, update the manifest where stale, then
  re-stamp last-audit (sha = HEAD on any branch) — bundled with the watched change or as a follow-up in the
  same PR. After a merge that brought in watch-touching commits, the fresh post-merge audit +
  re-stamp is the close.
```
