# TOOL-dEarlyVerdict-2 deviation 4 — the hook's frozen-spec block refuses any exit but 0 and 2, not exit 1 alone

**Serves:** deviation TOOL-dEarlyVerdict-2

- **Departs from:** `TOOL-dEarlyVerdict-2@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** exit 1 sets rc=1; exit 2 prints the could-not-run line and leaves rc
- **After:** exit 0 leaves rc, exit 2 prints the could-not-run line and leaves rc, and every other exit sets rc=1
- **Cause:** builder discovery
- **Reason:** the spec names exits 1 and 2 only; a module that crashes on import, or a launcher killed by a signal, exits with another code, and deny by default refuses it rather than reading it as admitted
- **Evidence:** .githooks/pre-commit#fs_rc
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-2
- **Made-by:** lease-dEarlyVerdict
