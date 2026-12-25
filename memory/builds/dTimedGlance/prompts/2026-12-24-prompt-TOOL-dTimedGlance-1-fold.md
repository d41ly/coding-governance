# Brief: TOOL-dTimedGlance-1's 3 deviation records, folded into its spec

**Serves:** research TOOL-dTimedGlance-1
**Caused-by:** TOOL-dTimedGlance-1

## The prompt

> Start on its branch

— the owner, 2026-12-24, starting the build whose brief is `memory/builds/dTimedGlance/prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-brief.md`.

## The brief

### Goal
FOLD: fold the deviation records of TOOL-dTimedGlance-1 into its spec as one rev bump with a revision-log line naming each: `memory/builds/dTimedGlance/build/2026-12-24-build-TOOL-dTimedGlance-1-deviation-1.md`, `memory/builds/dTimedGlance/build/2026-12-24-build-TOOL-dTimedGlance-1-deviation-2.md`, `memory/builds/dTimedGlance/build/2026-12-24-build-TOOL-dTimedGlance-1-deviation-3.md`.

### Items
1. Fold each record into the section it departs from, as its Risk and Follow-through say. The block in §4 reads as `tools/run-gates/run-gates.evidence.test.sh` holds it at a8e0631e.
2. Take one rev bump to rev-2, dated 2026-12-24, keeping the status word CLOSED, with a revision-log line citing this fold record and each deviation record.
3. Every line stating a figure with a unit carries PINNED or DERIVED on that same line.

### Acceptance
The spec reads at rev-2, its block matches the suite at a8e0631e, and its revision log names the three records.

### Gates
The merge bar, at the owner's landing; the legs run-gates evidence and run-gates canary. Held suites run only on the owner's typed `slow suites:` opt-in.

### Non-goals
Any code; any other spec; the review's findings, which TOOL-dTimedGlance-3 carries.

### Limitations
The build edits `tools/run-gates/run-gates.sh`, so the bar's attribution reads every red OWN and the landing is the owner's (manifest correction 2026-11-08). It is built on the unlanded branch of dSteadyBar and touches none of that build's records. Units run no gate; a pass verifies with a fixture or a probe of its own code. Role work runs in role agents. Run no named suite whole: probe an arm with the suite's own setup. Delete only a scratch folder the pass itself made, by its full name and never by a wildcard over the shared temp folder.

- The unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders of `memory/LIVE.md`, `memory/backlog/TOOL.md`, the build README and, where a function is added, `memory/map/generated/symbols.json`. A unit that touches those and nothing else its spec does not name owes no deviation record for them.
- Every figure with a unit in an acceptance ledger, such as a count of legs or seconds, carries PINNED with its sha or date on its own line.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`, once for all its files; that record and `memory/project/shell-role.txt` are in the unit's Files touched. It adds no spawn idiom: read a file with `$(<file)`, never `$(cat file)`. When it adds or removes a function it re-renders `memory/project/code-purpose-pending.txt` with `python tools/playbook/code_enrich.py --write` after its commit, since that render reads HEAD, and commits it alone with a `Pass: none` trailer.
- The kit's version line is minted at the landing, not on this branch.
