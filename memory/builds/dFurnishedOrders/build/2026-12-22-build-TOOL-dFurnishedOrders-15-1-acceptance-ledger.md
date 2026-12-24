# TOOL-dFurnishedOrders-15 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-15
**Caused-by:** TOOL-dFurnishedOrders-15

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. The observations are probes over the working tree and over one scaffolded fixture, on node d, 2026-12-22, from base `be237a876c`. The fixture ran arm 58 of `adopt-roles.test.sh` with its `redeclared` case cut, since that case runs `check_roles.py`, which the scratch-guard hook refuses to a role agent. OWED at the close: `check_roles.py` over gov, the whole of arm 58 seen red by its own suite, and the suites of the spec's section 7.

**Evidences:** TOOL-dFurnishedOrders-15
- AC1 — `roles_lib.derive_return_arms` — over the kit's schema returned two triples in order, outcomes `refused` then `probe`; each of the twelve files under `.claude/agents/` held one refusal line, byte-identical to its line at the base, and one probe line after it. With `load_return_arms` cut to the refusal arm, arm 58's shipped and composed cases failed.
- AC2 — `roles_lib.check_return` — on the `guess` return answered one defect naming `kind`, and none with `experiment`; an empty subject, a missing question and a stray field each named their field. OWED: `python check_roles.py` over a role redeclaring `probe`, exit 1, which arm 58's `redeclared` case stages.
- AC3 — `grep -n 'outcome = "probe"'` — printed the arm's row in `role-schema.toml`, and `grep -n '"probe"'` over `loop_lib.py` printed the word `check_probe_outcomes` requires: one spelling.
- AC4 — `.claude/roles.json` — the tester's entry held `writes` `none`, `verifies` `["verdict", "claim"]` and `gates` empty. OWED: `python check_roles.py` over gov, exit 0.
- AC5 — `grep -c` — over the rendered `gov-tester.md` printed at least 1 for `probe.design`, `probe.judge-claimed`, `scratch path`, `browser tool` and `- Verifies: verdict, claim`, and its `## Return` line named `answered`, `designed` and `judged`.
- AC6 — `tools/loop/loop.toml` — its `[[stand-in]]` rows named neither probe item, and the four tester items' `actor` cells each read `role:gov-tester`. The file was so before this pass.
- AC7 — `grep -n "probe"` — over `help/roles.md` and `tools/roles/README.md` found the outcome every role may return in each, and each names the tester's four acts.
