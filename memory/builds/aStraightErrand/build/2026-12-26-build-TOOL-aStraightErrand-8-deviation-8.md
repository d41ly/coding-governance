# TOOL-aStraightErrand-8 deviation 8 — a backslash is a separator too, so the name is matched whole

**Serves:** deviation TOOL-aStraightErrand-8

- **Departs from:** TOOL-aStraightErrand-8@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** S3 compares the parent folder and the name as text, and the name carries -build-<unit>-, so a path with .. in it fails
- **After:** check_state_record matches the whole name, a date, -build-<unit>- and then only word characters, dots and hyphens, so a backslash fails too
- **Cause:** builder discovery
- **Reason:** The parent is split at the forward slash, and on Windows a name holding backslashes and .. passes that test and still leaves the folder
- **Evidence:** tools/roles/close_pass.py check_state_record; a state naming such a path, closed in a scratch repository, left the file it reaches in place
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-8
- **Made-by:** lease-aStraightErrand
- **Origin:** written
