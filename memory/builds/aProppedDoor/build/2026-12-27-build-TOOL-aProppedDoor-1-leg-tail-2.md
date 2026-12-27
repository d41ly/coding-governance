# TOOL-aProppedDoor-1 leg-tail 2 — kickoff-manifest ratchet failed in run unattended-17983568788956398715-3967587

**Serves:** leg-tail TOOL-aProppedDoor-1

- **Leg:** kickoff-manifest ratchet
- **Hash:** 27192893e97b9a00c1bf7390e5a34989b066d839
- **Run:** unattended-17983568788956398715-3967587
- **Sha:** 1d8c95f61e0613fb49607f6ab440c395cc3f73aa
- **Cause:** run:aProppedDoor

```
# run-gates | leg kickoff-manifest ratchet | exit 1
MANIFEST check 5 FAILED — watched files changed since last-audit with no re-stamp at/after the change:
  memory/guides/BUILD-METHOD.md
  skills/session-kickoff/manifest-check.sh
  tools/gate-legs.json
  tools/memory-tree/check-memory-hygiene.sh
  tools/run-gates/run-gates.sh
  For each file, re-check the §B claims derived from it, update the manifest where stale, then
  re-stamp last-audit (sha = HEAD on any branch) — bundled with the watched change or as a follow-up in the
  same PR. After a merge that brought in watch-touching commits, the fresh post-merge audit +
  re-stamp is the close.
```
