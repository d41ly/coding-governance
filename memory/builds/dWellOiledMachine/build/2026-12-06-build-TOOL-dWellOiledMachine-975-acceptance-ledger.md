# TOOL-dWellOiledMachine-975 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-975
**Caused-by:** TOOL-dWellOiledMachine-975

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon
(`python tools/lexicon/lexicon.py --suggest <name> --as py.function`, OK for all five minted names). The criteria
were observed on 2026-12-13 (PINNED 2026-12-13) at base `68ef2804` with this pass's change applied, from the
worktree root, by direct runs of `tools/roles/handoff.py` and by §6's scratch session tree, written under the
session scratchpad.

Folded by M3, no design change:
- §4's "The agents object" names no line for the run-wide refusals; `--json` with `--handoff` and with `--write`
  are argparse usage errors (exit 2), each naming the other flag, as AC6 states.
- No session file is `print_agent_objects`' own exit 2, printing `resolve_session_file`'s reason, since the
  `agents` text branch's exit-2 site also requires the role index, which the JSON form does not read.

**Evidences:** TOOL-dWellOiledMachine-975
- AC1 — `python tools/roles/handoff.py stage-rows unattended-unit` printed
  `{"build":{"driver":"workflow","keys":{"builder":{"cap":1,"fan":1,"role":"gov-builder"}},"order":5}}`, exit 0.
- AC2 — `stage-rows tier2-review` printed §4's line byte for byte: `closing-review` at order 6 and `spec-review`
  at order 4, three stage keys each, not unioned; exit 0.
- AC3 — `stage-rows handoff` printed `{"handoff":{"driver":"program","keys":{},"order":0}}`; `stage-rows nosuch`
  printed nothing on stdout, `handoff: no workflow's harness is the script nosuch` on stderr, exit 1.
- AC4 — `harness-args tier2-review` printed
  `{"diffFinder":"gov-reviewer","skeptic":"gov-skeptic","specFinder":"gov-reviewer","synthesis":"gov-synthesizer"}`.
- AC5 — `agents --run wf_1 --session <scratch>/s.jsonl --json` printed §4's two lines in order, `a1` with
  `"tokens":700` and `a2` with `"effort":null,"label":null`; exit 0.
- AC6 — `agents --handoff x --json` exited 2 naming `--run`; `--json --write` exited 2 naming `--write`;
  `--run wf_9 ... --json` exited 1 with `run wf_9 has no journal: <path> is absent`.
- AC7 — the same call without `--json` printed `- agent — gov-builder · effort xhigh …`, `- returned — gov-builder
  · wrote 0 files · unknown · 700 out …` and `- agent — gov-skeptic · effort unknown …`, in that order, exit 0 (PINNED 2026-12-13).
- AC8 — `grep -n "handoff.py stage-rows <harness>"` matched `help/roles.md` and the docstring's usage block;
  `grep -n -e "--json" help/roles.md` matched the new bullet; `agents --help` lists `--json`.
- Beside them: arm 9's own fixture writer, extracted from the suite and run under the scratchpad, gave the
  `--json` call the two objects the new arm 9 case expects (`"tokens":1500` and `"tokens":10`); arm 30's
  planted `judge` row without `fan` or `cap` parsed, and `derive_stage_rows` gave it 5 and 5 under the fixture
  kinds and `None` under `{}`, the staged break; `bash -n` parsed the suite.

Owed to the main loop at the close:
- the `New arm:` lines' RED-first observations: arm 30's stage-rows case with the verb staged passing `kinds`
  `{}`, and arm 9's `--json` case with the verb staged printing `render_tokens`' text; then the roles adopter
  self-test whole, whose floor moved from 247 to 249 (PINNED 2026-12-13), on the owner's opt-in.
