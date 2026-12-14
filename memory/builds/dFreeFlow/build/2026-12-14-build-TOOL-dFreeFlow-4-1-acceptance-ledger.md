# TOOL-dFreeFlow-4 — acceptance ledger

**Serves:** log TOOL-dFreeFlow-4
**Made-by:** lease-dFreeFlow
**Caused-by:** TOOL-dFreeFlow-4

No merge bar, self-test suite or gate leg ran in this pass but the naming lexicon. Every observation below is
a pass-time probe of this unit's own code on 2026-12-14, from base `5129d78d0`, its outputs kept in the run's
scratch directory outside the repository; AC5 and AC6 ran in a scratch clone of that base with the unit's files
committed on `main`. Three suite arms are owed a RED-first observation at the close, named by the spec's `New
arm:` lines: arm 50 (AC1 AC2 AC6) with the fixture's policy set to `content`, arm 51 (AC4) with the skip removed,
and arm 52 (AC7) with `derive_input_facts` copying the file.

**Evidences:** TOOL-dFreeFlow-4
- AC1 — `record:<spec>@` — R printed `### input:spec`, the fact line `record:memory/builds/aTetheredBrood/spec/2026-11-30-spec-TOOL-aTetheredBrood-46.md@bcfac0999438`, a blank line and a fence holding exactly the reference line; the spec's heading counted 0.
- AC2 — `grep -c 'record:card/'` — printed 0 over R's output, and the line after `### card:route` and its blank read `build aTetheredBrood · unit TOOL-aTetheredBrood-46 · spec <spec>`; under `content` in the clone the count was 1.
- AC3 — `awk '/^## Task$/{t=1} t'` — counted 53 lines over R's output; the same command under `content` in the clone counted 720. (DERIVED: the awk count over R)
- AC4 — `grep -c '^### field\.'` — printed 0 with `--item item.build.unit-pass --allowance tools/run-gates/`, the line two below `### inputs` read ``Handed above: `input:spec`, `card:route`, `brief:non-goals`.`` and the task counted 77 lines; the base's renderer printed 3. (DERIVED: the awk count over R)
- AC5 — `cmp` — in the clone with `roles.handoff-inputs = "content"` committed, the live renderer's and the `71ac11eeb` renderer's outputs, written beside it as `handoff_base.py`, compared identical.
- AC6 — `node tools/roles/spawn-guard.js` — in the clone, with `prompts.author = "requesting-worker-rendered"` also committed (deviation 4), the reference task held no `## Card` line and exited 0, 0 after a card append, and 2 naming `fact: record:<spec>@` after a spec append; under `content` the card append exited 2 naming `record:fxcard.md@`.
- AC7 — `text` — `handoff.py facts` printed `input:prompt` and `input:spec`, each `key` one R's fact lines print and each `text` a fence holding exactly the reference line naming its path.
- AC8 — `python tools/policy/presets.py check` — exited 0, 0 findings across the four presets; `policy.py get roles.handoff-inputs --explain` printed `reference` with the source `default`; the `git grep` printed one line, `tools/roles/handoff.py@1de36e6d:782`.
- AC9 — `<!-- usage: policy:roles.handoff-inputs` — the anchor sits at line 377 of the re-rendered `help/reference/policy.md`, and `git grep` named the key in all four files.
- AC10 — `item=item.build.unit-pass` — AC4's marker line carried it, and `git diff 71ac11eeb` over the guard, the fact-key library and the hooks' write gate printed nothing.
