# TOOL-dLinkedLibrary-102 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-102
**Caused-by:** TOOL-dLinkedLibrary-102

No merge bar, no self-test suite, no plant run and no gate leg ran in this pass. Its probes ran on 2026-12-14 in
the pass tree cut from `b200ccb6b`: a scratch script run by `python -I` that loaded
`tools/memory-tree/adopt_program.py` by its path, first at the pass base and then at the pass tip, and read S4's
`header` tree, S5's `only` tree and each case of `tools/memory-tree/adopt_program.py#FX_CI_BREAK_TREES` through
`tools/memory-tree/adopt_program.py#read_ci_jobs` in process. The base's break return passes only the jobs found,
so the base is the staged copy the `New arm:` line names: there S5's `only` tree read `[]` and S4's `header` tree
read `test` alone, `unreadable line break U+2028`, the red of AC3's red clause, observed by probe. At the tip the
`header` tree read `(file)` then `test`, the `only` tree `(file)` alone, and each of 93's cases its jobs with the
`(file)` row first, each reading its `State` in the constant. A second probe wrote S4's and S5's cases as scratch
adopters by `tools/memory-tree/adopt_program.py#write_fixture` under the short temp root, ran `core.py adopt census`
at each and read the records back by `tools/memory-tree/adopt_program.py#read_build_records`: each printed exit 0
and exactly its `State` map, `.gitlab-ci.yml#(file)` among the rows. A third probe found no `FX_CI` constant of
`tools/memory-tree/adopt_program.py` but `FX_CI_BREAK_TREES` holding U+0085, U+2028 or U+2029, so no other plant
reaches the one return this pass moved. The `New arm:` line is OWED to the main loop at the close: its red over
the staged base reader, then its green through `adopt_program.py --fixture --plant ci-census`. Every line marked
OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-102
- AC3 — `TOOL-dLinkedLibrary-102 AC3 header · held` — in process at the tip, the cases `TOOL-dLinkedLibrary-102 AC3 header` and `TOOL-dLinkedLibrary-102 AC3 only` of `tools/memory-tree/adopt_program.py#FX_CI_BREAK_TREES` read their `State` maps, and each of 93's cases held with its `(file)` row; through `adopt census` over scratch adopters the two new cases held. At the base the `only` tree read `[]` and the `header` tree `test` alone. OWED: the `adopt program selftest` leg, which prints the plant's `· held` lines, and the arm's red.
- AC16 — `(file)` — `grep -n '(file)'` over `help/adopt.md` at the tip prints the line holding 93's `unreadable line break` sentence, and over the page at the pass base, read with `git show`, prints nothing, exit 1.
