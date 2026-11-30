# TOOL-aTetheredBrood-1 leg-tail 9 — kickoff-manifest ratchet failed in run unattended-1795801130993636943-2440765

**Serves:** leg-tail TOOL-aTetheredBrood-1

- **Leg:** kickoff-manifest ratchet
- **Hash:** 74eb92a644d1b98e888807a06f8e87560664aab5
- **Run:** unattended-1795801130993636943-2440765
- **Sha:** ddab0f4e147392bcf007ed415055c4bff22c6dae
- **Cause:** run:aTetheredBrood

```
# run-gates | leg kickoff-manifest ratchet | exit 1
MANIFEST check 5 FAILED — watched files changed since last-audit with no re-stamp at/after the change:
  tools/run-gates/run-gates.sh
  For each file, re-check the §B claims derived from it, update the manifest where stale, then
  re-stamp last-audit (sha = HEAD on any branch) — bundled with the watched change or as a follow-up in the
  same PR. After a merge that brought in watch-touching commits, the fresh post-merge audit +
  re-stamp is the close.
```
