# TOOL-aHonedEdge-11 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-11
**Caused-by:** TOOL-aHonedEdge-11

One builder pass, committed as `f0bf75910a` and merged on 2026-12-28, node a. "Builder" marks what the pass observed by
direct calls; "main loop" marks what was observed over the pass's tree before the merge. No held suite was run: they wait
for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-11
- AC1 — `run_plant` over the first three plants — builder and main loop: `unproven` with the counted reasons; proven under `broken='derive_red_fault'`, by the builder.
- AC2 — `a gate that goes red` and direct arm 2 — builder and main loop, inside `check_rules`: `red` true, equal `trees` on a used and on a fresh bench.
- AC3 — `derive_red_fault` — builder and main loop, inside `check_rules`: None once, the words of the table four times, and `the commit changes no old line of it`.
- AC4 — `run_plant` over the two plants of `tally.py` — builder and main loop: `does-not-apply`, the data file named.
- AC5 — `check_judging_file` over the tree at `c75b0b7145` — builder: 207 judge and 47 do not, each of the 47 by a row of `JUDGE_NOTHING`; no path that judged before stopped.
- AC6 — `run_plant` over the two constants of `check_pairs.py` — builder and main loop: `does-not-apply` with file and line; under `broken='scan_constant'` the verdict moves to `unproven`.
- AC7 — the loosened `rows_rule.py` and the two controls — builder and main loop: `behaviour-changed`, and both controls proven; `run_step('helper', gates='owner')`, by the builder: nothing lands and one ask names the patch.
- AC8 — `read_gates` over `c75b0b7145` — builder: 558 paths, 255 more than `check_gate_file` marks, `tools/lib/commit_trailers.py`, `tools/lib/pyrun.sh` and `tools/playbook/fixtures/composition.py` beside the 555 of the spec's first text; five runs of 7.8, 8.17, 7.95, 8.03 and 7.05 s, median 7.95 s, PINNED on 2026-12-28.
- AC9 — `run_plant` over the four removed definitions — builder and main loop: `unproven`, an old line named; proven under `broken='check_unnamed'`, by the builder.
- AC10 — direct arms 3 and 5 and the `git grep` for `MEMORY_ROOT=` — builder: the answers of §4, one line outside the self-test, in `read_memory_root`.
- AC11 — `run_plant` over `smaller` on a fresh bench — builder: an empty `gate`, the same `owed`, and `bench["runs"]` up by 13, as with the module of before.
- AC12 — the module head of `tools/improve/prove.py`, the README and `help/improve.md` — builder: each line stands, and the `git grep` for the old words prints nothing.
- seen-red — `improve selftest` — red `f0bf75910a` — green `f0bf75910a` — by the main loop, `prove.py` of `8f3fbd1e36` in place of the built one: the twelve plants read as proven; the built one grades all fourteen as wanted

## Where the spec's text and the code still differ

Found by the fold of the deviation records, and read by the main loop. None changes a criterion.

- Section 4 counts 395 gate files among the 574 code files that can be graded. With the closure at 558 the count is 397,
  and 177 are left, PINNED at `c75b0b7145`.
- `prove.py#scan_constant` lets a fresh name pass where the literal it brings is 0, 1, None or an empty text. Section 4
  says so of a lone 0 or 1 in the counted numbers, and not of a fresh name.
- Option (a) of F4 keeps the wording from before record 17: a file under `.github/` names gate files too.
