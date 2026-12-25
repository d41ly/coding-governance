# Brief: TOOL-dTimedGlance-3, the closing review's promoted medium and lows

**Serves:** research TOOL-dTimedGlance-3
**Caused-by:** 2026-12-24-review-TOOL-dTimedGlance-1-diff-review-round1

## The prompt

> Start on its branch

— the owner, 2026-12-24, starting the build whose brief is `memory/builds/dTimedGlance/prompts/2026-12-24-prompt-TOOL-dTimedGlance-1-brief.md`. This unit is that build's exit from its closing review: `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes every confirmed medium and low into one unit.

## The brief

### Goal
Author the spec of TOOL-dTimedGlance-3, order 2, Tier-2, base a8e0631e: one small unit that closes the medium and the lows confirmed in `memory/builds/dTimedGlance/reviews/2026-12-24-review-TOOL-dTimedGlance-1-diff-review-round1.md`, so the tree kill never claims a kill it did not make, and each behaviour TOOL-dTimedGlance-1 added has an arm that reds when that behaviour alone breaks.

### Items
1. L2, first in order: the `wall` case waits for the wall watcher's own pid to be gone before it counts the watcher's lines.
2. M1: new cases of `check_residue_gone` with a worker pid file and no group file, under the `sleep`, `steady` and `failrows` stubs. The `live` cases stay, for the shared breach.
3. L1: on an unread table `remove_descendants` words its line from the status of its own `kill -9`, with `kill -0` read only after a kill that failed: sent KILL, already gone or cannot be signalled, could not be killed, and nothing killed for a pid that is not a number. Every form keeps `the process table did not answer` and `its descendants are unknown`. A new case over a root that is already dead asserts the already-gone wording.
4. L3: the `steady` cases run with `PS_BREACHED=1` exported, and the slice takes `unset PS_BREACHED` only from the line directly after the closing brace of `read_ps_table`, so a deleted line and a moved one both red.
5. L4 and the two checklist entries the review asked for are DONE in the commit that opens this unit: the roster has no Status column, and the two gotcha files carry the instances. The spec records them as done and owes no code.
6. Each fix is the review's own, the skeptic's where the finder's was rejected. A departure is a fork with its reason.
7. `FLOOR_ASSERTIONS` is set once from the final count, and each new arm is on a `New arm:` line with its staged break.
8. The spec stays short: it changes one message and one block of arms. Every figure with a unit carries PINNED or DERIVED on its own line, red-when clauses included.

### Acceptance
The block, cut out of the evidence suite and run alone, reads all ok over the changed runner. Each new or changed case reds on its own staged break: the unread-table assignment and the `scan_descendants` assignment of the first half of `check_residue_gone` taken out in turn, the kill line that claims a kill, an `rm` that takes 1 s (PINNED, the stub's own value) under the old wait, and the `unset` deleted and then moved.

### Gates
The merge bar, at the owner's landing; the legs run-gates evidence and run-gates canary. Held suites run only on the owner's typed `slow suites:` opt-in.

### Non-goals
A change to what the reap kills, to the bound or to any other caller; a `ps` that exits 0 with rows missing, and a fallback for an MSYS `ps -ef` that crashes, which the ask TOOL-dTimedGlance-2 carries; any other build's asks; landing on main; any slow suite run without the opt-in; another review round, since this one converged.

### Limitations
The build edits `tools/run-gates/run-gates.sh`, so the bar's attribution reads every red OWN and the landing is the owner's (manifest correction 2026-11-08). It is built on the unlanded branch of dSteadyBar and touches none of that build's records. Units run no gate; a pass verifies with a fixture or a probe of its own code. Role work runs in role agents. Run no named suite whole: probe an arm with the suite's own setup. Delete only a scratch folder the pass itself made, by its full name and never by a wildcard over the shared temp folder.

- The unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders of `memory/LIVE.md`, `memory/backlog/TOOL.md`, the build README and, where a function is added, `memory/map/generated/symbols.json`. A unit that touches those and nothing else its spec does not name owes no deviation record for them.
- Every figure with a unit in an acceptance ledger, such as a count of legs or seconds, carries PINNED with its sha or date on its own line.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`, once for all its files; that record and `memory/project/shell-role.txt` are in the unit's Files touched. It adds no spawn idiom: read a file with `$(<file)`, never `$(cat file)`. When it adds or removes a function it re-renders `memory/project/code-purpose-pending.txt` with `python tools/playbook/code_enrich.py --write` after its commit, since that render reads HEAD, and commits it alone with a `Pass: none` trailer.
- The kit's version line is minted at the landing, not on this branch.

### Reuse
The block TOOL-dTimedGlance-1 added to `tools/run-gates/run-gates.evidence.test.sh`, its driver in that unit's §4, and `remove_descendants` in `tools/run-gates/run-gates.sh`.
