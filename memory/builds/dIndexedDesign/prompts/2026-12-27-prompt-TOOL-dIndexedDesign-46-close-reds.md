# Red fixes — dIndexedDesign: the four product reds of the closing bar

**Serves:** research TOOL-dIndexedDesign-46
**Caused-by:** TOOL-dIndexedDesign-46

## The brief

### Goal

The close's full bar ran at `6fcd3feb61` and seven legs were red, all this build's own. Four need a product change. Repair each at its cause, one commit per leg, in the red-fix lane `help/red-fix-lane.md` describes.

### Items

1. Leg `memory hygiene`: check 14 reads the unit id quoted as an example in `memory/TEMPLATE-SPEC.md`, under `implements=`, as a citation of a unit no spec defines. Spell the example in `tools/memory-tree/SPEC-TEMPLATE.template.md` as the placeholder form the hygiene template already uses for an id, which no id reader matches, and render the document from it with the kit's own command.
2. Leg `review-join ban (no ref-keyed join)`: `tools/workflows/experiment.template.js` filters the blank parts out of the researcher's prompt with a falsy filter, which the gate reads as a dropped agent wave. Build that prompt with no falsy filter, the same text for every input, and render `tools/workflows/experiment.js` from the template. The experiment half counts its unparsed answers already and stays as it is.
3. Leg `remote literals (kit code names no remote)`: `write_agreement_fixture` in `tools/memory-tree/design_lib.py` spells a remote's name three times, one of them in its docstring. Take the fixture's remote from one constant with a name that is not a real remote's, as `tools/memory-tree/ratchet.py#FX_REMOTE` does, and check that both suites that call the fixture read the commit it prints and not the ref's name.
4. Leg `layer dependencies (the core never depends on an expansion)`: `tools/memory-tree/marker-contract.test.sh` resolves the runlog and the memory-recall kits, and the kit's descriptor has no `optional` row naming the file. Add one row for each to `tools/memory-tree/kit.toml`, each with the point its neighbours use for that kit and the fallback the suite has where the kit does not resolve: read the suite and state what it does.

### Acceptance

- Each of these exits 0 over the tree after its fix, and is seen red before it: `bash tools/workflows/check-review-join.sh`, `bash tools/check-remote-literals.sh`, `python tools/playbook/check_layers.py` with the arguments `tools/gate-legs.json` gives the leg. Where the role refuses one, name it as owed and prove the change by the smallest direct reading.
- No tracked file under `memory/` outside the builds' folders spells the example's id, and `python tools/memory-tree/corpus_ids.py --check`, where the role allows it, reports no check 14 line.
- `design_lib.py --agreement-fixture <scratch dir> --plant ref` still prints a commit that only the fixture's ref reaches.
- `node --check` passes over both experiment files, and the prompt text is the same with and without a repo and a brief.
- Each commit is inside the four limits: `python tools/memory-tree/routed_commits.py --red-fix-limits <rev>`.

### Non-goals

Nothing this brief does not name. No spec edit, no record, no push, no merge, no kit version line, no `BACKLOG.md`, no `memory/project/` row. The three other reds are the main loop's.

### Limitations

- THE TASK IS THIS BRIEF, not the unit's spec, which is built and closed: read `memory/builds/dIndexedDesign/prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-close-reds.md` whole first, and build its four Items and nothing of the spec.
- Work in the run's own tree, `C:/projects/coding-governance/.claude/worktrees/elastic-wozniak-8c02fd`, where nobody else is building. Stage only the files of the fix you are committing, never `git add -A`.
- Run no merge bar and no `*.test.sh` suite.
- Each message ends with the trailer block `Red-fix: <leg name, exactly as above>`, `Pass: none`, `Gov-Session: 1367d4d0-23c5-4fb4-b995-0cd944adc5bf`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and names no unit id.
- Two rendered files belong in the commit of the template they come from.
- Return the four shas, each with its leg, its one red line quoted from before the fix, and anything owed.
