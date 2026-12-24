# TOOL-dFurnishedOrders-31 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-31
**Caused-by:** TOOL-dFurnishedOrders-31

No merge bar, no self-test suite and no gate leg but the naming lexicon was run in this pass, and `check_roles.py` was not run. The observations are probes of this tree's library, and the body of arm 63 of `tools/roles/adopt-roles.test.sh` run as a script of its own over a scratch adopter under `%TEMP%` scaffolded from this tree's kits, on node d, 2026-12-22, from base `c8fd615793`. The suite did not run. OWED at the close, none of them run: the gates of the spec's section 7, `check_roles.py`, the raised floor inside the suite, and the RED-first observation of the `fields` and `rendered` cases of arm 63 there.

**Evidences:** TOOL-dFurnishedOrders-31
- AC1 — `tools/roles/roles_lib.py#derive_return_arms` — over the shipped schema it yielded `refusal`, `probe` and `repair` and nothing for `establishes`; in `render_return_schema("gov-builder", [])` the first branch's `outcome` was an `enum` of `committed` and `returned` and each other branch's a `const`, and `check_return_schema` on `{"establishes": []}` answered that no branch admits the outcome null. In the scratch adopter, with the shared member joined to `anyOf` the case `fields` printed 0, and with the `outcome` condition dropped the factory raised a KeyError and no case printed; restored, each printed 1.
- AC2 — `tools/roles/roles_lib.py#render_role_fields` — `render_agents.py --write` reported every agent type fresh; `.claude/agents/gov-builder.md` names `establishes (a list of rows, ...)` on its template line, and the grep for `or outcome: establishes` printed 0, as did one for `returning outcome: establishes`, the shape an arm line has. With the shared fields left off the template line the case `rendered` printed 0. The literal `establishes:list` is in no role file, which deviation 749 states.
