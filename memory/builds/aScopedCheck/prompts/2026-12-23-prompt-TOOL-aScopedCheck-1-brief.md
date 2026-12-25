# Brief — aScopedCheck: the text checks read a pass's own files, skip saved prompt logs, and run as one command for specs

**Serves:** research TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 TOOL-aScopedCheck-3
**Caused-by:** TOOL-aCountedHours-9

## The prompt

> Start all fixes that can run in parallel, dont wait

## The brief

### Goal

A builder checks the citations and figures of its own files before it commits. No pin check grades a saved prompt
log. A spec writer runs its four checks with one command.

### Items

1. **TOOL-aScopedCheck-1, order 1, Tier-2, closes TOOL-aCountedHours-9. A check that honours the file it is handed.**
   `positional.py check <file>...` reads those files alone and prints for them what the whole run prints for them. A
   file git does not track yet is read too, each of its lines counted as not yet committed. A name that is no file in
   the repository is refused, never read as clean. The number arm takes files the same way:
   `writing_practice.py check pinned-facts <file>...`. With no file, both run as they do today. The builder's role
   text gains one sentence that has it run both over the files it is about to commit, and fix what they find.
2. **TOOL-aScopedCheck-2, order 2, Tier-2, consumes 1, closes the half still open of TOOL-aCountedHours-24, and
   TOOL-dReboundCard-5. No pin check grades a saved prompt log.** A saved prompt log is a Markdown file directly under
   a build's `prompts/` folder whose own `gov:handoff` marker `roles_lib.extract_unfenced_marker` reads. Neither its
   file:line citations, its section citations, its pinned lines, its symbol citations nor its numbers are read. Every
   other file in that folder stays graded. One predicate decides it for both modules. The block walk that passes over
   handed copies goes, since the whole file is passed over. A list row for such a file is a note and not a red, so a
   sibling branch that widened one merges green, and `shrink` takes it off. Both lists are shrunk in the pass.
3. **TOOL-aScopedCheck-3, order 3, Tier-2, consumes 1 and 2, closes TOOL-aCountedHours-21. One command for the four
   spec checks.** One call over a list of specs runs hygiene check 12, the spec tokens, the lexicon and the writing
   practice, side by side, through the checkers as they are. It prints each one's output under its name, then one
   verdict line each, and exits non-zero where any of them does. A checker the repository does not have is named as
   not run. The spec writer's role text names this command in place of the four. `check-spec-tokens.py --help` prints
   its usage and exits, where today it runs the whole check.

### Acceptance

- A planted citation fault and a planted figure fault are each found by the check on that file alone, in the words the
  whole run uses for them, and a fault planted in another file is not mentioned.
- The same two faults in a saved prompt log are not reported by the whole run. In a brief, a spec and a record they are.
- One call over two specs gives the exit codes and findings that the four commands give apart, on a clean pair and on a
  pair with one planted fault for each checker that reads specs.
- `check-spec-tokens.py --help` prints usage and grades nothing.

### Gates

`positional (the citation check alone)` · `tags (the resolver's checks)` · `writing practice (records and units)` ·
`spec tokens (a spec's own names resolve)` · `roles catalogue` · `memory hygiene`. The full bar runs once, at the end.

### Non-goals

- `tools/run-gates/pass_shell.py`, and which legs the pass legs hold. Another session owns them.
- The rest of TOOL-aCountedHours-20. Two other sessions build it.
- Making the whole run of either checker faster.
- Grading anything new, or loosening a rule for a brief, a spec or a record.
- A new file for the spec command where a flag on `check-spec-tokens.py` answers the ask.

### Limitations

- `tools/roles/agents/` belongs to another session. Units 1 and 3 each make one small edit there, in one bullet, and
  re-render the agent files. A role over its byte budget may not grow, so a sentence added is paid for by one cut.
- Eight other sessions change the tree. Edits outside `positional.py`, `writing_practice.py` and `check-spec-tokens.py`
  stay small and are named in the return. `gov_tag.py` holds the section reader and the fixture plants, so unit 2 edits it.
- No pass runs a held self-test suite. A single plant through `gov_tag.py --fixture --plant <name>` or
  `writing_practice.py --fixture --plant <name>` is a probe and may run.
- The build merges nothing and pushes nothing.

### Reuse

- `positional.read_git_grep` already takes the paths it reads. `positional.read_handed_lines` already finds the saved
  logs. `check-spec-tokens.py --spec` and `check-memory-hygiene.sh --only 12 --spec` already grade a named spec.
- Records: TOOL-dFreeFlow-15 and TOOL-dGradedGrowth-3 (handed copies), PLAY-dOrderedCharter-26 (the arm),
  PLAY-dOrderedCharter-29 (the number arm), TOOL-dPavedRoad-1 (`--spec`), TOOL-aTrimmedWait-2 (`--only 12 --spec`).
- Recall terms used: positional, check, citation, pin, prompts, handoff, frozen, record, grandfathered, handed copy,
  pinned-facts.
- The concept tests are in `2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests.md`.

## Drawn from the session

> RULED on 2026-12-22: no pin check grades a saved prompt log. That covers citations and numbers inside frozen files under `memory/builds/*/prompts/`.
> Briefs that people write are not logs, so define the frozen class precisely and keep grading the rest.
— agent, the task of 2026-12-23 from the session that started this one

## Owner confirmation

Asked: none; the session that started this one relayed the owner's words above as the go for this scope.
Answer: Start all fixes that can run in parallel, dont wait
