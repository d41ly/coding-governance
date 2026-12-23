# TOOL-dMendedMail-16 deviation 14 — the kickoff manifest is re-stamped beside the runner's edit

**Serves:** deviation TOOL-dMendedMail-16

- **Departs from:** `TOOL-dMendedMail-16@rev-1` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names `tools/run-gates/run-gates.sh` and no `memory/guides/SESSION-KICKOFF.md`
- **After:** the manifest's `last-audit` line is written too, with this pass's time and base; no other line of it moves
- **Cause:** builder discovery
- **Reason:** the manifest's `watch:` line holds the runner, so a commit that edits it re-reads the manifest and stamps it. Its lines on the bar and on the attribution still hold, since the comparator moved with its behaviour unchanged.
- **Evidence:** `memory/guides/SESSION-KICKOFF.md`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedMail under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedMail-16
- **Made-by:** lease-dMendedMail
- **Origin:** written
