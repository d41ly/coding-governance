# TOOL-dLinkedLibrary-113 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-113
**Caused-by:** TOOL-dLinkedLibrary-113

No merge bar, no self-test suite and no gate leg but `lexicon naming predicates` ran in this pass. Its probes
ran on 2026-12-14 in the pass tree cut from `659db6564`. Each arm of `tools/codebase-map/selftest.py` named below
was called alone by the `python -c` command its criterion spells, over a scratch directory. A direct call of
`tools/codebase-map/check_gate_coverage.py#check_template_twin` over the real pair returned `None`. The leg's own
CLI under `--template-twin` was refused to this role by the scratch-guard hook, so its run over the real tree is
OWED to the main loop at the close. The two `New arm:` lines' red-first observations are OWED to the main loop at
the close: the staged deletion of the compare in `tools/codebase-map/check_gate_coverage.py#main`, and the byte
appended to `tools/codebase-map/test_codebase_map.template.py` and read through `tools/run-gates/precommit.py`.
`lexicon naming predicates` read verb offenders 1456 over its pin 1455 (DERIVED, `tools/lexicon/lexicon.py`)
both at the pass base and at the tip, so that red is inherited and no name this pass adds is among the offenders. Every line marked OWED belongs to the main
loop at the close.

**Evidences:** TOOL-dLinkedLibrary-113
- AC1 — `test_template_twin_reds_a_diverged_gate` — the arm exited 0 at the tip. It asserted exit 1 and stderr naming `test_codebase_map.template.py` and the appended line's number, the fixture being the real template plus one line. OWED: the arm seen red on the staged deletion of the compare, and the `codebase-map kit selftest` leg.
- AC2 — `test_template_twin_passes_the_identical_gate` — this arm exited 0 at the tip, and so did `test_template_twin_refuses_an_unset_gate` (exit 2, stderr naming `GATE_FILE`) and `test_gate_coverage_passes_a_customised_gate`, each called the same way. OWED: the `codebase-map kit selftest` leg.
- AC3 — `precommit.py --list` — at the tip its `codebase-map gate coverage` row printed `python3 tools/codebase-map/check_gate_coverage.py --template-twin` and a guard opening `tools/codebase-map/`. The row in `tools/gate-legs.json`, rendered by `tools/run-gates/leg_factory.py --write`, carries `--template-twin` on `argv` and `precommit`. OWED: the `codebase-map gate coverage` leg on the bar, and its precommit red on the appended byte.
- AC4 — `git grep -n test_the_gate_and_its_template_are_byte_identical -- tools` — it printed nothing and exited 1 at the tip.
- AC5 — `cmp` — `cmp tools/codebase-map/test_codebase_map.py tools/codebase-map/test_codebase_map.template.py` exited 0 at the tip.
- AC6 — `last-audit` — `memory/guides/SESSION-KICKOFF.md` moves only its `last-audit` line, to the pass base `659db6564`. OWED: the `kickoff-manifest ratchet` leg.
