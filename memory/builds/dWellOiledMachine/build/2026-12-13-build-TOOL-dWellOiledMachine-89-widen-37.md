# TOOL-dWellOiledMachine-89 widen 37 — spec-token-waivers widened

**Serves:** widen TOOL-dWellOiledMachine-89

- **Population:** spec-token-waivers
- **Keys:** `runtime points registry <- tools/runtime/supervise.py`
- **Reason:** spec 89 (CLOSED, frozen) touches tools/runtime/supervise.py, which the runtime points registry leg guards since unit 56; the close's full bar runs that leg, so the §7 line it lacks loses no coverage
- **Caused-by:** TOOL-dWellOiledMachine-89
