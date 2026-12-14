# DEPL-dBlankedReceipt-4 deviation 8 — add_leg_reader copies every reader DESCRIPTOR_KEYS cites under run-gates, not leg_factory.py alone

**Serves:** deviation DEPL-dBlankedReceipt-4

- **Departs from:** `DEPL-dBlankedReceipt-4@rev-2` [§4 add_leg_reader]
- **Hand-off:** spec-to-code
- **Before:** add_leg_reader copies KIT_DIRS["run-gates"] / "leg_factory.py" alone into the scratch gov
- **After:** add_leg_reader copies each reader DESCRIPTOR_KEYS cites under the run-gates kit: leg_factory.py, product_tests.py, remote_verdict.py and verdict_backends.py
- **Cause:** builder discovery
- **Reason:** once leg_factory.py is copied the run-gates directory exists, so arm 3e grades every reader cited under it and the scratch gov reds naming product_tests.py, verdict_backends.py and remote_verdict.py does not exist; a probe over a scratch gov holding leg_factory.py alone printed five product_tests.py findings, and none with all four copied
- **Evidence:** tools/govkit/selftest.py#add_leg_reader
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-4
- **Made-by:** lease-dBlankedReceipt
