# TOOL-dMendedMail-15 widen 2 — spawn-idiom-sites widened

**Serves:** widen TOOL-dMendedMail-15

- **Population:** spawn-idiom-sites
- **Keys:** `tools/push-main.test.sh	cat-file`, `tools/unattended/unattended.sh	var-pipe`
- **Reason:** unit 15 adds one site to each: row 20b of tools/push-main.test.sh reads its race counter with cat, and check_gate_laps in tools/unattended/unattended.sh pipes the captured answer through sed, as run_verdict_route does
- **Caused-by:** TOOL-dMendedMail-15
