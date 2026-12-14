# TOOL-dFreeFlow-13 — acceptance ledger

**Serves:** log TOOL-dFreeFlow-13
**Made-by:** lease-dFreeFlow
**Caused-by:** TOOL-dFreeFlow-13

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own code on 2026-12-14, from base `4f2fb1f41`, as its return to the
main loop reports it; AC2 ran in a scratch clone of the unit's commit with its `origin` removed. Two suite arms
are owed a RED-first observation at the close, named by the spec's `New arm:` lines: arm 53 with the
`render_policy_blocks` call removed from `render_handoff`, and arm 54 with R17's three halves removed.

**Evidences:** TOOL-dFreeFlow-13
- AC1 — `grep -A2 '^### build.divergence$'` — over R at the unit's commit printed the heading, a blank line and `proceed-recorded`.
- AC2 — `grep -A2 '^### build.divergence$'` — in the clone with `divergence = "hand-back"` committed on `main`, printed the heading, a blank line and `hand-back`; `handoff.py check` passed a builder handoff written there, exit 0.
- AC3 — `handoff.render_policy_blocks` — printed `['### build.divergence\n\nproceed-recorded']` for gov-builder and `[]` for gov-tester.
- AC4 — `R17 1 citation(s) over 3 route(s)` — C with no patch printed no R17 defect, no R17 note, and that summary segment.
- AC5 — `HANDED_POLICY_KEYS = ()` — C printed exactly one R17 defect, naming gov-builder.agent.md and `build.divergence`.
- AC6 — `resolve_harness_path` — wrapped to a scratch copy of the unit harness with the key respelled, C printed exactly one R17 defect naming the scratch path, the workflow build and the stage builder.
- AC7 — `HANDED_POLICY_KEYS = ("build.divergence",` — C printed exactly two R17 defects against roles_lib.py, `roles.no-spawn` uncited and `no.such-key` naming no catalogue key (deviation 7).
- AC8 — `roles: note: R17 unarmed — ` — with the tuple empty and the policy kit unresolvable, C printed no R17 defect, that note once, and `R17 unarmed` in the summary; the one other defect was R5's gov-spec-writer budget, which reads the same kit.
- AC9 — `git grep -n 'read_layer_tags'` — printed nothing; `def read_register_field` printed one line, `read_register_field("` two (layers.toml, catalogue.toml); the summary carried `roles by layer layer.roles=12, layer.runtime=1`.
- AC10 — `git grep -n 'HANDED_POLICY_KEYS'` — printed a line in each of the four files, `R17` in the README and help/roles.md, `### build.divergence` in help/roles.md; the reader grep printed nothing and `scan_reader_keys` did not hold `build.divergence`.
