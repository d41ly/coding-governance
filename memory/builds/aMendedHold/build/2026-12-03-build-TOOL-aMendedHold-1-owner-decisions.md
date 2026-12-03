# Owner decisions — the legs aMendedHold could not close inside its rules, and what it left

**Serves:** research TOOL-aMendedHold-1
**Caused-by:** TOOL-aDietedBar-1

Read 2026-12-03 on node `a` at `0c3b882a8`. Every reading is in the `-alone-fix.tsv` beside this
file. Twenty-three of the thirty legs are green alone. Six are red, listed below, and one is built and unread.

## Legs still red alone

| Leg | What its unit closed | What keeps it red | The decision owed |
|---|---|---|---|
| `pre-push run-log line` | TOOL-aMendedHold-23: the exit-scan arms, 8 failing lines where the base had more | the bypass arm `check_byp_refused`, 6 lines (PINNED), and the decision join that follows from it | A unit for the second cause. Its spec has to say whether the fixture's layout or the hook's kit lookup is at fault; the evidence is in section 4 of the unit's spec. |
| `python resolver (behaviour + inline parity + idiom ban)` | TOOL-aMendedHold-25: the four `drifted` lines, now none | wrong-shell coverage (2 lines (PINNED)), the change-feed census at `tools/push-main.sh@a9970088:1943` (6 lines), the launcher idiom ban, the prefix token idiom | One unit per cause, four in all. None was diagnosed here. Two of the prefix-token sites are this build's and aDietedBar's alone-run drivers under `memory/builds/`. |
| `scratch-guard self-test` | TOOL-aMendedHold-27: the coproc red twin, `ok` lines 945 to 947 | the suite dies at `line 3088: sgg_rc: unbound variable`; every arm below that line has not run | A unit for the `sgg_rc` cause. What the arms below it read is unknown until it is fixed. |
| `unattended-build self-test` | TOOL-aMendedHold-28: 72 failing arms to 1, and 1642 arms run where the base ran 1607 | arm `DGR10`: the output lacks `answered 'abc' for runtime.agents-in-flight, not a positive integer` | A unit for `DGR10`. The spec expected the layout arms to follow the fix and marked them UNVERIFIED; this one did not. Not diagnosed. |
| `measure-legs selftest` | TOOL-aMendedHold-18: the long-script cut | three arms: `AC11 a key that does not convert` (a cygpath staging under Git Bash), `AC6 every rename under the kit` (`tools/run-gates/held_halves.py@396b210f:181`), `AC15 the leg's own bar waited` | A unit each for AC11 and AC6. AC15 is a wait measured at zero and may be node timing; it wants a second reading before a unit. |
| `loop termination` | TOOL-aMendedHold-14: the plants, 16 of 16 | exit 1 on five stale rows of `tools/loop/termination-pending.txt` | Ask TOOL-dLandedOwners-5 already holds this. Clearing the rows is baseline movement, which is the owner's. |

## The owner's ruling on exemption rows

On 2026-12-03 the owner was asked "May a suite's exit table gain exempt: rows for exits that can
write no run-log line?" and answered "Approve rows". That approves the two rows TOOL-aMendedHold-23
added to `.githooks/pre-push.runlog.test.sh` in `f2df4a83d`, and fork F1 of TOOL-aMendedHold-24,
whose spec carries the mark at rev-2.

The landing bar of `c4a619062` read `portability (shell lines only shrink)` red on ten shell
files this build grew. Asked whether to widen their rows, the owner answered "Widen the rows" on
2026-12-03. Widen records 1 to 8 beside this file name each causing unit, and each row is set to
the count the leg measured at `ae3ba28ea`.

