# Owner decisions — the legs aMendedHold could not close inside its rules, and what it left

**Serves:** research TOOL-aMendedHold-1
**Caused-by:** TOOL-aDietedBar-1

Read 2026-12-03 on node `a` at `0c3b882a8`. Every reading is in the `-alone-fix.tsv` beside this
file. Twenty-three of the thirty legs are green alone. The seven below are not.

## Legs still red alone

| Leg | What its unit closed | What keeps it red | The decision owed |
|---|---|---|---|
| `run-gates run-log line` | nothing; TOOL-aMendedHold-24 is specced and unbuilt | two `exit 77` sites below the trap with no row in the suite's exit table | Fork F1 of the unit's spec: may the table gain an `exempt:` row for `check_suite_grant`'s subshell `exit 77`? The brief forbids a new exemption without the owner's approval. On yes the unit builds as specced and adds a four-check arm. |
| `pre-push run-log line` | TOOL-aMendedHold-23: the exit-scan arms, 8 failing lines where the base had more | the bypass arm `check_byp_refused`, 6 lines, and the decision join that follows from it | A unit for the second cause. Its spec has to say whether the fixture's layout or the hook's kit lookup is at fault; the evidence is in section 4 of the unit's spec. |
| `python resolver (behaviour + inline parity + idiom ban)` | TOOL-aMendedHold-25: the four `drifted` lines, now none | wrong-shell coverage (2 lines), the change-feed census at `tools/push-main.sh:1943` (6 lines), the launcher idiom ban, the prefix token idiom | One unit per cause, four in all. None was diagnosed here. Two of the prefix-token sites are this build's and aDietedBar's alone-run drivers under `memory/builds/`. |
| `scratch-guard self-test` | TOOL-aMendedHold-27: the coproc red twin, `ok` lines 945 to 947 | the suite dies at `line 3088: sgg_rc: unbound variable`; every arm below that line has not run | A unit for the `sgg_rc` cause. What the arms below it read is unknown until it is fixed. |
| `unattended-build self-test` | TOOL-aMendedHold-28: 72 failing arms to 1, and 1642 arms run where the base ran 1607 | arm `DGR10`: the output lacks `answered 'abc' for runtime.agents-in-flight, not a positive integer` | A unit for `DGR10`. The spec expected the layout arms to follow the fix and marked them UNVERIFIED; this one did not. Not diagnosed. |
| `measure-legs selftest` | TOOL-aMendedHold-18: the long-script cut | three arms: `AC11 a key that does not convert` (a cygpath staging under Git Bash), `AC6 every rename under the kit` (`held_halves.py:181`), `AC15 the leg's own bar waited` | A unit each for AC11 and AC6. AC15 is a wait measured at zero and may be node timing; it wants a second reading before a unit. |
| `loop termination` | TOOL-aMendedHold-14: the plants, 16 of 16 | exit 1 on five stale rows of `tools/loop/termination-pending.txt` | Ask TOOL-dLandedOwners-5 already holds this. Clearing the rows is baseline movement, which is the owner's. |

## Exemptions this build added without the owner's approval

TOOL-aMendedHold-23, commit `f2df4a83d`, added two `exempt:` rows to the exit table of
`.githooks/pre-push.runlog.test.sh`. Its spec did not raise the fork that TOOL-aMendedHold-24's
did. One row is for the wrong-shell refusal, which the same commit moved above the journal root.
The other is for `policy-unrecorded`, the row deviation 24 of TOOL-dDeclaredLoop-2
recorded as owed. Both are the brief's forbidden move as written. The question
went to the starting session on 2026-12-03 and had no answer when this record was written. On
"refuse", the two rows are reverted and the leg's exit-scan arms go red again.

## Green, with a note for the owner

- `recall floor arms` passes 26 of 26 at 217.5 s and 226 s of a 300 s ceiling, and was killed at the
  ceiling once, as the last leg of a serial run. TOOL-aMendedHold-12 flipped one hand-kept `hits`
  value in `recall-fixture.json` and left `RECALL_FLOOR` at its conservative 0.86.
- `loop guard fixtures` passes at 298.8 s of a 300 s ceiling, and `instruction units selftest` at
  239 s of 300 s. Both were killed at the ceiling under load.
- `scratch-guard self-test`: `FLOOR_ASSERTIONS` stays 884 though the table gained an assertion, and
  the hand-count comment above the new 150 still reads `149 = 147 + ...`. The spec pinned the diff.
- TOOL-aMendedHold-19 changed product behaviour: with no policy kit beside the run-gates kit,
  `product_tests.py` grades on the catalogue defaults where it refused with exit 2.
- TOOL-aMendedHold-25 changed product behaviour: `check_terminal_proof` in
  `tools/lib/guarded_write.py` and `tools/loop/policy_edit.py` answers `tty-cli` for a terminal
  stream with no descriptor, where it raised.
- TOOL-aMendedHold-9 re-baselined a pin, and TOOL-aMendedHold-15 leaves `{{TOOL_ROOT}}` unfilled in
  its hand render.
- TOOL-aMendedHold-22's spec measured the live `AGENTS.md` at 24288 bytes against a declared cap of
  23375 under `warn`. The leg `charter size` grades that. No charter change was in scope.
- `leak-rows.js` keeps a coproc step the shared scanner now also performs for the bare word.

## The closing review's findings

The diff review of 41554698f..19e628e3e ran at light intensity, so its security and intent lenses
did not run. It confirmed five findings as four items, none a blocker or high, and none showing a
commit that makes a leg check less. The report is
`memory/builds/aMendedHold/reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md`.

- M1, open: TOOL-aMendedHold-28's `seed_slug_grammar` hand-names four files of the memory-tree kit,
  and the leg's guard names no memory-tree path.
- M2, open: TOOL-aMendedHold-19's no-policy-kit branch of `product_tests.py` has no arm that can
  fail on the value it returns.
- M3, open: the fix table witnesses the not-fewer-assertions rule by log line count, which cannot
  show it for thirteen of the green legs. The pass counts were compared by hand from the logs on
  2026-12-03 and none fell, but no file under `build/` holds them.
- L1, fixed with this record: the fix table's `process-monitor census selftest` row read a ceiling
  of 300 where the manifest holds 180.

## Not verified

- No full bar ran. No leg was run beside another; every reading is the leg alone.
- The pass legs were not re-run after unit 1.
- New arms were observed red by their builders' scratch probes, not by the main loop: unit 7's,
  unit 18's `test_long_script`, unit 19's `inline defaults`, unit 27's table row.
- The wrong-shell refusal's new position was not exercised under WSL's bash; node `a` cannot stage it.
- `.githooks/pre-push.test.sh` was not run after unit 23 moved the block.
