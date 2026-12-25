# TOOL-aLapsedWaiver-3 deviation 15 — two bullets of the supersede list open on more than another build's id

**Serves:** deviation TOOL-aLapsedWaiver-3

- **Departs from:** TOOL-aLapsedWaiver-3@rev-4 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** two bullets of "What this supersedes" open on another build's id and a colon, which the hygiene engine's check 13 reads as this folder claiming that id.
- **After:** both say in what the id is superseded before the colon. No behaviour of the unit changes.
- **Cause:** review finding
- **Reason:** the whole-tree hygiene run over the combined landing line refused both ids as claimed by two build folders. The quick checks of the unit's own branch do not run check 13.
- **Evidence:** the hygiene run over 7b38843687 (PINNED 2026-12-25).
- **Risk:** additive
- **Approver:** author, the landing session, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLapsedWaiver-3
- **Made-by:** owner
- **Origin:** written
