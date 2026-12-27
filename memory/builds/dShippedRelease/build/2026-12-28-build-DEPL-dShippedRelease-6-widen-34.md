# DEPL-dShippedRelease-6 widen 34 — shell-role widened

**Serves:** widen DEPL-dShippedRelease-6

- **Population:** shell-role
- **Keys:** `tools/integrations/engines/compose-systemd-host.sh`
- **Reason:** S2 puts the compare-and-swap in one POSIX script on the host, where the lock and the live digest are and no Python need be
- **Caused-by:** DEPL-dShippedRelease-6
