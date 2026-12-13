# TOOL-dWellOiledMachine-12 widen 36 — spec-token-waivers widened

**Serves:** widen TOOL-dWellOiledMachine-12

- **Population:** spec-token-waivers
- **Keys:** `runtime session-binding fixtures <- skills/session-kickoff/manifest-check.sh`
- **Reason:** Unit 12 added the runtime session-binding fixtures leg and its guard on skills/session-kickoff/manifest-check.sh after aScoutedSeam's DEPL-1 and KICK-1 specs were written (2026-10-11). Those specs belong to another build and predate the guard; the leg runs in the full bar regardless.
- **Caused-by:** TOOL-dWellOiledMachine-12
