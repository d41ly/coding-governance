# DEPL-dShippedRelease-144 deviation 1361 — the arm of the lander reads two lines of the kit, and takes the remote head for main

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-6` [2 S22, S26 and S37, 6 AC14]
- **Hand-off:** spec-to-code
- **Before:** `--prepare` prints one `mint: integrations` line.
- **After:** It prints two, the raise and the accepted stop, and the arm asks for one of each. The arm is 24b. Its clone sets the head of its remote to `main` after the plant is pushed, or the lander would take the branch that the suite was cloned from for the default one.
- **Cause:** builder discovery
- **Reason:** The stop has a line of its own since DEPL-dShippedRelease-122, and a landing that lost it would have run no regenerate.
- **Evidence:** `tools/push-main.test.sh#remove_clone_conf`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
