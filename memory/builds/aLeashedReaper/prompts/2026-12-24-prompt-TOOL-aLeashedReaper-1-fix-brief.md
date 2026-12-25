# Brief — aLeashedReaper: the second review's two wrong ends and one missing test

**Serves:** research TOOL-aLeashedReaper-1
**Caused-by:** TOOL-aLeashedReaper-1

## The prompt

> land it

— the owner, on 2026-12-24. The session that makes the one push had the fixes of round 1 reviewed. Its round 2 asks for three items
before that push.

## The brief

### Goal
No path of this unit signals a process it cannot prove is its own, and no helper of a leg that still runs is ended.

### Items
1. H1, `remove_runner_tree` in `tools/run-gates/pass-legs.sh`. The runner can end and be reaped while the grace loop still waits for a
   descendant, so the last `kill -9 "$PL_RUNNER"` goes to a pid nothing proves. A second entry through the trap also builds the tree from
   that pid. Add one helper, `check_runner_job`, which answers whether bash's own job table still lists the runner as running:
   `jobs -pr` written to a file in `$PL_GD` and read by builtins, so it costs no fork, with the file removed after. Ask it first in the
   function, before the tree is built, and return when it fails; again right before the TERM; and again right before the final KILL. The
   loop that waits for the first leg asks it too, in place of `kill -0 "$PL_RUNNER"`. The descendants' KILL stays as it is: a runner that
   ends on its TERM leaves them, and they were listed from a live runner.
2. M1, `cmd_residue` in `tools/process-monitor/tether.py`. A passed clock is no proof that a leg has ended: its `timeout` is spawned after
   the recorded start and then grants a grace. A candidate that meets every other condition is left with the reason `its leg still runs`
   while its group's id is an msys pid of the same listing, since `timeout` leads the leg's group. The question comes after
   `derive_residue_fault`, so each older reason still prints first. No margin is guessed.
3. H2, the test the review misses: `run_residue_end` in `tether.py` answers `reused` for a process whose start differs. The code is right
   and stays.
4. The arms, all red with their guard removed. In `tools/process-monitor/selftest.py`: a case of `test_residue_guards_keep_the_verb_off`
   whose msys rows list the group's leader, and one arm that calls the real `run_residue_end` on an idle process the test itself started,
   with the start plus one, with None, and last with the true start. In arm 14h4 of `tools/run-gates/run-gates.test.sh`: a stub runner that
   exits on TERM beside a listed descendant whose KILL does nothing, over the function cut from the script, asserting that no `-9` goes to
   the runner's pid once it has ended, and that a second entry sends nothing. Move the floors to match.
5. `tools/process-monitor/README.md` and `help/process-cleanup.md`: the condition on the leg's limit also says that the leg's `timeout` is
   gone. The count of conditions stays. The comment on arm 9e1 that says the self-test covers the end is true once item 3 stands.
6. One deviation record for M1, departing from TOOL-aLeashedReaper-1@rev-2, since the spec states the limit's condition by the clock alone.
   One for H1 if the spec's text of the interrupt steps departs.

### Acceptance
- A probe over the function cut from the script shows a recorded `-9` to the runner's pid after its end before the change, and none after.
- Over stubs, msys rows `90 1 7 900` and `7 1 7 950` end nothing and print `its leg still runs`; the control without the second row is ended.
- A real leftover of a finished leg is still ended by the verb.
- `run_residue_end` with a wrong start answers `('reused', False)` and the process lives.

### Gates
`lexicon naming predicates` · `memory hygiene` · `shell hygiene (a fork spent on builtin work)` · `docs`

### Non-goals
- Every other item of round 2: M2 to M6, L1 and L2 follow the push.
- Any kit version, any change to `run-gates.sh`, and any wider reach of an end.
- Running a held suite, a bar or the pass-leg wrapper: the main loop does that.

### Limitations
- A kill, a signal or an end is tried only on processes the probe itself started. The live process table is never swept.
- Held self-test suites run only on the owner's typed opt-in, so an arm is proven by a scratch probe of the same steps.

### Reuse
- The probe that reproduced H1, with the cure: `C:/Temp/claude/s/479035074671/scratchpad/h1/probe.sh` and `fixed.sh` beside it.
- `run_residue_stubbed` in the self-test, and `run_gated` for an idle process.
