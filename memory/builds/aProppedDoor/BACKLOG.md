# aProppedDoor — asks

## Asks
- TOOL-aProppedDoor-9 · filed 2026-12-26 · AN AUDIT CALLS A UNIT BUILT IN ITS OWN WORKTREE STALLED. `--audit` reads the last write and the last commit of the run's own tree, and the unit harness builds in a worktree of its own, so on 2026-12-26 it read TOOL-aProppedDoor-2 STALLED while its builder was at work, and the remedy it printed was to stop it · seen `tools/unattended/unattended.sh` matching `unattended-audit: %s` · accept a unit whose pass worktree holds a write inside the bound reads PROGRESSING, and one whose worktree is silent past it reads STALLED
- TOOL-aProppedDoor-10 · filed 2026-12-26 · THE CARD STILL SAYS A BUILD WAITS FOR KICKOFF'S GO. The kickoff fact `repo.kickoff.f08` tells every card that an attended build runs after kickoff's go, and since TOOL-aProppedDoor-4 the kickoff opens each build as a run and waits for no word. The policy key `instructions.edit` lets an agent only propose, so the owner runs this from the repository's root, in a terminal: ``python tools/playbook/instructions_edit.py edit --manifest overlay --tag repo.kickoff.f08 --text 'A code build opens as a run from kickoff'"'"'s Step 5, and `/build` opens one the owner asked, in words he typed, to attend.' --build aProppedDoor --unit TOOL-aProppedDoor-4 --mark semantic`` · seen `.governance/instructions.toml` matching `after kickoff's go` · accept `.governance/instructions.toml` holds no `after kickoff's go`, and a new card prints the new sentence

## Dispositions
- SEV · TOOL-aProppedDoor-9 · MED · a run that obeys the remedy kills a working builder
- KEEP · TOOL-aProppedDoor-9 · outside this build's goal, so a later build of the audit takes it
- SEV · TOOL-aProppedDoor-10 · LOW · the old fact speaks only of an attended build, and /build itself says what to do there
- KEEP · TOOL-aProppedDoor-10 · the policy key instructions.edit withholds the write from every agent, so it waits for the owner
