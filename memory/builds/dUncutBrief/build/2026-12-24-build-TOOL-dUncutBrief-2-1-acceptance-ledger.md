# TOOL-dUncutBrief-2 — acceptance ledger

**Serves:** log TOOL-dUncutBrief-2
**Caused-by:** TOOL-dUncutBrief-2

One builder pass over `0696757dd3`. No merge bar, no self-test suite and no slice of one ran in it. Each
line below is a direct probe of the pass's working tree. The spec's probe ran first on the unedited tree,
where `answers`, `refused` and `one-line` printed `ok` and the other eight printed `MISS`, as section 6 says.
The new plants of `tools/roles/render_agents.py` were cut from the file and run over a stub render built on
`read_framing` and `render_framing_blocks`: all nine checks held. The self-test holding them has not run, and
its red on the old reader and green at the unit are owed to the main loop at the close.

**Evidences:** TOOL-dUncutBrief-2
- AC1 — `probe.py` — `five` and `mixed` printed `ok`; before the edit both printed `MISS`.
- AC2 — `probe.py` — `forged`, `open-fence`, `twice` and `preamble` printed `ok`; before the edit all four printed `MISS`.
- AC3 — `probe.py` — `one-line` printed `ok` before and after the edit.
- AC4 — `probe.py` — `answers`, `other-order`, `refused` and `wrapped` printed `ok`; before the edit `other-order` and `wrapped` printed `MISS`.
- AC5 — `grep -c 'belong to no field' tools/roles/README.md help/roles.md` — it printed 1 for each file.
