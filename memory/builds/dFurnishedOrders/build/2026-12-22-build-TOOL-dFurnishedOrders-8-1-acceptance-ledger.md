# TOOL-dFurnishedOrders-8 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-8
**Caused-by:** TOOL-dFurnishedOrders-8

No merge bar, no self-test suite and no gate leg ran in this pass. The observations below are probes over a scratch repository holding the roles, playbook, policy, loop, memory-tree and lib kits, the charter and the three protocol documents, and `python -c` style calls into `roles_lib`, on node d, 2026-12-22, from base `ebaa4b12e3`. The scratch-guard hook refuses `check_roles.py` to a role agent, so each line that needs that command is marked OWED: it is the main loop's at the close. Owed there too are both new arms seen red: arm 4's slice half in `render_agents.py`, staged by cutting at every heading line, and arm 56 in `adopt-roles.test.sh`, staged by dropping the R3 slice join. Neither arm has run.

**Evidences:** TOOL-dFurnishedOrders-8
- AC1 — `python render_agents.py --write` — with no policy file it exited 0; `gov-builder.md` held one `### Method slices` line and the `#### doc.build-method#m6-passes-commits-parallelism` heading followed by M6's first paragraph, and no agent file of the twelve held a `### Protocols` line.
- AC2 — `instructions.slices` — committed as `pointer` in the scratch policy file, the block was one line naming the tag, `memory/guides/BUILD-METHOD.md` and `lines 184-235`, and none of five sampled lines of M6's text was in the file.
- AC3 — `doc.build-method#m99-no-such-section` — declared by the scratch tester role, `render_agents.py --write` refused with exit 2 and one R3 line naming the role file and the tag. OWED: `python check_roles.py` over the same role, exit 1 and then 0 with the entry removed, which arm 56 stages.
- AC4 — `roles_lib.parse_charter` — over this charter with its Protocols section cut, `carried` held Facts alone and `protocol_files` was empty; with Facts renamed it raised `RolesError` naming R0; `roles_lib.CARRIED_SECTIONS` printed `('Facts',)`.
- AC5 — `BUILD-METHOD.md` — is one of the five names `parse_charter` returns in `protocol_files` for this charter, the list R5 and R10 now read. OWED: the R5 line and the R10 line of `python check_roles.py`, which arm 56 stages.
- AC6 — `grep -rn "Verify every claim about current code" tools/roles/agents/` — printed nothing, a grep for `re-verify` there printed nothing, and `grep -c "counts as verified when" memory/TEMPLATE-SPEC.md` printed 1. `gov-session.agent.md` no longer exists, as deviation 613 says.
- AC7 — `render_static_block` — measured for all twelve roles before and after, `budget` minus the block is the same number for each, from 1 byte for gov-builder to 938 for gov-skeptic. OWED: `python check_roles.py` over gov, exit 0.
- AC8 — `roles_lib.resolve_slices` — over a guide whose second `##` section fences a `## ` line, the first cut was lines 3 to 6, ending before the second heading, and the second lines 7 to 15, the end of the file. With the fence reader replaced by one yielding every line, the second cut ended at line 11, inside the fence.
- AC9 — `gov_tag.py` — with the policy kit removed the render exited 0 and `gov-builder.md` was byte-identical to AC1's; with the playbook kit removed it exited 0, printed the note naming `gov_tag.py`, and the file held `not installed: no tag resolver`.
- AC10 — `grep -c "instructions.slices"` — printed 1 for `tools/roles/README.md` and 1 for `help/roles.md`.
