# TOOL-aPunctualBrief-2 — the two roles arms seen red, then green

**Serves:** journal TOOL-aPunctualBrief-2
**Caused-by:** TOOL-aPunctualBrief-2

The main loop took these readings on node `a`, 2027-01-01, in a scratch clone at the fix pass's commit. Each arm ran directly: arm 32 and arm 31 in process, with the
self-test's own policy stub, and arm 81 as its block alone behind the suite's helpers. Each break was one edit, read, and taken back.

- As built: arm 32 reads 15 assertions and none failed, arm 31 reads 32 and none failed, arm 81 reads 4 and none failed (PINNED at `fa2fdd612b`).
- The call taken out of `render_handoff`: 12 of arm 32's 15 fail, the refused renders among them, and arm 31 stands.
- The call taken out of the `facts` branch: arm 81's `refused` and `unanswered` fail, and its two other assertions stand.

**Evidences:** TOOL-aPunctualBrief-2

- seen-red — `roles render selftest` — red `fa2fdd612b` — green `fa2fdd612b` — by arm 32 in process: the call of `check_brief_row` taken out of `render_handoff`
- seen-red — `roles adopter self-test` — red `fa2fdd612b` — green `fa2fdd612b` — by arm 81's block: the call of `check_brief_row` taken out of the `facts` branch
