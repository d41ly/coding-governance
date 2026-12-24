# TOOL-dFurnishedOrders-5 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-5
**Caused-by:** TOOL-dFurnishedOrders-5

No merge bar, no self-test suite and no gate leg ran in this pass. The observations below are probes over a scratch repository holding the roles, workflows, hooks, playbook, policy, loop, memory-tree and lib kits and the charter, a stub `agent` run of the review harness under node, and `python -c` style calls into `roles_lib`, on node d, 2026-12-22, from base `4d934dc548`. The render cases of AC3, AC4, AC5 and AC9 ran arm 57's own python driver, cut before its `check_roles.py` cases. The scratch-guard hook refuses `check_roles.py` to a role agent, so each line that needs that command is marked OWED: it is the main loop's at the close. Owed there too are the suites of section 7 and three arms seen red by their own suite: arm 57 of `adopt-roles.test.sh`, the verifier-context arms of `tier2-review.test.sh`, and the verifier-context arm of `check-protocol-parity.test.sh`.

**Evidences:** TOOL-dFurnishedOrders-5
- AC1 — `grep -c '^verifies: '` — printed 1 for each of the twelve files in `tools/roles/agents/`, and `roles_lib.check_role_verifies` named no defect in any. OWED: `python check_roles.py` over gov, exit 0.
- AC2 — `roles_lib.check_role_verifies` — answered one defect naming the value for `none, subject`, for `lens` and for `claim, claim`, and none for `none` or `subject, claim`. OWED: the R2 line and exit 1 of `python check_roles.py` for each, which arm 57 stages.
- AC3 — `python render_agents.py --write` — with no policy file it exited 0; `gov-skeptic.md` held one `## Trust` after `## Return`, with `roles.trust: keyed`, `- Verifies: claim` and `- Context: cold`, and `gov-builder.md` held `- Verifies: none.` and no `Context:` line. With `render_trust_block` changed to print a context line for a role with no class, the same case failed.
- AC4 — `roles.trust = "witnessed-only"` — committed in the scratch policy file with `roles.verifier-context = "warm"`, the render named `witnessed-only` in `gov-builder.md` and held `- Context: warm` in `gov-skeptic.md`.
- AC5 — `.claude/roles.json` — after AC3's render `gov-skeptic` held `["claim"]` under `verifies` and `gov-builder` held `[]`.
- AC6 — `VERIFIER CONTEXT: cold` — with the template rendered `cold`, a diff review's five finder and five skeptic prompts each held the line and none held `Read the range's commit messages`; rendered `warm`, all ten held the commit-message read and none the line, with and without `specs`. With the cold branch of `renderIntent` removed, all ten cold prompts held the read.
- AC7 — `tepid` — the script threw before any `agent` call with a message naming `VERIFIER_CONTEXT`, and `grep -c '{{VERIFIER_CONTEXT}}'` printed 0 for `tools/workflows/tier2-review.js` and 1 for `tools/workflows/tier2-review.template.js` after the kit's own `--render`.
- AC8 — `grep -c verifies` — printed 3 for `tools/roles/README.md` and 2 for `help/roles.md`, and `grep -c VERIFIER_CONTEXT tools/workflows/README.md` printed 2.
- AC9 — `python tools/policy/policy.py get roles.trust` — printed `keyed`, and `roles.verifier-context` printed `cold`, in the scratch repository with no policy file, the two values `roles_lib.ROLE_POSTURE` holds.
