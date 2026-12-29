# DEPL-dShippedRelease-54 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-54
**Caused-by:** DEPL-dShippedRelease-54

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. A repair of a
leg was read by that leg's own per-file reader, called over the changed files alone, which stands in for the leg and does not
replace it.

**Evidences:** DEPL-dShippedRelease-54
- AC1 — `python ci_emit.py check --root <scratch copy>` — run from the copy itself, with nothing planted, it exits 0 and prints
  `row use — not graded · no --workflow`. The text of section 10 of `adopt-run-gates.test.sh`, driven alone, found the descriptor's
  base argv green over a target with no workflow, one with its own that names an action by a tag, and one with the rendered file.
- AC2 — `python ci_emit.py check --root <scratch copy>` — with the template's checkout line planted as
  `uses: actions/checkout@v6` it exits 1 and names the template and the line. The case `pins` of DEPL-dShippedRelease-8 holds it too.

**Seen to miss.** In a scratch copy of the two kits the arm was made to run with no `--workflow`: each of the three targets of
section 10 failed, naming the two rows only gov uses.

**Which bar reads it.** The suite is the leg `run-gates adopter e2e`, whose subject is a kit, so an automatic bar holds it. It runs
under `GATE_SELFTESTS=1` and in the scheduled held job of `remote-ci.yml`. What an adopter's own bar runs is the shipped leg
`emitted ci pins`. The suite's leg now names the integrations kit in its guard.

**The runner's path.** `--case render` puts the runner's kit in a folder of the project's own and reads the job that runs it there.
`--case refusals` takes the kit away, and plants one beside the project: each exits 2 and moves no byte. `--case values` gives the
path a quote, a space, a command substitution and a leading dash. The template of the base commit and the new one, filled for gov's
own layout, give the same bytes.

**The landing record.** `write_landing_outcome` and the read of the post-merge start record were cut from the lander and driven over
planted files, before and after. A bar record whose class is empty had read as the class of its path, and reads `none` now. The
start record's key is never empty and its value is the last field, so that read could not shift; it is split too, so the
registry's count stands. The outcome file is written through `derive_temp_path`, and nothing is left beside it.

**The deploy recommendation.** `run_deploy_recommend`, cut from the driver, over a refused commit, the next call, a third, and a
stage that holds nothing: the exits are 2, 0, 0 and 2, as they were at the base commit.

**The host script.** Six cases of the engine ran one at a time and held. A write that fails leaves no file, and the mode is the umask's.

**The other repairs.** `test_session_tick` held and left no folder. `cmd_register` and `remove_wired_fragments` were called over
scratch trees, and the folder of each is gone after. `offer.py --fixture` held on `table` and `pushed`, `kit_walk.py --fixture` on
`words`, and `--facts` reads the respelled range as `symbolic`. The four suites given the opt-in block each exit 77 for an agent
with no grant.

**Not driven.** Any leg by its own argv, which the hook refuses to this role: the closing bar reads them. The whole suites, and
section 10 inside its own.
