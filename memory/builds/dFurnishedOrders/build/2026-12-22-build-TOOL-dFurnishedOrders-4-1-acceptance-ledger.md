# TOOL-dFurnishedOrders-4 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-4
**Caused-by:** TOOL-dFurnishedOrders-4

No merge bar and no gate leg but the naming lexicon was run as such in this pass. The observations are probes over the working tree and over scratch fixtures, on node d, 2026-12-22, from base `444f040513`. One slip: an extraction meant for a few lines of `unattended-build.test.sh` never closed and ran a long stretch of that suite in the background, against a harness missing its helpers; its output is evidence of nothing here, and it changed no tracked file. OWED at the close, none of them run: the gates of the spec's §7, `check_roles.py` over gov, `adopt-unattended.test.sh`, and the RED-first observation, over each suite, of the `--for-names` arms of `gotchas.py`, of arm 59 of `adopt-roles.test.sh` and of the `FO4` rows of `unattended-build.test.sh`.

**Evidences:** TOOL-dFurnishedOrders-4
- AC1 — `roles_lib.render_slot` — returned the not-installed block with its fallback on the state line and the filled block with its body after a blank line; the point `maps`, the state `empty` and an empty filled body each raised `RolesError` naming the value.
- AC2 — `python tools/memory-tree/gotchas.py --for-names fold-text-is-unreviewed-surface` — printed that class as `(named)` after every universal the range checklist prints, and no other class; `--for-names no-such-class` exited 1 with one `HYGIENE gotchas:` line naming it. The arms' own code, evaluated outside the suite, held, and failed with the mode handed to the anchor selection.
- AC3 — `handoff.py render --role gov-builder` — over a scaffolded fixture, arm 59's code found the class's item after the universal's under `slot bug-classes · filled`, `searched-empty` for a spec with no sub-head and for an order handed no spec, and `not-installed:` with `gotchas.py` gone from the kit. With the block appended for a filled slot alone, the none and absent cases failed.
- AC4 — `handoff.py render` — with `no-such-class` named, exited 1 naming the spec and the class, and the build's `prompts/` folder stayed empty.
- AC5 — `grep -c "prebuild"` — over `tools/workflows/unattended-unit.js` printed 0; a `node` probe over a stub agent threw for each retired key before any spawn, naming the key and its step, and with neither the prompt named `### bug-classes`. The parent's script failed the same probe.
- AC6 — `grep -n "^const CHECKLIST\|checklist: CHECKLIST"` — over `unattended-build.template.js` printed nothing, and the no-base branch of `SPEC_COMMIT_CHECKLIST` is the `--for-diff HEAD~1..HEAD` literal.
- AC7 — `grep -c "for-diff HEAD~1..HEAD"` — printed 0 over the method, the unattended Skill and the verbs file; the method names `--for-diff <BASE>..HEAD` once and `wc -c` read it under the criterion's bound.
- AC8 — `grep -n "### Bug classes"` — printed the recurring sub-head line in `memory/TEMPLATE-SPEC.md` and in its kit template.
- AC9 — `python tools/govkit/upgrade_steps.py list` — named both step ids; `retired_dispatch_args.py witness` over a scratch target whose script passed `"prebuild"` exited 1 naming the file, and 0 once the key was gone. Over gov itself it exits 1 on records and on the kit's own suite, which `TOOL-dFurnishedOrders-25` bounds.
- AC10 — `grep -c "checklist M6"` — printed 0 over `gov-builder.agent.md` and its render, and the gotchas contract names `kickoff-manifest:SKILL.md` alone.
- AC11 — `grep -n "for-names"` — found the mode in the memory-tree README's row, and `bug-classes` in `tools/roles/README.md` and `help/roles.md`.
