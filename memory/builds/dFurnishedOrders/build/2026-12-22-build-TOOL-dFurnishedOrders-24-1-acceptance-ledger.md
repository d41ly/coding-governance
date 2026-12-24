# TOOL-dFurnishedOrders-24 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-24
**Caused-by:** TOOL-dFurnishedOrders-24

No merge bar, no self-test suite and no gate leg but the naming lexicon was run in this pass, and `check_roles.py` was not run. The observations are probes of the library and of `handoff.py` over a scratch clone of this repository under `%TEMP%` carrying the change, on node d, 2026-12-22, from base `2fe9120fdc`. The text of arms 62 and 63 of `tools/roles/adopt-roles.test.sh` was compiled and not executed. OWED at the close, none of them run: the gates of the spec's section 7, `check_roles.py`, the RED-first observation of arm 63 inside its suite, arm 62 over its re-pointed readers, and the raised floor.

**Evidences:** TOOL-dFurnishedOrders-24
- AC1 — `roles_lib.render_return_schema` — for `gov-builder` with no rows, `anyOf` held a branch whose `outcome` is an `enum` of `committed` and `returned`, then a `const` branch for `refused` and for `probe`, the arms `derive_return_arms` returned, each requiring its arm's fields; `allOf` required `establishes`, and with `d#s1` handed `upstream` too. Its keywords were exactly those of `SCHEMA_KEYWORDS`.
- AC2 — `roles_lib.check_return_schema` — AMENDED by TOOL-dFurnishedOrders-37 S11: a return no branch admits is one `anyOf` failure naming its outcome and the admitted ones, and `roles_lib.check_return` names the missing `remedy`. As this unit built it, the refused, the probe and a template return each gave no failure; the refusal without `remedy` gave `return: required — remedy is absent`; the outcome `shrugged` gave one failure naming it and the admitted outcomes. With the template's fields required beside `establishes` and no branches, the same valid refusal failed on `checks` and on its outcome.
- AC3 — `roles_lib.check_return` — the refusal under an order handing `d#s1` gave `upstream · dropped · d#s1` and nothing else, and none once the row was answered; with `actor` `nobody` the one defect named the actor, and the schema gave no failure for the same return.
- AC4 — `roles_lib.check_return_schema` — `{"anyOf": [{"type": "object"}]}` over `{}` gave no failure; `{"oneOf": []}` raised `RolesError` naming `oneOf`, and so did a `oneOf` inside a branch, and an `if`.
