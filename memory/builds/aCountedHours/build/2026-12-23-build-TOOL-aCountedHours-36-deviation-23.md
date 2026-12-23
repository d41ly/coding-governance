# TOOL-aCountedHours-36 deviation 23 — the search for the old notice finds more than its writers and their suite

**Serves:** deviation TOOL-aCountedHours-36

- **Departs from:** TOOL-aCountedHours-36@rev-1 [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** a search for the old notice's words over the tracked tree finds the two writers and their suite
- **After:** it also finds the summary line of the install-prefix check, which is another sentence, and records of earlier builds; none reads the notice, so nothing more was changed
- **Cause:** builder discovery
- **Reason:** the claim holds inside the unattended kit alone, which is what AC4 searches
- **Evidence:** tools/check-install-prefix.sh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-36
- **Made-by:** lease-aCountedHours
- **Origin:** written
