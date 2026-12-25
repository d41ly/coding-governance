# TOOL-dMendedShelf-1 deviation 26 — the closing fix's replay refuses a fifth real write that a quote inside a quoted printf substitution hid

**Serves:** deviation TOOL-dMendedShelf-1

- **Departs from:** `TOOL-dMendedShelf-1@rev-3` [6. Acceptance criteria, AC4]
- **Hand-off:** spec-to-code
- **Before:** the replay's commands moved from admitted to refused that stay refused are the four writes section 3 lists
- **After:** the closing fix's replay of 2026-12-23 over 689579 distinct recorded commands moves one more, admitted at BASE and at 6a242d2483: bash scripts/unattended-bar.sh > /tmp/bar6.txt after git commit -m "$(printf '%s\n' "docs(...)..." ...)", hidden at both by the first inner quote closing the outer run; its target /tmp/bar6.txt lies under no scratch root of any session, so it stays refused, with 0 new throws
- **Cause:** builder discovery
- **Reason:** bash reads the printf substitution as a command of its own, so the redirect after it is a write the shell makes outside every scratch root, which S5 calls the fix working; keeping it admitted would mean keeping the misread close for checkCommand alone
- **Evidence:** `tools/hooks/scratch-guard.js#readCommandWalk`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-1
- **Made-by:** lease-dMendedShelf
- **Origin:** written
