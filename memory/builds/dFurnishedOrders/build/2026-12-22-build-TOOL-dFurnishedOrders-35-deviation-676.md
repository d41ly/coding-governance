# TOOL-dFurnishedOrders-35 deviation 676 — gov now holds a source-mode receipt

**Serves:** deviation TOOL-dFurnishedOrders-35

- **Departs from:** `TOOL-dFurnishedOrders-35@rev-2` [goal]
- **Hand-off:** spec-to-code
- **Before:** The goal says gov holds no install receipt, and the design calls its source-mode receipt a deferred one
- **After:** gov tracks `.governance/install.json` in source mode; the kit-source rule is tested first, so it answers for gov whatever that receipt lists
- **Cause:** builder discovery
- **Reason:** The receipt landed after the spec base; before this unit its rows left the withheld suites and the files of govkit in the scan, and the witness exited 1 on them
- **Evidence:** `tools/govkit/steps/retired_dispatch_args.py#derive_call_sites`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-35
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
