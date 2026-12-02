# Revision — aWarnedSuite: the owner's answer to TOOL-aWarnedSuite-3's F1

**Serves:** research TOOL-aWarnedSuite-3
**Caused-by:** TOOL-aWarnedSuite-3

## The prompt

> not sure I understand this, find a better solution that doesn't require the owner to leave agent chat

The owner's first answer, 2026-11-17, to TOOL-aWarnedSuite-3's F1. After it, the session asked the revised question "how should the charter state the slow-suite opt-in rule without you committing a guarded file?" The owner picked "Kit line in charter (Recommended)". That option reads: unit 3 adds one line to the template's run-gates or unattended kit block, rendered into AGENTS.md's "Tools to rely on"; the guarded "on demand only" line stays, and the new line defines whose demand counts.

## The brief

### Goal
The owner resolved TOOL-aWarnedSuite-3's F1 with a third option, (c): no owner commit and no edit to `.governance/instructions.toml`. Unit 3 instead adds one line inside a `<!-- kit:… -->` block of the one-line "Tools to rely on" region of `coding-governance-agents.template.md`, which agents may edit and `tools/policy/guarded-paths.txt` does not list. The line is: "A slow self-test suite starts under an agent only on the owner's typed `slow suites:` opt-in; without it the agent warns that the run is owed." `AGENTS.md` is re-rendered from the template. The guarded rule "`GATE_SELFTESTS=1` runs the held kit self-tests on demand only" stays as written, and the new line says whose demand counts.

### Items
1. In `memory/builds/aWarnedSuite/spec/2026-11-17-spec-TOOL-aWarnedSuite-3.md`, give F1 a third option bullet, (c), with the wording above. Mark F1 `RESOLVED (owner, 2026-11-17): (c) Kit line in charter` in its own span. F2 and F3 already carry their marks: leave them.
2. Rewrite S10, the carrier table row for `.governance/instructions.toml`, AC8, the commit-order sentence about the owner's terminal commit, and the files-touched line to option (c). Pick the kit block whose kit owns the self-test runners (`run-gates` or `unattended`, whichever block the template renders for this repository) by reading the template, and say why. The line stays inside that block's `<!-- kit:… -->` markers so a target without the kit drops it.
3. Measure the template-size effect with `bash tools/check-template-size.sh` and state the figure. The spec already records that `AGENTS.md` measures 23230 bytes at BASE against its 23161 row: say what the new line does to that row and to the template's own row, and whether `tools/template-size-limits.txt` terms let a run raise them. If a raise is the owner's call, raise it as a new fork with options and a recommendation, never a silent raise. <!-- PINNED -->
4. Name any instruction-units or tags consequence the template edit owes (the instruction-edits and tags legs), using `python tools/check-spec-tokens.py --list` for the legs the files touched trip.
5. Bump the rev to rev-2 and add a revision-log line naming this record by its file stem.
6. Stage the spec and clear `python tools/check-spec-tokens.py --spec` over it. Do not commit. Return the spec's path and status line, each new or changed criterion's id with one line, any new fork with its recommendation, and the checker's final line.

### Acceptance
- F1 reads RESOLVED with the owner's pick (c), the rev is bumped, and the log names this record.
- S10, AC8 and the carrier row describe the kit line in the template and the `AGENTS.md` render, with no owner commit and no edit to `.governance/instructions.toml`.

### Gates
`check-spec-tokens.py --spec` over the spec.

### Non-goals
- Any edit to `.governance/instructions.toml` or another path that `tools/policy/guarded-paths.txt` lists.
- Any edit to TOOL-aWarnedSuite-1's or TOOL-aWarnedSuite-2's spec.
- Building anything.
