# TOOL-dWellOiledMachine-8 deviation 1537 — TOOL-dWellOiledMachine-8's spec revised past rev-6

**Serves:** deviation TOOL-dWellOiledMachine-8

- **Departs from:** `TOOL-dWellOiledMachine-8@rev-6`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-8`'s spec as its header at rev-6 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-6, oldest first: at 29f30ace7, TOOL-dWellOiledMachine-8 rev-7 adds the kickoff manifest re-stamp to its write set.
- **Cause:** builder discovery
- **Reason:** the commit 29f30ace7 gives it, quoted in part: Unit 8's second pass (run wf_b555a519-10f) applied the first pass's patch and re-verified it, but the pre-commit ratchet asks for the kickoff manifest's last-audit re-stamp whenever the watched tools/gate-legs.json moves. Rev-7 adds memory/guides/SESSION-KICKOFF.md to Files touched; its guard legs are already on the section 7 line
- **Evidence:** TOOL-dWellOiledMachine-8's spec changed at 29f30ace7, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the commit 29f30ace7 carries, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
