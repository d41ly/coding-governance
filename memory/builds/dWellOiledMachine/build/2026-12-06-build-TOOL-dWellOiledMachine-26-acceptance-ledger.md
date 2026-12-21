# TOOL-dWellOiledMachine-26 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-26
**Caused-by:** TOOL-dWellOiledMachine-26

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, `lexicon OK`). Each criterion was observed with the unit's own CLI, its
`--fixture` plants over a scratch install of stubbed loop-kit verbs and the roles kit's real `handoff.py shape-line`,
on node a (win32), with this pass's change applied, from base `f7d52e19a` on 2026-12-16. (PINNED 2026-12-16)

Folded by M3: the loop kit's breakpoints fixture, its README and `help/loop.md` named `announce` a stand-in of this
build, so the arm moved them with it; the beginning check also keeps the last beat's membership in memory, so
attendance that ends and begins again under one supervisor announces its beginning again.

## Observations

**Evidences:** TOOL-dWellOiledMachine-26
- AC1 — `python step.py --fixture --plant render` printed `step: fixture · render · held`: `python step.py fx` printed `step — fx · step.build · item.build.unit · gov-builder · unit TOOL-fx-1 is designed and unbuilt · writes product`, exit 0, and with the reason `ready · now` and a stub declaration of step `step.other` the line read `step.other` and `ready, now`. (PINNED 2026-12-16)
- AC2 — `python step.py --fixture --plant announce` printed `step: fixture · announce · held`: 2 log lines over 2 beats, the stub launches seeing 1 and 2 lines; `python step.py --fixture --plant unattended` printed `step: fixture · unattended · held`, the log empty and 2 launches. (PINNED 2026-12-16)
- AC3 — `python step.py --fixture --plant begins` printed `step: fixture · begins · held`: 3 lines over 1 unattended and 3 announce beats, the first alone carrying `· begins`, a restart before the last; with `read_last_announce` stubbed to read no log the plant missed, a second `· begins` line written. (PINNED 2026-12-16)
- AC4 — `grep -n "step — <build>" coding-governance-agents.template.md AGENTS.md` printed one line of each, inside each fence; `python step.py --fixture --plant no-shape` printed `step: fixture · no-shape · held`, exit 2 naming the fixture's `AGENTS.md` and no line. (PINNED 2026-12-16)
- AC5 — `python step.py --fixture --plant awaiting` printed `step: fixture · awaiting · held`, the line `next — none · awaiting · an owner decision` and no `step —` line; `grep -n "step —" runtime.md` in `help/` named the section's lines. (PINNED 2026-12-16)
- AC6 — `python breakpoints.py list` under `announce` is observed through `python tools/loop/breakpoints.py --fixture --plant attendance-values`, which printed `breakpoints: fixture · attendance-values · held` with its expectation `adds announce ask-live · ask-live: stand-in dFurnishedOrders`, no `stand-in dWellOiledMachine`. (PINNED 2026-12-16)

## Fix pass

The pass legs over `f7d52e19a..8d1363ae1` went red on one leg, `install-prefix (shipped surface)`: `tools/runtime/step.py`'s
fixture spelled its scratch install's kit paths literally on 7 lines (195, 210, 212, 213, 214, 216, 219). (PINNED 2026-12-16)
The fixture now names its tool root as `HERE.parent.name` and each kit directory through `launch.resolve_kit_dir(...).name`,
the seam `supervise.py`'s `Fixture` already uses; its behaviour is unchanged.

- `python tools/runtime/step.py --fixture` printed `held` for all 6 plants (render, no-shape, awaiting, announce, unattended, begins), exit 0, and `grep -n '"tools"' tools/runtime/step.py` printed 0 lines. (PINNED 2026-12-16)
- `bash tools/check-install-prefix.sh` run alone is OWED to the main loop: the scratch guard refuses it to the builder role, a gate leg outside the naming lexicon. (PINNED 2026-12-16)
