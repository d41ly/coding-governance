# TOOL-dFurnishedOrders-72 red-fix 32 — shell hygiene (a loop fed by a command substitution) fixed in 37d1534a

**Serves:** red-fix TOOL-dFurnishedOrders-72

- **Leg:** shell hygiene (a loop fed by a command substitution)
- **Red line:** tools/unattended/check-driver-populations.sh: a loop is fed by `<<<` holding a command substitution, and no registry row declares it (1 site(s))
- **Files:** tools/unattended/check-driver-populations.sh, tools/unattended/check-driver-populations.test.sh
- **Commit:** 37d1534af9df6620ad7ffce1d8434e5a512977bf
- **Rerun:** OWED · VERIFYING · its last run was fail at d508e7d3
- **Caused-by:** TOOL-dFurnishedOrders-72
