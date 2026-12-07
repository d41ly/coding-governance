# TOOL-dWellOiledMachine-2 red-fix 32 — govkit selfcheck fixed in ad563768

**Serves:** red-fix TOOL-dWellOiledMachine-2

- **Leg:** govkit selfcheck
- **Red line:** govkit: gate leg 'runtime next tails' has no row in tools/govkit/subject-pins.tsv — a NEW leg reds until its subject is on the record
- **Files:** tools/govkit/subject-pins.tsv, tools/runtime/next.py
- **Commit:** ad56376843a570ac16dde0f517b067c06b9c8b89
- **Rerun:** python tools/govkit/govkit.py selfcheck: no problem line (wrote 237 subject pins, the leg pinned repo · declarations)
- **Caused-by:** TOOL-dWellOiledMachine-2
