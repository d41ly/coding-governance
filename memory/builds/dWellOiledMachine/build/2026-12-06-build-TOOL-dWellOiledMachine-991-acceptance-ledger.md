# TOOL-dWellOiledMachine-991 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-991
**Caused-by:** TOOL-dWellOiledMachine-991

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --check`, `lexicon OK`). Each criterion was observed with the unit's own CLI at
the repository root, on node a (win32), with this pass's change applied, from base `ee836a7ea` on 2026-12-16; the
`step` doc was the spec's script output under the session scratchpad. (PINNED 2026-12-16)

Nothing was folded: the code at HEAD matched every citation the spec makes.

## Observations

**Evidences:** TOOL-dWellOiledMachine-991
- AC1 — `python tools/roles/handoff.py shape-line next --doc AGENTS.md --field "item tag|none=none"` wrote the bytes `- next — none` and one `\n`, and exited 0. (PINNED 2026-12-16)
- AC2 — `python tools/roles/handoff.py shape-line next --doc AGENTS.md --field "item tag|none=none"` with the five fields added printed `- next — none · unit TOOL-fx-1 · actor role:builder · key k1 · act · ready, now`, exit 0. (PINNED 2026-12-16)
- AC3 — `python tools/roles/handoff.py shape-line next --doc AGENTS.md --field "item tag|none=none" --field unit=TOOL-fx-1` printed nothing on stdout; stderr read the group refusal ending `--field gives no actor, instance key`, exit 2. (PINNED 2026-12-16)
- AC4 — `python tools/roles/handoff.py shape-line merged --doc AGENTS.md --field branch=b --field sha=abc1234` printed `- merged — --no-ff b → main · abc1234`, exit 0, with no `post-merge` in it. (PINNED 2026-12-16)
- AC5 — `python tools/roles/handoff.py shape-line step --doc <scratch>/fence.md --field build=fx --field step=step.build --field item=item.build.unit --field role=gov-builder --field "why=unit TOOL-fx-1 · ready" --field set=tools/` printed `- step — fx · step.build · item.build.unit · gov-builder · unit TOOL-fx-1, ready · writes tools/`, exit 0. (PINNED 2026-12-16)
- AC6 — `python tools/roles/handoff.py shape-line next --doc nosuch.md --field "item tag|none=none"` printed `handoff: nosuch.md: cannot be read — No such file or directory`, exit 2; with `help/roles.md` as the doc stderr read `handoff: help/roles.md holds no micro-format fence defining a shape, so no line can be filled`, exit 2. (PINNED 2026-12-16)
- AC7 — `python tools/roles/handoff.py shape-line nosuch --doc AGENTS.md` printed nothing on stdout; stderr named `nosuch` and listed 16 heads, `next` among them, exit 2. (PINNED 2026-12-16)
- AC8 — `python tools/roles/handoff.py shape-line next --doc AGENTS.md --field "item tag|none=none" --field colour=red` named `colour` and the 6 fields of `next`, exit 2; `python tools/roles/handoff.py shape-line next --doc AGENTS.md` printed the refusal ending `needs --field for item tag|none`, exit 2, with no `handoff.py agents` text. (PINNED 2026-12-16)
- AC9 — `python tools/roles/handoff.py shape-line next --doc AGENTS.md --field colour` exited 2 with the usage error `--field colour: a field is <name>=<value>, both non-empty, each name given once`; `--field unit=a --field unit=b` exited 2 naming `--field unit=b`. (PINNED 2026-12-16)
- AC10 — `python tools/roles/handoff.py --help` listed `shape-line` in 2 lines; `python tools/roles/handoff.py shape-line --help` listed `--doc` and `--field`; `grep -n "handoff.py shape-line <head>" tools/roles/handoff.py help/roles.md` printed 2 lines of the script and 1 of the page. (PINNED 2026-12-16)
- AC11 — `python tools/codebase-map/gen_map.py --check` exited 0 after `--write`, before the commit, and `grep -c '"id": "print_shape_line"' memory/map/generated/symbols.json` printed 1; the after-commit run is owed to the close. (PINNED 2026-12-16)
