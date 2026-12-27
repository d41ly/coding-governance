# TOOL-dIndexedDesign-1 leg-tail 1 — kickoff-manifest ratchet failed in run unattended-17983812595974444880-294053

**Serves:** leg-tail TOOL-dIndexedDesign-1

- **Leg:** kickoff-manifest ratchet
- **Hash:** 7cf4d932b6a2afe7e376409cef5711512fef4582
- **Run:** unattended-17983812595974444880-294053
- **Sha:** 6fcd3feb61b798328003330abfd1422e12650724
- **Cause:** run:dIndexedDesign

```
# run-gates | leg kickoff-manifest ratchet | exit 1
MANIFEST check 5 FAILED — watched files changed since last-audit with no re-stamp at/after the change:
  memory/guides/BUILD-METHOD.md
  tools/gate-legs.json
  tools/memory-tree/check-memory-hygiene.sh
  tools/run-gates/run-gates.sh
  tools/run-gates/run-selftests.sh
  For each file, re-check the §B claims derived from it, update the manifest where stale, then
  re-stamp last-audit (sha = HEAD on any branch) — bundled with the watched change or as a follow-up in the
  same PR. After a merge that brought in watch-touching commits, the fresh post-merge audit +
  re-stamp is the close.
```
