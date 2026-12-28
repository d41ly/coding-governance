# DEPL-dShippedRelease-77 widen 40 — shell-role widened

**Serves:** widen DEPL-dShippedRelease-77

- **Population:** shell-role
- **Keys:** `tools/integrations/engines/compose-systemd-host.sh`
- **Reason:** S1, S3 and S5 read the unit, its containers and the file of a swap inside the lock on the host, where no Python need be
- **Caused-by:** DEPL-dShippedRelease-77
