# TOOL-dWellOiledMachine-1 leg-tail 9 — instruction edits (manifest checks) failed in run unattended-17978855774314051797-2023

**Serves:** leg-tail TOOL-dWellOiledMachine-1

- **Leg:** instruction edits (manifest checks)
- **Hash:** ee61aa3254497a2ad763c437aac15382f1f3974c
- **Run:** unattended-17978855774314051797-2023
- **Sha:** ca744fad5e050dc7c0c1c005889c40a9a99f13fb
- **Cause:** run:dWellOiledMachine

```
# run-gates | leg instruction edits (manifest checks) | exit 1
instruction-units: red · tools/runtime/instructions.toml · unit.hooks.gate-guard.run-lease.park.park · `text` is over its budget's 600 bytes · remedy: shorten it, or point at what holds the rest
instruction-units: red · unit.hooks.gate-guard.run-lease.park.park · a pointer names no trigger · remedy: open it with one of When, Before, After, If, For, On
instruction-units: red · tools/runtime/instructions.toml · unit.hooks.gate-guard.run-lease.unread.park · `text` is over its budget's 600 bytes · remedy: shorten it, or point at what holds the rest
instruction-units: red · unit.hooks.gate-guard.run-lease.unread.park · a pointer names no trigger · remedy: open it with one of When, Before, After, If, For, On
instruction-units: red · the fact '766964e2' (pointer) is held by unit.hooks.gate-guard.run-lease.park.park in tools/runtime/instructions.toml, unit.hooks.gate-guard.run-lease.unread.park in tools/runtime/instructions.toml · remedy: keep one unit and point at it
instruction-units: red · unit.hooks.gate-guard.run-lease.park.park · a pointer names no trigger · remedy: open it with one of When, Before, After, If, For, On
instruction-units: red · unit.hooks.gate-guard.run-lease.unread.park · a pointer names no trigger · remedy: open it with one of When, Before, After, If, For, On
instructions-edit: packs · 1 row(s) · 39 practice(s)
instructions-edit: check · 681 row(s)
instructions-edit: check · 7 red
```
