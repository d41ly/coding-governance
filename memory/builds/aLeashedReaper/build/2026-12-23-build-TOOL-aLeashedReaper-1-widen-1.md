# TOOL-aLeashedReaper-1 widen 1 — shell-role widened

**Serves:** widen TOOL-aLeashedReaper-1

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.sh`, `tools/run-gates/pass-legs.sh`, `tools/run-gates/run-gates.test.sh`, `tools/run-gates/run-gates.evidence.test.sh`
- **Reason:** the runner lists processes by bash builtins, records each leg start and ends its own leftover, the pass-leg wrapper watches for the first leg, and the arms for both sit in the two suites that already hold them
- **Caused-by:** TOOL-aLeashedReaper-1
