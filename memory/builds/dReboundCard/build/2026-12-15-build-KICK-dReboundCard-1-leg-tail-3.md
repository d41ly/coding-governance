# KICK-dReboundCard-1 leg-tail 3 — kickoff-manifest ratchet failed in run unattended-179727959553655325272-1128514

**Serves:** leg-tail KICK-dReboundCard-1

- **Leg:** kickoff-manifest ratchet
- **Hash:** ed41d8bee6a8b526bc535b8856d75157d3aa622e
- **Run:** unattended-179727959553655325272-1128514
- **Sha:** 68f9380fa7a7711453049154bcfa8778ebf4215c
- **Cause:** run:dReboundCard

```
# run-gates | leg kickoff-manifest ratchet | exit 1
MANIFEST check 5 FAILED — watched files changed since last-audit with no re-stamp at/after the change:
  skills/session-kickoff/manifest-check.sh
  For each file, re-check the §B claims derived from it, update the manifest where stale, then
  re-stamp last-audit (sha = HEAD on any branch) — bundled with the watched change or as a follow-up in the
  same PR. After a merge that brought in watch-touching commits, the fresh post-merge audit +
  re-stamp is the close.
```
