# TOOL-aStraightErrand-1 deviation 5 — close_pass.py holds seven functions the inventory does not name

**Serves:** deviation TOOL-aStraightErrand-1

- **Departs from:** TOOL-aStraightErrand-1@rev-2 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Inventory: `close_pass.py` mints `read_pass_file`, `derive_input_key`, `write_mark`, `write_ledger`, `render_message` and `run_pass`
- **After:** It mints `read_state`, `write_state`, `read_mark_age`, `derive_kept_answer`, `derive_ledger_path`, `derive_refusal` and `main` as well
- **Cause:** builder discovery
- **Reason:** The state file, the join and the refusal each need a reader, and the naming lexicon admits each name
- **Evidence:** tools/roles/close_pass.py
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-1
- **Made-by:** lease-aStraightErrand
- **Origin:** written
