# TOOL-aQueuedLanding-1 widen 5 — shell-role widened

**Serves:** widen TOOL-aQueuedLanding-1

- **Population:** shell-role
- **Keys:** `tools/push-main.sh`, `tools/push-main.test.sh`
- **Reason:** the lander's rows are the ticket's base line, its second read at the drop and the wait that outlives a failed poll, which run inside its landing loop and its exit trap; the suite's rows are its arms 76 to 86, which use that block's fixture
- **Caused-by:** TOOL-aQueuedLanding-1
