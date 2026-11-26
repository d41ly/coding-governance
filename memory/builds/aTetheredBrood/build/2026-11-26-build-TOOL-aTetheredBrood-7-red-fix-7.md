# TOOL-aTetheredBrood-7 red-fix 7 — shell hygiene (a fork spent on builtin work) fixed in 18af941a

**Serves:** red-fix TOOL-aTetheredBrood-7

- **Leg:** shell hygiene (a fork spent on builtin work)
- **Red line:** tools/process-monitor/adopt-process-monitor.test.sh: the registry declares 1 site(s) at printf-subst and the scan measures 4
- **Files:** tools/process-monitor/adopt-process-monitor.test.sh
- **Commit:** 18af941a73c965e27a6165dc97d2eba18c5f6db1
- **Rerun:** python tools/gate-lint/sh_hygiene.py --spawn-idioms memory/project/spawn-idiom-sites.txt: no rise line for adopt-process-monitor.test.sh
- **Caused-by:** TOOL-aTetheredBrood-7
