# TOOL-aWarnedSuite-2 red-fix 5 — encoding posture (text IO names its encoding) fixed in c9e566a7

**Serves:** red-fix TOOL-aWarnedSuite-2

- **Leg:** encoding posture (text IO names its encoding)
- **Red line:** encoding-posture: 1 finding(s) over 158 tracked *.py. Text IO with no encoding= decodes with the platform default, which is cp1251/cp1252 on a Windows node.
- **Files:** tools/check-slow-suites.py
- **Commit:** c9e566a746698532dc47448655211cb388863d2b
- **Rerun:** bash tools/run-gates/pass-legs.sh --base fbb08bae6 at c9e566a74: gates GREEN, 28/28 legs passed
- **Caused-by:** TOOL-aWarnedSuite-2
