# DEPL-dBlankedReceipt-5 red-fix 2 — shell hygiene (a fork spent on builtin work) fixed in eed875d7

**Serves:** red-fix DEPL-dBlankedReceipt-5

- **Leg:** shell hygiene (a fork spent on builtin work)
- **Red line:** tools/memory-tree/check-memory-hygiene.sh: the registry declares 28 site(s) at var-pipe and the scan measures 29
- **Files:** memory/guides/SESSION-KICKOFF.md, tools/memory-tree/check-memory-hygiene.sh
- **Commit:** eed875d73c0b9862a7be0aec819f7467d807abb4
- **Rerun:** python tools/gate-lint/sh_hygiene.py over the leg's own arguments exited 0 at eed875d7, every registered site matching the scan
- **Caused-by:** DEPL-dBlankedReceipt-5
