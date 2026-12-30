# TOOL-aForeignRunner-3 widen 3 — shell-role widened

**Serves:** widen TOOL-aForeignRunner-3

- **Population:** shell-role
- **Keys:** `tools/unattended/lib-unattended.sh`, `tools/unattended/check-brief-recorded.sh`, `tools/unattended/check-brief-recorded.test.sh`, `tools/unattended/check-pass-order.sh`, `tools/unattended/check-pass-order.test.sh`, `tools/unattended/check-unattended.test.sh`
- **Reason:** a cold brief-recorded run reads its misses in batches: the candidate map and the file lists in the library, the prefetch in the leg, one call in the pass-order leg, and the arms of all three; each row is derived from the measured count of its file
- **Caused-by:** TOOL-aForeignRunner-3
