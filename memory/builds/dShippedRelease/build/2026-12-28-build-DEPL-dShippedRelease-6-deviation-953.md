# DEPL-dShippedRelease-6 deviation 953 — the compose swap brings a project up from the files it was made from

**Serves:** deviation DEPL-dShippedRelease-6

- **Departs from:** `DEPL-dShippedRelease-6@rev-6` [2, S3]
- **Hand-off:** spec-to-code
- **Before:** The swap runs docker compose -p, the unit, --env-file, the engine's file, and up -d.
- **After:** The same command, with the project directory, the compose files and the env files that compose itself wrote on the running containers, each of those env files before the engine's own, and GOV_IMAGE in its environment too. After either host's swap the digest is read again inside the lock, and a swap that changed nothing is refused with its reason.
- **Cause:** builder discovery
- **Reason:** Run from a transport's home directory the command as stated finds no compose file, and an --env-file takes the place of the project's own .env, so its other variables would be lost. A GOV_IMAGE exported on the host outranks the file. A compose file that does not name GOV_IMAGE makes up -d a success that swapped nothing.
- **Evidence:** `tools/integrations/engines/compose-systemd-host.sh#run_compose_swap`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-6
- **Made-by:** lease-dShippedRelease
- **Origin:** written
