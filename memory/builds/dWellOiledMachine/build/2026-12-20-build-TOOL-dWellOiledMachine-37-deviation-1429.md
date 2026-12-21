# TOOL-dWellOiledMachine-37 deviation 1429 — TOOL-dWellOiledMachine-37's spec revised past rev-4

**Serves:** deviation TOOL-dWellOiledMachine-37

- **Departs from:** `TOOL-dWellOiledMachine-37@rev-4`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-37`'s spec as its header at rev-4 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-4, oldest first: at 579fabc92, TOOL-dWellOiledMachine-37 rev-5 answers its builder's hand-back.
- **Cause:** builder discovery
- **Reason:** the commit 579fabc92 gives it, quoted in part: Unit 37's builder handed rev-4 back before any write (run wf_b4b4e687-1fa). Rev-5 gives launch_act a workspace that build_act_launch fills with its repo, adds fixture keys after the S4 filter, has the selftest copy preflight.py, records fork F4 (an explicit, empty-by-default admit_hooks used only by spike.py's capture case), observes S3 directly through check_launch_preflight, reuses launch.LaunchRefused and …
- **Evidence:** TOOL-dWellOiledMachine-37's spec changed at 579fabc92, not an ancestor of its first pass 4bc4aaf90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-08-prompt-TOOL-dWellOiledMachine-37-handback-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
