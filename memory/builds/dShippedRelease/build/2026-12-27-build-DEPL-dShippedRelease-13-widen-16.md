# DEPL-dShippedRelease-13 widen 16 — spawn-idiom-sites widened

**Serves:** widen DEPL-dShippedRelease-13

- **Population:** spawn-idiom-sites
- **Keys:** `tools/push-main.test.sh	cat-file`
- **Reason:** the suite's new rows read the verdict and outcome refs this build's lander writes, and a ref holding a blob has no other reader in git
- **Caused-by:** DEPL-dShippedRelease-13
