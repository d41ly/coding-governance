# TOOL-dWellOiledMachine-55 deviation 1506 — TOOL-dWellOiledMachine-55's spec revised past rev-4

**Serves:** deviation TOOL-dWellOiledMachine-55

- **Departs from:** `TOOL-dWellOiledMachine-55@rev-4`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-55`'s spec as its header at rev-4 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-4, oldest first: at 6a2ebbfe3, spec 36 rev-8 builds past its builder's divergence, and spec 55 rev-5 declares the edge back.
- **Cause:** builder discovery
- **Reason:** the commit 6a2ebbfe3 gives it, quoted in part: Unit 36's builder, run wf_7212a2f1-c2d at 2968fc365, returned spec 36 rev-7 as a divergence and committed nothing. Its findings hold at this base: policy.py#check_value refuses an enum's registry members, so AC6's pinned path and AC7's codex value never reach the resolver through policy; node a runs claude 2.1.332, so no pass captures a 2.1.292 record; the roles and workflows kits ship node fragments S8 missed …
- **Evidence:** TOOL-dWellOiledMachine-55's spec changed at 6a2ebbfe3, not an ancestor of its first pass 4bc4aaf90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-05-prompt-TOOL-dWellOiledMachine-36-build-divergence-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
