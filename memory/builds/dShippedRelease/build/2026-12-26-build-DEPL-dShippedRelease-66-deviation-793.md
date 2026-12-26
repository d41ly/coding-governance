# DEPL-dShippedRelease-66 deviation 793 — the kickoff manifest is re-stamped with the conf

**Serves:** deviation DEPL-dShippedRelease-66

- **Departs from:** `DEPL-dShippedRelease-66@rev-3` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the Files touched list names `.memory-tree.conf` and not `memory/guides/SESSION-KICKOFF.md`.
- **After:** that manifest's `last-audit` is re-stamped in the pass commit, and no claim of its body moved.
- **Cause:** builder discovery
- **Reason:** the manifest watches the conf, and the pre-commit hook refuses a watched file staged without the re-stamp.
- **Evidence:** `skills/session-kickoff/manifest-check.sh`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-66
- **Made-by:** lease-dShippedRelease
- **Origin:** written
