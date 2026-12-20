# TOOL-dWellOiledMachine-1 deviation 1304 — TOOL-dWellOiledMachine-1's spec revised past rev-7

**Serves:** deviation TOOL-dWellOiledMachine-1

- **Departs from:** `TOOL-dWellOiledMachine-1@rev-7`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-1`'s spec as its header at rev-7 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-7, oldest first: at 438d78cc9, unit 1 rev-8 — a launch carries its grant as one --settings mapping, never project settings.
- **Cause:** builder discovery
- **Reason:** the commit 438d78cc9 gives it, quoted in part: The builder of TOOL-dWellOiledMachine-1 (wf_29fb1389-cbb) observed on claude 2.1.332 that an untrusted workspace ignores project permissions.allow, so neither the spike's fixture nor run_live_session's planned allow rule granted anything …
- **Evidence:** TOOL-dWellOiledMachine-1's spec changed at 438d78cc9, not an ancestor of its first pass 4bc4aaf90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-04-prompt-TOOL-dWellOiledMachine-1-grant-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
