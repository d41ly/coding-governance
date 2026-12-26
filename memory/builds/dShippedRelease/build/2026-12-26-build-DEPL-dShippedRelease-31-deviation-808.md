# DEPL-dShippedRelease-31 deviation 808 — the adopter register's home is a glob at any prefix, since the registry ships and spells no kit path

**Serves:** deviation DEPL-dShippedRelease-31

- **Departs from:** `DEPL-dShippedRelease-31@rev-5` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** the `adopter-register` row's home is the literal path of the register under gov's own tool root
- **After:** the home is `**/adopters.toml`, which matches that one tracked file
- **Cause:** builder discovery
- **Reason:** the record-kind registry ships to adopters, and the install-prefix ban refuses a kit path spelled in a shipped file
- **Evidence:** `tools/check-install-prefix.sh`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-31
- **Made-by:** lease-dShippedRelease
- **Origin:** written
