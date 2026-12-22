# TOOL-dWellOiledMachine-1011 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1011

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-20 over base `e5bbc4e3f` with this pass's change applied, on node a, under load from other jobs.
Each staged break was made in a copy of the file, observed, and the copy deleted.

**Evidences:** TOOL-dWellOiledMachine-1011
**Caused-by:** TOOL-dWellOiledMachine-1011
- AC1 — the `git grep` printed nothing, and 7 lines at the base (PINNED 2026-12-20). The two `grep -cF` counts were 2
  and 1 (PINNED 2026-12-20). The four shipped `SessionStart` fragments, merged into a scratch settings file, gave the
  one group `startup|clear|resume|compact|fork`, and `check-wiring.sh --check` printed its `ok card` line with
  `--replay at 'resume|compact|fork'`.
- AC2 — the plant `resume-tick-env` exited 0 and printed `held`, the launcher exporting `GOV_SESSION_KIND`. At the base
  it printed `MISSED`, with `launcher exports none`.
- AC3 — the command's last line was `0`, in 277 s (PINNED 2026-12-20).
  With the binding helper made a no-op it was `6` (PINNED 2026-12-20), and the run still reached its last line, so a
  cadence run that never happened no longer ends the suite.
- AC4 — all seven plants exited 0 and printed `held`, in 326 s together (PINNED 2026-12-20). The `rows-on-ref` run
  printed `not published: not the owner's session`. Three staged breaks were each `MISSED`: with neither `set` call,
  `rows-on-ref` was refused `no-binding`; without `owner machine`, it found the request's text on the remote; without
  the shell prefix, the second clone of `two-nodes` never reached its push.
- AC5 — the `ceiling` line reads 2007, the evidence row counts 1 and the budget reads 1004 (PINNED 2026-12-20), all from
  the sweep's 669 s (PINNED 2026-12-19).
- AC6 — the three payloads each exited 2, named `reviewDir`, `subjects` and `slug` in turn, and printed `null` with no
  `has no value`. The base's pack printed `has no value` for all three.
  The suite's two new calls, run from its text with its own
  helper, held in both argument forms, and failed over the base's pack.
- AC7 — in `tools/roles`, the command printed 1 (PINNED 2026-12-20). The base already does: see the first deviation.
- AC8 — the plant exited 1 and printed `the policy key roles.harness.builder names`. At the base the policy file was
  refused first.
- AC9 — the count was 0, and 2 at the base (PINNED 2026-12-20). The two prompts, with and without `passBase`, differ only
  by the value lines of the second deviation.
- AC10 — the counts were 1 and 0 (PINNED 2026-12-20), and `--check-render --scope messages` exited 0 with no file drifted.
- AC11 — the suite's own FF2 and FF14 rows, run from its text with `run_wf` sourced alone, all printed `ok`, so the three
  kinds of line are equal to blob `763faf6e` with and without `passBase`. The `grep -c` printed 0 (PINNED 2026-12-20).
  With a word taken from either new section, one row failed: FF14 AC15 for the steps, FF2 AC2 for the craft.
- AC12 — the fixture's output names the second spec and not the first, and a copy of the script with its `MERGE_HEAD`
  read deleted gives the reverse on both. It runs under `--staged`: see the third deviation.
- AC13 — `leg_factory.py --check` exited 0 and printed `fresh · 258 legs` (PINNED 2026-12-20). The `last-audit` stamp and
  the `git log -1` over it are observed by the main loop at the landing.

The lexicon gate, the one gate this role runs, passed. `run_schema` and `run_one_fact` of
`tools/playbook/instruction_units.py` read 635 unit rows with 0 red (PINNED 2026-12-20).

**Owed to the close (M6):** the legs of the spec's section 7, with each `New arm:` line's RED then GREEN as its suite runs
it; a quiet reading of the `loop budget fixtures` leg, which replaces the ceiling and the budget where it is higher; and
the codebase map's `symbols.json`, which the new helper and the two new sections may move. The floors of the opt-in pack's
suite, 128 to 132, and the hygiene suite, 926 to 927 (PINNED 2026-12-20), were counted by reading.

The `loop budget fixtures` row of `tools/run-gates/selftest-budgets.txt` now reads `plants=44`, the size of `PLANTS`
(PINNED 2026-12-20). It read 43, and unit 1003 added the `disposition` plant.

## Deviation — S8 was already built

`FRAME_ORDER` in `tools/roles/render_agents.py` holds `### task:reuse` after `### input:spec` at this pass's base, and the
comment above it names TOOL-dLinkedLibrary-2. Unit 1001 wrote both, in `4c573e1f8`, after the spec's base. This pass
edits nothing there.

## Deviation — AC9's equality sets aside the value lines

AC9 asks that the two prompts be equal once whitespace is folded, and section 4 has the text moved by the rules of unit
968's spec. Its R3 renders each in-line value once more on its own line, after the section's text, so the two cannot both
hold. The prompts differ by those lines alone: `slug`, `unit-id` and `role`, and with `passBase` also `pass-base`,
`writes`, `record-prefix` and `unit-id`. No word of the text was lost, added or moved.

The cuts are placed so that every unit holds a code span. R4's own cut would leave a first unit and a last one with no
value, and each would then need a word put in backticks, which AC9 would read as a change. The `craft-recorded` text holds
one sentence of 1001 bytes (PINNED 2026-12-20), so two of its cuts fall inside that sentence, at a comma and at a
semicolon.

## Deviation — the merge arm joins the case main already had

Main's DEPL-dBlankedReceipt-5 and -6 came in with the merge `34fc39b85`. They made check 12 read the index under
`--staged` and `HEAD`'s tree otherwise, so AC12's plain `--only 12` run during a merge now sees the lookup and has no
cutoff: it names the first spec, as the script's own comment states. They also added a `merge` case to
`run_lookup_case` in `tools/memory-tree/check-memory-hygiene.test.sh`, which already holds section 4's fixture and the
silent spec. This pass adds the second spec to that case, and the one `hit` on it. The floor rises by one, not two.

## Deviation — one helper in the runtime selftest

`set_session_node` in `tools/runtime/selftest.py` is the `set … node` call of `test_queue_fence`, taken out because three
more fixtures need it. `test_queue_fence` now calls it too.