TOOL-aMendedHold-24 is committed as `60d95ec98`. Its leg, `run-gates run-log line`, was not read
alone at that commit: the session's slow-suite opt-in had lapsed, the leg refused with exit 77, and
the owner chose to skip the reading. The builder's exit-table probe read
`sites=21 unknown=none miscount=none stale=none` on the fix and named both exits unknown at the
base. The leg's green, `PASS (237 assertions)`, and the new arm's red-first reading are owed.

## Green, with a note for the owner

- `recall floor arms` passes 26 of 26 at 217.5 s and 226 s (PINNED) of a 300 s ceiling, and was killed at the
  ceiling once, as the last leg of a serial run. TOOL-aMendedHold-12 flipped one hand-kept `hits`
  value in `recall-fixture.json` and left `RECALL_FLOOR` at its conservative 0.86.
- `loop guard fixtures` passes at 298.8 s of a 300 s (PINNED) ceiling, and `instruction units selftest` at
  239 s (PINNED) of 300 s. Both were killed at the ceiling under load.
- `scratch-guard self-test`: `FLOOR_ASSERTIONS` stays 884 though the table gained an assertion, and
  the hand-count comment above the new 150 still reads `149 = 147 + ...`. The spec pinned the diff.
- TOOL-aMendedHold-19 changed product behaviour: with no policy kit beside the run-gates kit,
  `product_tests.py` grades on the catalogue defaults where it refused with exit 2.
- TOOL-aMendedHold-25 changed product behaviour: `check_terminal_proof` in
  `tools/lib/guarded_write.py` and `tools/loop/policy_edit.py` answers `tty-cli` for a terminal
  stream with no descriptor, where it raised.
- TOOL-aMendedHold-9 re-baselined a pin, and TOOL-aMendedHold-15 leaves `{{TOOL_ROOT}}` unfilled in
  its hand render.
- TOOL-aMendedHold-22's spec measured the live `AGENTS.md` at 24288 bytes (PINNED) against a declared cap of
  23375 under `warn`. The leg `charter size` grades that. No charter change was in scope.
- `leak-rows.js` keeps a coproc step the shared scanner now also performs for the bare word.

## The closing review's findings

The diff review of 41554698f..19e628e3e ran at light intensity, so its security and intent lenses
did not run. It confirmed five findings as four items, none a blocker or high, and none showing a
commit that makes a leg check less. The report is
`memory/builds/aMendedHold/reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md`.

- M1, fixed by TOOL-aMendedHold-31 at `7706ccc2f`: `seed_slug_grammar` copies every python file
  of the memory-tree kit, and the leg's guard names that kit. Its suite, `unattended-build
  self-test`, is slow and was not read: the session holds no `slow suites:` opt-in.
- M2, fixed by TOOL-aMendedHold-32 at `9629401e9`: the product-test fixture gained three cases
  that run the checker with no policy kit and read its line and refusals as literals.
  The fixture reads 12 of 12 cases at `5f6c30fcb`, where the inline fix moved its planted
  paths off the spellings `install-prefix (shipped surface)` read red.
- M3, fixed: the fix table now carries `base_count` and `fix_count`, each suite's own printed
  figure, read from the kept logs. No count falls. Two legs print no count at either end,
  `record-kinds` and `python resolver`, and two print none at the base, the canary and the merge
  replay. Two base readings hold no summary: `loop item kind` timed out and `loop guard fixtures`
  died first. `run-gates run-log line` at `60d95ec98` was not read, as the owner chose.
- L1, fixed with this record: the fix table's `process-monitor census selftest` row read a ceiling
  of 300 where the manifest holds 180.

## Not verified

- No full bar ran. No leg was run beside another; every reading is the leg alone.
- The pass legs were not re-run after unit 1.
- New arms were observed red by their builders' scratch probes, not by the main loop: unit 7's,
  unit 18's `test_long_script`, unit 19's `inline defaults`, unit 27's table row.
- The wrong-shell refusal's new position was not exercised under WSL's bash; node `a` cannot stage it.
- `.githooks/pre-push.test.sh` was not run after unit 23 moved the block.
