# TOOL-dSteadyHold-4 deviation 14 — the direct runs spell TMPDIR /d/tmp, not /tmp

**Serves:** deviation TOOL-dSteadyHold-4

- **Departs from:** `TOOL-dSteadyHold-4@rev-2` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC1 builds the fixtures under a TMPDIR spelled /tmp/<dir>
- **After:** the fixtures were built under TMPDIR=/d/tmp/sh4, an MSYS-form path inside a sanctioned scratch root
- **Cause:** builder discovery
- **Reason:** scratch-guard refuses an agent's command whose temp root is /tmp; /d/tmp/sh4 is the same class, a POSIX spelling a native python does not resolve inside a file, and the held runner's own /tmp form is observed only by the next daily held job
- **Evidence:** tools/hooks/scratch-guard.js#tmp
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-4
- **Made-by:** lease-dSteadyHold
- **Origin:** written
