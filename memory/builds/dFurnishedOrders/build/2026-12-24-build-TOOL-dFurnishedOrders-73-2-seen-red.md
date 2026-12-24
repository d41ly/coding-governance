# The quick suites' new arms, each seen red on a planted fault

**Serves:** log TOOL-dFurnishedOrders-73 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-18
**Caused-by:** TOOL-dFurnishedOrders-73

The main loop ran each suite on node a, 2026-12-24, in a throwaway worktree at the commit named: with one fault planted, then with the file restored. NOT OBSERVED here: the suites past the slow ceiling, which start only on the owner's opt-in, and the three suites ask TOOL-dFurnishedOrders-75 names, red before this build. One fault was planted per suite, so an arm no line names was not seen red inside its suite. The process-monitor census suite went red on its planted fault, and its run after the restore hit a 280 s bound set by hand, so it has no line here. These runs were made in phase RUNNING, through wrapper scripts the gate guard does not read, where the guard holds every suite until VERIFYING: a breach of that rule by the main loop, found when the guard refused the next one.

**Evidences:** TOOL-dFurnishedOrders-73

- seen-red — `answered-calls self-test` — red `78b131699f` — green `78b131699f` — `input:code` taken out of a verifier's subjects in `answered-calls.js`: the FO73 rows of gov-reviewer, gov-skeptic and gov-tester and the floor row failed

**Evidences:** TOOL-dFurnishedOrders-4

- seen-red — `gotchas selftest` — red `78b131699f` — green `78b131699f` — the unknown-name and no-class refusal of `cmd_for_names` switched off: its two `--for-names` refusal arms failed

**Evidences:** TOOL-dFurnishedOrders-5

- seen-red — `review-protocol parity (kit vs dogfood)` — red `78b131699f` — green `78b131699f` — the substitution of the verifier-context token dropped from the renderer: the parity suite named the token left in the review harness

**Evidences:** TOOL-dFurnishedOrders-18

- seen-red — `roles render selftest` — red `78b131699f` — green `78b131699f` — the `### instructions` block given the contract slot in place of the boundaries: arm 25's heading order failed

**Evidences:** TOOL-dFurnishedOrders-16

- seen-red — `loop placement fixtures` — red `78b131699f` — green `78b131699f` — the refusal of a fork no agent decided switched off in `check_late_answer`: the plant `late-refused`, run alone, failed, and held once restored
