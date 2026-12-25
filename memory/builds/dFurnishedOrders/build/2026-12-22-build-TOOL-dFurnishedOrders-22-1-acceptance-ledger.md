# TOOL-dFurnishedOrders-22 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-22
**Caused-by:** TOOL-dFurnishedOrders-22

No merge bar, no self-test suite and no gate leg but the naming lexicon was run by this pass. The observations are probes over the working tree and over fixture repositories under `%TEMP%`, on node d, 2026-12-22, from base `f1d96e10ae`. The fixture ran the python driver of arm 57 of `adopt-roles.test.sh`, cut before its first case that runs `check_roles.py`, which the scratch-guard hook refuses to a role agent. One further probe ran the role factory of the loop kit in a fixture without knowing that the factory runs that checker as its own gate; the factory refused and put its files back over R13 lines of the fixture's missing hooks kit, and nothing below rests on it. OWED at the close: `check_roles.py` over gov, the whole of arm 57 inside its suite with its new cases seen red, a role written by the factory in a whole tree, and the suites of the spec's section 7.

**Evidences:** TOOL-dFurnishedOrders-22
- AC1 — `.claude/roles.json` — AMENDED by the merge of the two reviewers: after `render_agents.py --write`, `gov-reviewer` held `["input:spec", "input:diff"]`, `gov-skeptic` `["input:diff", "input:spec"]`, `gov-tester` `["input:diff", "input:question"]` and every other role `[]`, and each value was a slot its role's `reads` lists. With the render writing `verifies` into the key, the arm's `subjects` case printed 0.
- AC2 — `tools/roles/roles_lib.py#check_role_subject` — over the shipped role files it named no defect; `gov-skeptic` at `input:claim` was a slot its `reads` does not list and at `none` a verifier with no subject slot, and `gov-builder` at `input:spec` was a subject slot on a role that verifies nothing. OWED: the R3 line and exit 1 of `check_roles.py` for each, which arm 57's `shipped`, `unread`, `bare` and `idle` cases stage.
- AC3 — `grep -n "subject-reads"` — over `help/roles.md` and `tools/roles/README.md` each printed a line saying the field names the slots a verifier re-checks.
