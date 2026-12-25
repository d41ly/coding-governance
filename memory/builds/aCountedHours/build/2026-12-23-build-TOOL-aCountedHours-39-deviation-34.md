# TOOL-aCountedHours-39 deviation 34 — the walk keeps out two pairs the table of tests does not list

**Serves:** deviation TOOL-aCountedHours-39

- **Departs from:** TOOL-aCountedHours-39@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the table asks check_path_held of the candidate's paths alone, and asks for no path of the candidate alone
- **After:** the generator pairing is asked the other way round too, and no unit starts beside a group member that declares no path
- **Cause:** builder discovery
- **Reason:** check_path_held reads an index in its rows alone, so a candidate declaring the index beside an open generator was named and --dispatch refused it; a first unit with no path proves nothing about the second
- **Evidence:** tools/unattended/unattended.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-39
- **Made-by:** lease-aCountedHours
- **Origin:** written
