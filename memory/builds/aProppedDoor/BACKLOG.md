# aProppedDoor — asks

## Asks
- TOOL-aProppedDoor-9 · filed 2026-12-26 · AN AUDIT CALLS A UNIT BUILT IN ITS OWN WORKTREE STALLED. `--audit` reads the last write and the last commit of the run's own tree, and the unit harness builds in a worktree of its own, so on 2026-12-26 it read TOOL-aProppedDoor-2 STALLED while its builder was at work, and the remedy it printed was to stop it · seen `tools/unattended/unattended.sh` matching `unattended-audit: %s` · accept a unit whose pass worktree holds a write inside the bound reads PROGRESSING, and one whose worktree is silent past it reads STALLED

## Dispositions
- SEV · TOOL-aProppedDoor-9 · MED · a run that obeys the remedy kills a working builder
- KEEP · TOOL-aProppedDoor-9 · outside this build's goal, so a later build of the audit takes it
