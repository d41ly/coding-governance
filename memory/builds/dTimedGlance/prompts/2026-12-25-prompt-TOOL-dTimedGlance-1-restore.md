# Brief: TOOL-dTimedGlance-1 reopened, the start-up lookup back under its function name

**Serves:** research TOOL-dTimedGlance-1
**Caused-by:** TOOL-dTimedGlance-1

## The prompt

> Restore and land

— the owner, 2026-12-25, answering "Reopen unit 1 to put that function back in run-gates.sh, then land it?"

## The brief

### Goal
The lander refuses the branch: merge 09e0c227 dropped the definition `resolve_procmon_scope` that its first parent carried, and the merge-loss check clears a loss when the range tip defines the name again. Reopen TOOL-dTimedGlance-1, spec first, and give main's inline start-up lookup in `tools/run-gates/run-gates.sh` that function name back. What the runner does and prints does not change.

### Items
1. Spec, one rev bump to rev-4 dated 2026-12-25, status word INPROGRESS. S6 says that `resolve_procmon_scope` holds main's lookup whole: the builtin read of the winpid from `/proc/$$/winpid`, then the scope question to `scope.py`, setting `PROCMON_OK` and `PROCMON_WHY` with main's three texts. It starts no `ps`, so it bounds nothing and has no unanswered read to report. Its two old cases stay gone.
2. The design section's text on the start-up lookup holds the function's code and its call. The block that tests `PROCMON_REAP` and `PROCMON_SCOPE` keeps its test and its place after `run_own_residue`, and its body is the call. The function stands after `run_outstanding_reap`, above the run log's heading, where it stood before the merge. Its winpid is a `local`, set empty before the read.
3. One new criterion, AC10, in the form of the others. It observes two things. `python tools/lexicon/lexicon.py --merge-losses 0561beeb0b..HEAD` exits 0 with `losses=0`; at 0747fceb97 it exits 1 and names the function. And the block of 0747fceb97 and the block with its function set the same `PROCMON_OK` and `PROCMON_WHY` over three inputs: a stub `scope.py` that prints IN SCOPE, one that does not, and a winpid file that is absent.
4. Files touched gains nothing but what this change writes: the runner and `memory/map/generated/symbols.json`. The revision log's line cites this brief by its file stem.
5. Code, after the spec is committed: that edit in `tools/run-gates/run-gates.sh` and no other product change.
6. Every line stating a figure with a unit carries PINNED or DERIVED on that same line.

### Acceptance
The spec reads at rev-4 and names the function as present; the runner defines it once and calls it once; AC10 holds.

### Gates
The merge bar, at the owner's landing; the legs run-gates evidence and run-gates canary. Held suites run only on the owner's typed `slow suites:` opt-in.

### Non-goals
Any change in what the lookup does or prints; a new arm; any other function of the runner; any other spec.

### Limitations
Units run no gate; a pass verifies with a probe of its own code. Role work runs in role agents. Run no named suite whole. Delete only a scratch folder the pass itself made, by its full name and never by a wildcard over the shared temp folder.

- The unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders of `memory/LIVE.md`, `memory/backlog/TOOL.md`, the build README and `memory/map/generated/symbols.json`. A unit that touches those and nothing else its spec does not name owes no deviation record for them.
- Every figure with a unit in an acceptance ledger carries PINNED with its sha or date on its own line.
- If the runner grows past its `shell-role` row, the same commit widens that row through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`. The render of `memory/project/code-purpose-pending.txt` reads HEAD, so the main loop commits it after the build commit.
- The kit's version line is minted at the landing, not on this branch.

### Reuse
The block itself, main's TOOL-aLeashedReaper-1 code in `tools/run-gates/run-gates.sh`, and the function's old place and name at 74f1df2dda.
