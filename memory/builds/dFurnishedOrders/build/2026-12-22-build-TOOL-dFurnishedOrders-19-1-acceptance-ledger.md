# TOOL-dFurnishedOrders-19 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-19
**Caused-by:** TOOL-dFurnishedOrders-19

No merge bar, no self-test suite and no gate leg but the naming lexicon was run in this pass, and `check_roles.py` was not run. The observations are probes over a scratch clone of this repository under `%TEMP%` carrying the change, on node d, 2026-12-22, from base `e7450a3e0e`. The text of arm 62 and of the `FO19` rows was run outside its suite, over that clone and over copies each carrying a staged break; the text of arms 23 and 58, and the arm functions `check_return_arm`, `check_framing_arm` and `check_frame_arm` of the renderer's self-test, were run the same way and held. OWED at the close, none of them run: the gates of the spec's section 7, `check_roles.py`, the RED-first observation of arm 62 inside `tools/roles/adopt-roles.test.sh` and of the `FO19` rows inside `tools/workflows/unattended-build.test.sh`, and the two raised floors. The `refusals` plant of `placement.py --fixture` misses its `ask filed` case at the base too, in an unchanged clone, so this unit did not cause it.

**Evidences:** TOOL-dFurnishedOrders-19
- AC1 — `roles_lib.render_return_schema` — for `d#s1` and `d#s2` the `upstream` property held `maxItems` 2, an `id` enum of exactly the two and one `contains` for each, `required` named both fields, and its keywords were exactly those of `SCHEMA_KEYWORDS`; with `[]` it held no `upstream`. With the `allOf` list left out arm 62 failed here and at AC2.
- AC2 — `roles_lib.check_return` — a return answering `d#s1` alone gave `upstream · dropped · d#s2`.
- AC3 — `roles_lib.check_return` — answering `d#s9` beside both rows gave `upstream · invented · d#s9`.
- AC4 — `roles_lib.check_return` — answering `d#s1` twice gave `upstream · doubled · d#s1` and `upstream · dropped · d#s2`.
- AC5 — `roles_lib.check_return` — each row answered once gave no defect, and under a work order naming a `record` edge and one naming a `measured` edge AC2 to AC4 read the same.
- AC6 — `roles_lib.check_return` — `a · widget · t` was refused naming `widget`, a repeated `a` naming the id, and a return with no `establishes` naming the required field; the rendered `.claude/agents/gov-builder.md` names `establishes` on its return line.
- AC7 — `handoff.py check-return` — over a transcript whose first record opens with the rendered order's marker line, a return answering one of its two rows and one nobody handed printed a `block` decision naming the dropped and the invented row, and a return answering both printed nothing.
- AC8 — `handoff.py render` — the builder's order handed two rows held one `### return-schema` block inside `## Task`, its JSON equal to `render_return_schema` over those rows, and `spawn-guard.js` read the task past it. `return-schema --part rows` printed one JSON line of `establishes` and `upstream`.
- AC9 — `unattended-unit.js` in a `vm` context — with that line's object as `returnRows` the stub's schema required both fields and carried the enum; `{"x": 1}` threw naming `returnRows` before a spawn; with none the schema was the base's and the log said no rows field was added; a null answer was one spawn and `committed: false`. With `addUpstreamSchema` returning its input the `FO19` rows failed.
- AC10 — `roles_lib.check_return_schema` — `{"oneOf": []}` raised `RolesError` naming `oneOf`.
