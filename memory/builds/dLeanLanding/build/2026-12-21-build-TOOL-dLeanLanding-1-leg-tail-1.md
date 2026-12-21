# TOOL-dLeanLanding-1 leg-tail 1 — kickoff-manifest ratchet failed in run unattended-179782246465565723294-19307

**Serves:** leg-tail TOOL-dLeanLanding-1

- **Leg:** kickoff-manifest ratchet
- **Hash:** ba0d48ac8c266abf5a7d55e54104b8959c452e38
- **Run:** unattended-179782246465565723294-19307
- **Sha:** a523ad16a596ddde5d6e56acba3320b36e66584b
- **Cause:** run:dLeanLanding

```
# run-gates | leg kickoff-manifest ratchet | exit 1
MANIFEST check 5 FAILED — watched files changed since last-audit with no re-stamp at/after the change:
  memory/guides/BUILD-METHOD.md
  tools/gate-legs.json
  tools/memory-tree/check-memory-hygiene.sh
  tools/run-gates/run-gates.sh
  For each file, re-check the §B claims derived from it, update the manifest where stale, then
  re-stamp last-audit (sha = HEAD on any branch) — bundled with the watched change or as a follow-up in the
  same PR. After a merge that brought in watch-touching commits, the fresh post-merge audit +
  re-stamp is the close.
```
