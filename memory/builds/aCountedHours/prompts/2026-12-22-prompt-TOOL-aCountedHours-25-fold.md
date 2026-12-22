# Fold — aCountedHours: TOOL-aCountedHours-25's four deviation records folded into its spec

**Serves:** research TOOL-aCountedHours-25
**Caused-by:** TOOL-aCountedHours-25

## The prompt

> Build a prompt-writer fix first. But what's with the rest of the proposed fixes?

— the owner, 2026-12-22. This record folds what the first unit of that fix departed from.

## The brief

### Goal
FOLD: fold `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-deviation-1.md` (the allowance reader trims a pointer prompt's blank ends), `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-deviation-2.md` (the fact check is observed on a builder's handoff), `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-deviation-3.md` (the outside-allowance text names the file it read) and `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-deviation-4.md` (the records the pass commit also holds) into `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-25.md`.

### Items
1. Fold each listed record at the section its **Departs from** line names.
2. In `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-26.md`, and nowhere else in it, correct each mention of unit 25's functions to what was built: `render_pointer_prompt(text)` takes the prompt file's text alone and returns both lines, and there is no `render_pointer_line`. Nothing moves out of `main`. This is a revision of that spec with its own section 9 line.

### Acceptance
`build_records.py fold` over each listed record exits 3, already folded. `grep render_pointer_line` over the second spec prints nothing.

### Gates
None in this pass. The main loop runs the pass legs after the commit, and the bar runs once at the close.

### Non-goals
- Change no product code, no design of either unit, and no other spec.
- Commit nothing: the main loop commits.

### Limitations
- Unit 25 is CLOSED. The fold records what its pass already built.

### Reuse
- The seams each spec's section 10 names, and `tools/roles/handoff.py#render_pointer_prompt` as built.
