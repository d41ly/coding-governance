# DEPL-dShippedRelease-129 deviation 1026 — the world of the late close starts its lease one epoch on, so that a record can stand below its hand-over

**Serves:** deviation DEPL-dShippedRelease-129

- **Departs from:** `DEPL-dShippedRelease-129@rev-3` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** S3 writes a raw record with an epoch below the field after a real hand-over, and says nothing of the epoch the lease begins at.
- **After:** check_late_beside gives the spec run its lease at epoch 2. The rewound record says epoch 1, and the epochs that the checks of DEPL-dShippedRelease-95 and DEPL-dShippedRelease-123 name in that world move up by one.
- **Cause:** builder discovery
- **Reason:** A first holder hands over at epoch 1. Any epoch below that is no positive number, which the read of the lease answers as a dead probe and never as forged.
- **Evidence:** `tools/loop/deploy_fixture.py#check_late_beside`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-129
- **Made-by:** lease-dShippedRelease
- **Origin:** written
