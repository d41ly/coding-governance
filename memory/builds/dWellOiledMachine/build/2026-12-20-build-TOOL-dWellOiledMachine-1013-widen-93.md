# TOOL-dWellOiledMachine-1013 widen 93 — untouched-long-blocks widened

**Serves:** widen TOOL-dWellOiledMachine-1013

- **Population:** untouched-long-blocks
- **Keys:** `tools/runtime/gate-guard.js	0608f394`, `tools/runtime/gate-guard.js	465d6560`, `tools/runtime/gate-guard.js	5e387b12`, `tools/runtime/gate-guard.js	5f0cc654`, `tools/runtime/gate-guard.js	95ef0f84`, `tools/runtime/mail-notice.js	acb294b1`, `tools/runtime/run-lease.js	7c611fa0`, `tools/runtime/stop-guard.js	26e55404`
- **Reason:** unit 28 moved these hooks from the unattended kit to the runtime kit byte for byte, so each block keeps its hash under the new path and the older widen record names the old one
- **Caused-by:** TOOL-dWellOiledMachine-1013
