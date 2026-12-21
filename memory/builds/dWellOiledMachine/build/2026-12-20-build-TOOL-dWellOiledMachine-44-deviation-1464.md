# TOOL-dWellOiledMachine-44 deviation 1464 — TOOL-dWellOiledMachine-44's spec revised past rev-8

**Serves:** deviation TOOL-dWellOiledMachine-44

- **Departs from:** `TOOL-dWellOiledMachine-44@rev-8`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-44`'s spec as its header at rev-8 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-8, oldest first: at 3fbcd9c96, spec 44 rev-9 carries each event's commit message or record bytes, the record events with them, and every mail event.
- **Cause:** builder discovery
- **Reason:** the commit 3fbcd9c96 gives it, quoted in part: Unit 44's builder handed rev-8 back unbuilt: every governance commit is built over an empty tree (build_gov_commit), so a put of the commit tree's files carried nothing the mail reader, the card reader or the secret scan reads. Rev-9 puts the commit message for a refs/gov event and the path and bytes for a record event, carries record events, holds every mail event, and parses held messages as the local readers do
- **Evidence:** TOOL-dWellOiledMachine-44's spec changed at 3fbcd9c96, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-16-prompt-TOOL-dWellOiledMachine-44-payload-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
