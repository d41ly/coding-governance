# TOOL-aQueuedLanding-1 deviation 18 — an attended landing's holder is a digest and never the machine or a path

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-2 [4. Design / Data model]
- **Hand-off:** spec-to-code
- **Before:** with no `--slug` the ticket's holder is `<host>:<absolute git dir>`, and AC4 observes a holder that ends in the clone's git dir
- **After:** the holder is `attended:` and the first twelve characters of `git hash-object` over that value; the landing prints the value on its own stderr, on the line that says the ticket was taken; arm 67 asserts that the pushed object holds neither part
- **Cause:** review finding
- **Reason:** the ticket is pushed to a remote others read, so the spec's form published the machine's name and a local path
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md item M1, tools/push-main.sh#TICKET_CLONE
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
