# DEPL-dShippedRelease-78 deviation 1386 — an answer nobody reads is refused, and one that a seeded conf holds is written there

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-17@rev-8` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** `cmd_install` hands its answers to `cmd_intake`, which writes the ones its kits need.
- **After:** `cmd_intake` records each answer that a descriptor of gov's names, of the selection or not, and `memory_root` always. Any other but `prefix` is refused by its key before a byte is written. In the one pass, `write_answered_defaults` puts the answer over the default in the conf that the adopter just seeded.
- **Cause:** builder discovery
- **Reason:** The review records an answer of the selected kits alone. The leg `policy fixtures` hands `intake` the answers of a kit it did not select, and a kit added later reads them from the same file. With the descriptor's answer alone the memory-tree kit still rendered under `memory/`, since its adopter reads its own conf.
- **Evidence:** `tools/govkit/govkit.py#read_recordable_answers`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
