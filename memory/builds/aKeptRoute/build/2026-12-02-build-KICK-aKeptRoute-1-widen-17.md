# KICK-aKeptRoute-1 widen 17 — shell-role widened

**Serves:** widen KICK-aKeptRoute-1

- **Population:** shell-role
- **Keys:** `tools/gate-lint/fork-count.sh`
- **Reason:** the fork-count leg read a row the owner's opt-in block had skipped as a stale ceiling of 0; four lines print that row as skipped instead
- **Caused-by:** KICK-aKeptRoute-1
