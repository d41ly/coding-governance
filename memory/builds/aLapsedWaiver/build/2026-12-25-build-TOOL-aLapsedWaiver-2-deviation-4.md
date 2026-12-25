# TOOL-aLapsedWaiver-2 deviation 4 — an exit 0 at the push prints one line where the local default branch left commits out

**Serves:** deviation TOOL-aLapsedWaiver-2

- **Departs from:** TOOL-aLapsedWaiver-2@rev-3 [§4 At the push]
- **Hand-off:** spec-to-code
- **Before:** the table of exits at the push says that the hook does nothing on exit 0, and AC11 asks the first push of a side branch to land and print `refs/heads/main`.
- **After:** the verb always prints one count line, and the hook forwards it on exit 0 only where it says what the local default branch left out. Every other exit 0 stays silent.
- **Cause:** builder discovery
- **Reason:** the two statements cannot both hold for a push that lands under the local default branch, and the acceptance criterion is the one that says what the pusher needs to see.
- **Evidence:** a first push of `side` to an empty remote in the hook fixture lands and prints `1 commit(s) graded · 3 left out, on refs/heads/main` with the commands that end the cause.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aLapsedWaiver-2, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLapsedWaiver-2
- **Made-by:** owner
- **Origin:** written
