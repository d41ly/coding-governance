# TOOL-dWellOiledMachine-54 deviation 1503 — TOOL-dWellOiledMachine-54's spec revised past rev-7

**Serves:** deviation TOOL-dWellOiledMachine-54

- **Departs from:** `TOOL-dWellOiledMachine-54@rev-7`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-54`'s spec as its header at rev-7 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-7, oldest first: at dd3c98f8d, spec TOOL-dWellOiledMachine-54 rev-8, offer read as - until its verb lands and the preset check's call site in policy.py.
- **Cause:** builder discovery
- **Reason:** the commit dd3c98f8d gives it, quoted in part: Unit 54's builder handed the unit back unbuilt. Spec 54 rev-7 read a lease's offer through a verb dPlacedRequest has not landed (TOOL-dPlacedRequest-112), and its preset check could only fire from policy.py#validate, a file neither Files touched nor the dispatch named …
- **Evidence:** TOOL-dWellOiledMachine-54's spec changed at dd3c98f8d, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-15-prompt-TOOL-dWellOiledMachine-54-offer-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
