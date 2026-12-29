# DEPL-dShippedRelease-7 deviation 1120 — git's own trace says that no remote was asked, not a PATH shim

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [6 Acceptance criteria AC7]
- **Hand-off:** spec-to-code
- **Before:** The plant's PATH shim for git logs each spawn, and a spawn reds.
- **After:** The plants leg and source-mode run under GIT_TRACE and read it: the local reads are in it and ls-remote is not.
- **Cause:** builder discovery
- **Reason:** On Windows a process starts git.exe and never a script of that name on PATH, so the shim would log nothing and pass.
- **Evidence:** `tools/run-gates/check_currency.py#read_trace`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
