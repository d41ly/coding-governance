# TOOL-dWellOiledMachine-49 deviation 1483 — TOOL-dWellOiledMachine-49's spec revised past rev-5

**Serves:** deviation TOOL-dWellOiledMachine-49

- **Departs from:** `TOOL-dWellOiledMachine-49@rev-5`
- **Hand-off:** spec-revised
- **Before:** `TOOL-dWellOiledMachine-49`'s spec as its header at rev-5 reads it.
- **After:** the spec as these commits changed it under a header that stayed at rev-5, oldest first: at e5b98db60, TOOL-dWellOiledMachine-7 rev-8 and -43 rev-8 ship each refuse pack with its own refusal rows, and -66 retires.
- **Cause:** builder discovery
- **Reason:** the commit e5b98db60 gives it, quoted in part: Unit 7's rev-7 builder (wf_2a3080b8-cbd) handed back: CLOSED unit 31's load_fragment refuses a refuse-class pack with no refusal list, so the act-binding packs could not wait for unit 66 to add their rows. Spec 43's admission pack had the same flaw. Each unit now ships its pack's rows and rule lines; 66 is WONTDO, superseded by 7, and 49's edge to it is re-pointed to 7
- **Evidence:** TOOL-dWellOiledMachine-49's spec changed at e5b98db60, not an ancestor of its first pass 05478df90.
- **Risk:** additive
- **Approver:** spec writer, the gov-spec-writer pass the brief `2026-12-13-prompt-TOOL-dWellOiledMachine-7-rev8-brief` framed, under the chain's `author-recorded` value (`PLAY-dClosedLoop-4`)
- **Follow-through:** ask TOOL-dWellOiledMachine-62
- **Caused-by:** TOOL-dWellOiledMachine-62
