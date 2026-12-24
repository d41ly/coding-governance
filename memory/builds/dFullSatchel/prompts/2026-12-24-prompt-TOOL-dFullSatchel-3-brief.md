**Serves:** research TOOL-dFullSatchel-3
**Caused-by:** 2026-12-24-review-TOOL-dFullSatchel-1-closing-diff-round1

# Brief: TOOL-dFullSatchel-3, the closing review's promoted mediums and low

## The prompt

> Open the work with `/session-kickoff`, file the ask, and follow the repository's charter: a spec from `gov-spec-writer`, then a build by `gov-builder`.

— the session that handed this work over, 2026-12-24, whose brief is `memory/builds/dFullSatchel/prompts/2026-12-24-prompt-TOOL-dFullSatchel-1-brief.md`. This unit is that build's exit from its closing review: `doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes every confirmed medium and low into one unit.

## The brief

### Goal
Author the spec of TOOL-dFullSatchel-3, order 3, Tier-2, base 45493d9c: one unit that closes the five mediums and one low confirmed in `memory/builds/dFullSatchel/reviews/2026-12-24-review-TOOL-dFullSatchel-1-closing-diff-round1.md`, so `arm_kit_copies` reds a short typed copy and nothing else, in this repository and in an adopter's, and each rule it states has a case that can fail.

### Items

1. M1 and M3: outside Python, a comment is no part of a statement and a backslash inside a comment continues nothing, with the quote rule the review states. Prefer the smaller mechanism: weigh leaving JavaScript files out of this arm's population, since none copies the kit today and a multi-line JavaScript array was already unseen, against a JavaScript comment and string scanner. Weigh the standard library's `shlex` for the shell half before a hand-written one.
2. M2: a whole copy typed over several statements stays red, and the finding text, the docstring, the README row and `help/policy.md` say that every module is named in one statement. The finding says what the statement names, not that the fixture lacks the module.
3. M4: an adopter's bar does not red on a file another installed gov kit owns, and this repository's own source-mode receipt changes nothing here. Prefer leaving a file the receipt claims out of the population where the receipt's `mode` is not `source`, with the count left out printed, since gov's own bar grades those files before they ship, to a second remedy text. Reuse the receipt reader the policy kit already has.
4. M5: two untokenizable Python files in the `kit-copies` case, one raising `TokenError` and one `IndentationError`, each owed one finding at its line.
5. L1, text: the finding, the docstring and `help/policy.md` say the kit's `kit.toml` is left out of a copy by pattern.
6. L1, assertion: each of the six copies the review's table names is followed by a check that it holds `presets.py` and no `kit.toml`, in the suite that makes it.
7. Each new row of the `kit-copies` case is on a `New arm:` line with its staged break, and each of the six assertions too. No suite's wall-clock ceiling moves.
8. A departure from the review's corrected fix is a fork with its reason. Every figure with a unit carries PINNED or DERIVED on its own line.

### Acceptance
Each of the review's six items is closed by its own criterion: a probe or the one named fixture case reads the fixed behaviour, and the same probe over ccbeeea586, the tip the review read, is red. The arm reports nothing over this tree, and still names line `POLICY_FILES` of `tools/loop/review_bounds.py` when that file is at its text of 45493d9c.

### Gates
policy check, loop review bounds fixtures, memory hygiene, spec tokens, writing practice, lexicon, shell hygiene; the full bar at the push. `policy fixtures` whole, `spawn-guard self-test`, `roles adopter self-test` and the unattended suites only on the owner's typed `slow suites:`.

### Non-goals
Any change to unit 1's six copies beyond the assertion beside each; a waiver list for the arm; another review round, since this one converged; a bump of `KIT_POLICY_VERSION`; landing on main; any slow suite run without the opt-in.

### Limitations
- No suite runs whole without the owner's typed `slow suites:`; a unit verifies by a hermetic probe built from the suite's own setup lines, or by the one named fixture case. Units run no gate.
- The kits ship separately, so no kit's fixture may lean on another kit's library.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`, once for all its files. It adds no spawn idiom.
- Every unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders of `memory/LIVE.md`, `memory/backlog/TOOL.md`, the build README and `memory/map/generated/symbols.json`. A unit that touches those and nothing else its spec does not name owes no deviation record for them.
- An acceptance ledger cites code as `path#symbol`, never as a bare `path:line`.
