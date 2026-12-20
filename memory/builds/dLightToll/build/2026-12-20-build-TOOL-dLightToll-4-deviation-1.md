# TOOL-dLightToll-4 deviation 1 — the show form also hands over a path holding a NUL

**Serves:** deviation TOOL-dLightToll-4

- **Departs from:** `TOOL-dLightToll-4@rev-1` [§4 The answer rule]
- **Hand-off:** spec-to-code
- **Before:** The show form is admitted when its path does not open with `./` or `../` and holds no line break.
- **After:** The show form also refuses a path holding a NUL, so that call goes to the real `subprocess.run`.
- **Cause:** builder discovery
- **Reason:** `git cat-file --batch` cuts its question at the NUL and answers the shorter path, where the real call raises ValueError; S2 asks for an answer byte for byte as git gives it.
- **Evidence:** `tools/chain-packet.py#SHOW_SPEC`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-4
- **Made-by:** owner
- **Origin:** written
