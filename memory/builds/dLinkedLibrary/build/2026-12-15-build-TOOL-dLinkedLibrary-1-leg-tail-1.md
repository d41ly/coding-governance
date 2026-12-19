# TOOL-dLinkedLibrary-1 leg-tail 1 — kickoff-manifest ratchet failed in run unattended-179734513323012220667-264894

**Serves:** leg-tail TOOL-dLinkedLibrary-1

- **Leg:** kickoff-manifest ratchet
- **Hash:** dcc8ea3a0a206dc0af70c7d12da6dedce34c0a0a
- **Run:** unattended-179734513323012220667-264894
- **Sha:** bb692598e1dd1b81f5d70ed7ab8c380a3073465e
- **Cause:** run:dLinkedLibrary

```
# run-gates | leg kickoff-manifest ratchet | exit 1
MANIFEST check 5 FAILED — watched files changed since last-audit with no re-stamp at/after the change:
  .memory-tree.conf
  memory/guides/BUILD-METHOD.md
  skills/session-kickoff/manifest-check.sh
  tools/memory-tree/check-memory-hygiene.sh
  tools/run-gates/run-gates.sh
  For each file, re-check the §B claims derived from it, update the manifest where stale, then
  re-stamp last-audit (sha = HEAD on any branch) — bundled with the watched change or as a follow-up in the
  same PR. After a merge that brought in watch-touching commits, the fresh post-merge audit +
  re-stamp is the close.
```
