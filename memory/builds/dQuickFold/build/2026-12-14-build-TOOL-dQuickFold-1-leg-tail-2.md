# TOOL-dQuickFold-1 leg-tail 2 — kickoff-manifest ratchet failed in run unattended-179727326439220918045-803452

**Serves:** leg-tail TOOL-dQuickFold-1

- **Leg:** kickoff-manifest ratchet
- **Hash:** f76cc9629e70718c89e63f2a312a18e07f637b3a
- **Run:** unattended-179727326439220918045-803452
- **Sha:** 299d69ee32f3345c623b9d5dc1530629070f124e
- **Cause:** run:dQuickFold

```
# run-gates | leg kickoff-manifest ratchet | exit 1
MANIFEST check 5 FAILED — watched files changed since last-audit with no re-stamp at/after the change:
  memory/guides/BUILD-METHOD.md
  tools/memory-tree/check-memory-hygiene.sh
  For each file, re-check the §B claims derived from it, update the manifest where stale, then
  re-stamp last-audit (sha = HEAD on any branch) — bundled with the watched change or as a follow-up in the
  same PR. After a merge that brought in watch-touching commits, the fresh post-merge audit +
  re-stamp is the close.
```
