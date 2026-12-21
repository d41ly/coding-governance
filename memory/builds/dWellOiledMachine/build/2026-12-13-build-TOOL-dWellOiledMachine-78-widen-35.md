# TOOL-dWellOiledMachine-78 widen 35 — spec-token-waivers widened

**Serves:** widen TOOL-dWellOiledMachine-78

- **Population:** spec-token-waivers
- **Keys:** `runtime points registry <- tools/runtime/resume-tick.sh`
- **Reason:** Spec 78 (CLOSED, frozen) and its order-30 siblings 80, 83 and 89 name tools/runtime/resume-tick.sh in Files touched, a path that does not exist: the tick lives at tools/unattended/resume-tick.sh (unit 78's builder, M3 fold). The guard of leg runtime points registry fires on a path no unit writes.
- **Caused-by:** TOOL-dWellOiledMachine-78
