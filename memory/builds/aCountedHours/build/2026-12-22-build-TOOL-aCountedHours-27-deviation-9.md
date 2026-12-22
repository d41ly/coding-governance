# TOOL-aCountedHours-27 deviation 9 — arm 24's frame fixture lists an entry point

**Serves:** deviation TOOL-aCountedHours-27

- **Departs from:** `TOOL-aCountedHours-27@rev-1` [2. Scope (IN) / S7]
- **Hand-off:** spec-to-code
- **Before:** one new self-test arm holds every case, and no older arm is named as changing
- **After:** check_frame_cases, unit 26's cases in arm 24, also stages spec.md in its fixture repository and gives its good framing an open naming it
- **Cause:** builder discovery
- **Reason:** that fixture hands the builder a spec, so S3 refuses its framing without open and its frame-valid case would fail
- **Evidence:** tools/roles/render_agents.py#check_frame_cases
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-27
- **Made-by:** lease-aCountedHours
- **Origin:** written
