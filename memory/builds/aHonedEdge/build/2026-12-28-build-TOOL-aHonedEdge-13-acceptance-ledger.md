# TOOL-aHonedEdge-13 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-13
**Caused-by:** TOOL-aHonedEdge-13

One builder pass, committed as `bb35d5d8aa` and merged at `8c39628888` on 2026-12-28, node a. "Builder" marks what the
pass observed by direct calls; "main loop" marks what was observed over the pass's tree before the merge. No held suite
was run: they wait for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-13
- AC1 — `scan_constant` over the table of moved values — builder and main loop, inside `check_places`: each pair is seen; the code of `71c21a7de2` answers None.
- AC2 — `scan_constant` over the four cases that pass and the nine standing ones — builder and main loop, inside `check_places`: the wanted answers.
- AC3 — `scan_constant` over the six `.patch` files of the trial — builder: 13 of the 42 commits are refused, PINNED on 2026-12-28, five of them kept before.
- AC4 — `run_plant` over the plants of the dead and the live definitions — builder and main loop: each has its wanted verdict. Under the stand-ins, by the builder: the verdict moves.
- AC5 — `derive_red_fault` with every changed line in `dead` — builder: None on the kept red tree, and its words where a condition fails.
- AC6 — `run_plant` over `a leg that only imports` — builder and main loop: proven, by the file's own `--check`; `a leg that only imports and differs` reads `behaviour-changed`.
- AC7 — `run_plant` over `a finding branch of an imported module` — builder: two commands and `legs: 3 more reach`; three commands with the place test out, four legs asked with the other cap out.
- AC8 — `run_plant` over `a leg that fails` — builder and main loop: `uses_sour.py` with `exit code 1`, in the verdict's reason too.
- AC9 — `run_drop` in the states of M3 — builder and main loop, inside `check_drops`: refused while a batch is staged or stands on the branch, through after each way out.
- AC10 — `run_plant` over `a clock in a timed run` — builder and main loop: `proven-smaller`; without the clocks argument, by the builder, the outcome moves.
- AC11 — `run_apply` for a unit whose spec is deleted or does not read — builder: refused with `reads no spec`; the arm moves with the words taken out.
- AC12 — the arm of M7, `trees` and `red` on both benches — builder: equal, with 12 tried trees on the used bench and 3 on the fresh one.
- AC13 — `measure_commit` over the two commits of M8 — builder, and main loop inside `check_roots`: the reasons of §4; without the `memory` argument the outcome moves.
- AC14 — `run_plant` over every plant that stood at `71c21a7de2` — builder: 47 plants keep verdict and words, and `smaller` takes 13 runs on a fresh bench.
- AC15 — the head of `tools/improve/prove.py`, the README and `help/improve.md` — builder: the lines stand, and the `git grep` prints nothing.
- seen-red — `improve selftest` — red `bb35d5d8aa` — green `bb35d5d8aa` — by the main loop, `prove.py` and `improve.py` of `71c21a7de2` under the built self-test: `check_places` fails 22 of 27 assertions and `check_drops` 4 of 8; with the built modules none fails

`check_roots` holds over the older modules too: it guards an argument that was passed rightly. Its red was seen by the
builder alone, with that argument taken out.
