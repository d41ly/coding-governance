# TOOL-aLoweredFloor-8 — acceptance ledger

**Serves:** journal TOOL-aLoweredFloor-8
**Caused-by:** TOOL-aLoweredFloor-8

No merge bar, no self-test suite, no pass leg and no runner ran in this pass, and the proving verb
was run over the spec's stub pair only, never over a real pair. The criteria were observed on node a
by one probe script under the session scratchpad, over a fixture repository made with `git init`
under the user temp directory and removed at the end, run once with the built `pass_legs.py` and
once with the blob at `18ba23293`. The new arms in `tools/run-gates/run-gates.evidence.test.sh` are
written and `bash -n` clean. Running them, and their staged reds, is owed to the owner's slow-suite
opt-in, which the owner left owed on 2026-12-03.

**Evidences:** TOOL-aLoweredFloor-8
- AC1 — `scope-prove: PROVEN kid under big` — with `GIT_DIR` exported as the fixture's absolute git
  dir the built verb exited 0 on that line, and `git rev-parse HEAD`, `git ls-files --stage` and
  `git log -1 --format=%s` read byte-identical before and after. At `18ba23293` the same run also
  printed PROVEN, but HEAD moved, the index gained `bad/one` and `bad/two`, and the last subject read
  `case`: the case was committed into the fixture.
- AC2 — `the parent ran past its ceiling` — with `big` sleeping 4 s under a 1 s (PINNED) ceiling the built
  verb exited 1, its case line read `parent exit timeout`, it printed
  `scope-prove: UNPROVEN kid · case two-bad: the parent ran past its ceiling`, and the record held no
  `kid` row. With `kid` sleeping instead it exited 1 on `the child ran past its ceiling`. At
  `18ba23293` both runs read the leg's exit as 124 and printed PROVEN, exit 0.
- AC3 — `parent exit timeout` — with `big` starting `sleep 30 &` and waiting under a 2 s (PINNED) ceiling the
  built verb returned in 3 s (PINNED) by the shell's `SECONDS`, on the UNPROVEN line naming the parent's
  ceiling. At `18ba23293` it returned in 31 s (PINNED) and printed PROVEN.
- AC4 — `REFUSED —` — a case planting `.GIT/x`, and one planting `sub/.git./x`, each exited 2 on a
  `REFUSED —` line naming that path, and the proof record stayed byte-identical. At `18ba23293` both
  passed the early refusal and were refused only because the case file was uncommitted, on a line
  naming no path.
- AC5 — `Refusal` — a `python -c` probe called the built `run_scope_case` directly with a case
  planting `.git/x` and one appending to `../scp-probe-<random>`; both raised `Refusal` naming the
  path, and no probe file existed in the temp directory after. At `18ba23293` neither refused, and
  the append wrote the probe file beside the clone.
- AC6 — `grep -c 'ran past its ceiling'` — it printed 2 for `tools/run-gates/README.md` and 1 for
  `help/pass-legs.md`. The grep for ``every `GATE_` variable removed`` in the README printed 0, and
  `grep -c 'GIT_'` printed 6 against 4 at `f2bdee7e`.
- AC7 — `KIT_RUN_GATES_VERSION` — `git diff f2bdee7e -- tools/run-gates/run-gates.sh` changes that
  one line, 1.68 to 1.69, and the README marker reads `run-gates@1.69`. `check-kit-versions.sh` is a
  gate and did not run in this pass; its run is owed to the close.
- AC8 — `regen.py` — the grep for the fixture copy lines printed three lines, and each carries
  `regen.py`.

## What the close owes

The evidence suite's eight new `aLF8-` assertions, floor 372 to 380, each observed RED on its staged
break (the `18ba23293` `run_leg` and plant checks restored) and GREEN restored, and the runner
suite's scope arm with `regen.py` now copied. The process-group half of `run_tree_kill` is not
exercised on this Windows node.
