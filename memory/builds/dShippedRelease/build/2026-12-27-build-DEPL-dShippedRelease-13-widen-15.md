# DEPL-dShippedRelease-13 widen 15 — shell-role widened

**Serves:** widen DEPL-dShippedRelease-13

- **Population:** shell-role
- **Keys:** `tools/push-main.sh`, `tools/push-main.test.sh`, `tools/run-gates/post-merge.sh`, `tools/unattended/unattended.sh`
- **Reason:** S1 and S2 make the post-merge script publish one verdict per landed commit from the detached run itself, S4 lets the lander start that bar by commit, and the driver gains the --deploy core door; the verdict's judging and the patch a red files are Python in deploy_items.py
- **Caused-by:** DEPL-dShippedRelease-13
