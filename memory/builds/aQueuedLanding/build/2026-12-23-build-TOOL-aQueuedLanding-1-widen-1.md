# TOOL-aQueuedLanding-1 widen 1 — shell-role widened

**Serves:** widen TOOL-aQueuedLanding-1

- **Population:** shell-role
- **Keys:** `tools/push-main.sh`, `tools/push-main.test.sh`
- **Reason:** the lander is shell on main and the landing ticket runs inside its landing loop and its traps, so moving the ticket out means moving the lander; the suite's rows are its arms 64 to 75
- **Caused-by:** TOOL-aQueuedLanding-1
