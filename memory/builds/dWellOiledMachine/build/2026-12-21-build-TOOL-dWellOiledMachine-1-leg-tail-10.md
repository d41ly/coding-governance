# TOOL-dWellOiledMachine-1 leg-tail 10 — instruction units (schema, one fact) failed in run unattended-17978855774314051797-2023

**Serves:** leg-tail TOOL-dWellOiledMachine-1

- **Leg:** instruction units (schema, one fact)
- **Hash:** b9bcf4333cadecc09283dbb90971015afc390a45
- **Run:** unattended-17978855774314051797-2023
- **Sha:** ca744fad5e050dc7c0c1c005889c40a9a99f13fb
- **Cause:** run:dWellOiledMachine

```
# run-gates | leg instruction units (schema, one fact) | exit 1
instruction-units: red · tools/runtime/instructions.toml · unit.hooks.gate-guard.run-lease.park.park · `text` is over its budget's 600 bytes · remedy: shorten it, or point at what holds the rest
instruction-units: red · tools/runtime/instructions.toml · unit.hooks.gate-guard.run-lease.unread.park · `text` is over its budget's 600 bytes · remedy: shorten it, or point at what holds the rest
instruction-units: schema · 635 row(s) · 2 red
```
