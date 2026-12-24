# TOOL-dMendedShelf-9 — acceptance ledger

**Serves:** log TOOL-dMendedShelf-9
**Caused-by:** TOOL-dMendedShelf-9

Observed by the gov-builder pass on node d, 2026-12-23, over base `58227b05a8`, whose
`tools/roles/adopt-roles.test.sh` is blob d623d750. The probe is a scratch script that sources the
suite's prelude and fixture helpers (its lines 93 to 254, `TMP_ROOT` a short directory under `%TEMP%`
in place of its `mktemp`) and then one arm's block alone, from its `# ---- arm <n> (` line to the next
arm's. No gate, suite or bar ran in the pass: the roles adopter self-test whole, and the `New arm:`
line's RED-first observation, are the main loop's at the close, and the held suite's run is owed to the
owner's `slow suites:`.

## F1 — the probe, run first, before any edit

Arm 36's render at BASE, `handoff.py render --role gov-spec-writer --build tFix --unit TOOL-tFix-1
--input spec=... --stdout`, its task section read through `roles_lib.read_unfenced_lines`:

- fact count: `8`
- head count, the `### brief:` and `### input:` heads: `7`
- facts naming `nothing.md`: `[]`, none
- the eighth fact is `<!-- gov:fact key=cmd:f04af730aa9e:7cc24880234c class=witnessed -->`, under a
  `### task:reuse` head the case's filter does not count, holding `not searched — no codebase-map kit
  holding house_index.py in this install`

So a count departs from 7: the render hands a block the fixture's `reads:` line does not name. That
block is the reuse slot `TOOL-dLinkedLibrary-2` S8 makes the `task:reuse` block of every role a named
unit is rendered for (`tools/roles/handoff.py#read_reuse_slot`, appended to `reads` as `task:reuse?`),
a recorded design and not a defect, so the case moves rather than the render: deviation 17.

**Evidences:** TOOL-dMendedShelf-9
- AC1 — `tools/roles/adopt-roles.test.sh` arm 31 alone under the probe — at BASE `ac6b 0`, `ac4b 0` and `ac6a 0`, `ac6b` and `ac6a` with the evidence line `the unit join is unarmed — ... no memory-tree kit holding design_lib.py in this install`, `ac4b` exit 2 with a traceback out of the fixture's `tools/playbook/load_sets.py`, and `ac6c 1`; at the tip, with `design_lib.py` and `tree_lib.py` rows in the copy loop beside `replay_scorer.py`, all ten cases print `1`, `ac6c` among them, and the arm reads `fail=0`.
- AC2 — `tools/roles/adopt-roles.test.sh` arm 36 alone under the probe — at BASE `facts 0`, with F1's `8` facts, `7` heads and `nothing.md` list `[]` recorded above; at the tip the case counts the `task` family's heads and wants `8` with `### task:reuse` among them, `facts 1` prints, and every other case of the arm stays `1`.
- AC3 — `grep -n 'selftest-budgets.txt@974dbcd3:125' memory/builds/dMendedShelf/BACKLOG.md` — one hit, the ask TOOL-dMendedShelf-14, filed through `gov_record.py new ask` with an `accept` clause and the held log's `held: roles adopter self-test KILLED at its 566s bound, exit 124` for run 51049694464, in this build's backlog addressed to the owner of `tools/run-gates/` (deviation 18); `TOOL-dQuietDisk-49` stays open, the spec's status line `advances` it and closes nothing; the pass's staged set holds no path of `tools/run-gates/`, so `selftest-budgets.txt` does not move.
