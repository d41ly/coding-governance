# TOOL-dMendedShelf-1 — acceptance ledger

**Serves:** journal TOOL-dMendedShelf-1
**Caused-by:** TOOL-dMendedShelf-1

Observed by the gov-builder pass on node d, 2026-12-23, over base `e38697ec43`, each probe loading the
edited `tools/hooks/scratch-guard.js` and the BASE copy, blob `f35df1aa`, from the run's scratch. No
gate, suite or bar ran in the pass: the `scratch-guard self-test` and the new SW94 arm's RED-first
observation are the main loop's at the close.

**Evidences:** TOOL-dMendedShelf-1
- AC1 — `scanWriteTargets` — a node probe over the 12 commands of the probe table: the edited hook names `tools/x`, `tools/F` or `a.py` for each of the 12; the BASE copy names none for 11, and `tools/x` for finding 4's here-string only.
- AC2 — `checkShellWrites` — for `agent_type` `gov-researcher` in a fixture repository under `%TEMP%` whose `.claude/roles.json` classes the role `none`: the edited hook denies all 12 commands naming the target, the BASE copy 0 of 12.
- AC3 — `readHeredocBodies` — the edited hook returns `[]` for the arithmetic shift and for `echo "<<EOF"`, and `{"open":4,"from":10,"to":17,"quoted":false}` for a real `cat <<EOF` heredoc, equal to the BASE copy's; BASE returns a body for both of the first two.
- AC4 — `checkCommand` — the replay over every recorded Bash and PowerShell command under `~/.claude/projects`, 684472 distinct commands: 0 new throws, 0 commands refused at BASE and admitted by the edit, 6 admitted at BASE and refused by the edit. 2 of the 6 are admitted under the temp root of their recording session; the other 4 are writes outside every scratch root, listed with their targets and the spellings that hid them in `2026-12-23-build-TOOL-dMendedShelf-1-deviation-3`.
- AC5 — `grep -c "SW94" tools/hooks/scratch-guard.test.sh` — 22, against 13 rows in the probe table; the SW94 node program, cut from the suite and run on its own, prints 31 rows, every one ok on the edited hook at 6a242d24; on the BASE copy every scan, deny and heads row but finding 4's here-string scan FAILs, and so do the three opener body rows, the real heredoc row reading ok.
- AC6 — `grep -n "before quotes pair" tools/hooks/README.md help/roles.md tools/hooks/scratch-guard.js` — each file answers with a line naming a comment, an escape and a here-string.
