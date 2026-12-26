# TOOL-aStraightErrand-8 — acceptance ledger

**Serves:** log TOOL-aStraightErrand-8
**Caused-by:** TOOL-aStraightErrand-8

The builder's observations, by single probes. No gate, no suite and no self-test arm ran in the pass, so AC4 has no line
here: the main loop observes `check_close_pass_arm` against both programs and adds it.

**Evidences:** TOOL-aStraightErrand-8
- AC1 — `close_pass.py` — by one probe over a scratch git repository: unit 1's ledger stayed byte-identical at HEAD, unit 2's commit held a ledger named for unit 2, and the deviation record of unit 1's faulted run stayed on disk; both were seen failing against the program at 62acdee9b0
- AC2 — `close_pass.py` — by the same probe: both ledgers of unit 2 stand at HEAD, the first unchanged, and the corrected rerun after a missing path added one ledger; seen failing against 62acdee9b0
- AC3 — `.state.json` — edited to name a ledger and a deviation record of unit 1 and two paths with `..` in them: all four files stayed as they were, four `note:` lines named them, and the run committed; seen failing against 62acdee9b0
- AC5 — `grep -n "pass file"` — `help/roles.md` and `tools/roles/README.md` each print a line saying that the path may be used again for another unit or a later pass
- AC4 — `check_close_pass_arm` — called alone by the main loop: against `close_pass.py` of 62acdee9b0 it stopped at the case that compares the ledgers, and against e1fbf83a83 its 18 assertions held
- seen-red — `roles render selftest` — red `62acdee9b0` — green `e1fbf83a83` — the program of the commit before unit 8 put back under arm 31
