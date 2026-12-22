# Fold — aCountedHours: the seven built units' deviation records folded into their specs

**Serves:** research TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-33
**Caused-by:** TOOL-aCountedHours-33

## The prompt

> Build a prompt-writer fix first. But what's with the rest of the proposed fixes?

— the owner, 2026-12-22. This record folds what the seven units of that fix departed from.

## The brief

### Goal
FOLD: fold each deviation record listed under Items into the spec named above it: `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-deviation-1.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-deviation-2.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-deviation-3.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-deviation-4.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-26-deviation-5.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-26-deviation-6.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-26-deviation-7.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-27-deviation-8.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-27-deviation-9.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-27-deviation-10.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-27-deviation-11.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-29-deviation-12.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-29-deviation-13.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-30-deviation-14.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-30-deviation-15.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-30-deviation-16.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-31-deviation-17.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-31-deviation-18.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-31-deviation-19.md`, `memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-33-deviation-20.md`.

### Items
1. Into `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-25.md`, each at the section its **Departs from** line names:
   - record 1 — the allowance reader trims a pointer prompt's blank ends before it reads line one
   - record 2 — a moved spec refuses the builder's handoff, not the prompt writer's that AC1 renders
   - record 3 — the outside-allowance text names the file the allowance was read from
   - record 4 — the pass commit holds records and indexes the files-touched list leaves out
2. Into `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-26.md`, each at the section its **Departs from** line names:
   - record 5 — frame prints through unit 25's one pointer function
   - record 6 — the commit holds a mirror and records the files-touched list leaves out
   - record 7 — helpers the inventory leaves out
3. Into `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-27.md`, each at the section its **Departs from** line names:
   - record 8 — an absolute word under Files touched is no declared path
   - record 9 — arm 24's frame fixture lists an entry point
   - record 10 — the commit holds records the files-touched list leaves out
   - record 11 — closing the last unit owes the build's open asks a KEEP row
4. Into `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-29.md`, each at the section its **Departs from** line names:
   - record 12 — one more returned field, one more nested body and the suite's own helper
   - record 13 — the commit holds records the files-touched list leaves out
5. Into `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-30.md`, each at the section its **Departs from** line names:
   - record 14 — the card case hands its inputs as content
   - record 15 — one helper renders a framing by both routes
   - record 16 — the commit holds records the files-touched list leaves out
6. Into `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-31.md`, each at the section its **Departs from** line names:
   - record 17 — an odd backtick in double quotes reads as open
   - record 18 — a shift inside double parentheses opens no heredoc
   - record 19 — the Set-Content row holds variables where the criterion names a file
7. Into `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-33.md`, each at the section its **Departs from** line names:
   - record 20 — the parenthesis rule refuses one more kind of search, and the lists name it
8. In the spec of TOOL-aCountedHours-26, beside its own records, correct each mention of unit 25's functions to what
   was built: `render_pointer_prompt(text)` takes the prompt file's text alone and returns both lines, and there is no
   `render_pointer_line`. Nothing moves out of `main`. It shares that spec's section 9 line.

### Acceptance
- `python tools/memory-tree/build_records.py fold` over each unit's records exits 3, already folded.
- `git grep -c render_pointer_line` over the spec of unit 26 prints nothing.
- Each spec gains one revision, and its section 9 line names the records it folded.

### Gates
None in this pass. The main loop runs the memory checks after the commit, and the bar runs once at the close.

### Non-goals
- Change no product code, no design of a unit, and no other spec.
- Commit nothing: the main loop commits.

### Limitations
- The seven units are CLOSED and stay CLOSED. The fold records what their passes already built.
- A figure with a unit is pinned on its line: an id, a `path@blob:line`, PINNED with its date, or DERIVED.

### Reuse
- Each record's **After** line holds the sentence to state, and each spec's section 10 names the seams as built.
