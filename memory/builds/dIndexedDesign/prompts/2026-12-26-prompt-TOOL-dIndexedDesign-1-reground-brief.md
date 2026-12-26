**Serves:** journal TOOL-dIndexedDesign-1
**Caused-by:** TOOL-dIndexedDesign-1

# Brief: dIndexedDesign's unbuilt specs re-grounded on main at 04fefcde5c, before its build run

## The prompt

> Re-ground both

— the owner, 2026-12-26, of the specs of dIndexedDesign and dShippedRelease, the two chain builds that can start next.

## The brief

### Goal

Every spec of your batch states the tree as it is at `04fefcde5c`, so a builder can build from it without meeting a
name, a path, a verb, an exit code or a behaviour that has moved. Your batch is the one below whose lead is the unit
your handoff names: revise every spec of that batch, and no other. The last re-ground read `418a4dfed`; dLinkedLibrary and dFurnishedOrders landed since the last re-ground, and dWellOiledMachine, a parent of none of these specs, landed beside them.
Many builds outside the chain landed too, so a changed file is not always a chain build's.

### Items

1. **The checker.** Run `python tools/check-spec-tokens.py --run-checks <every spec path of your batch>` in one call
   first, and fix every hit it prints for your specs. `[guards]`: add the leg the hit names to the leg line under the
   Gates heading, spelled as `tools/gate-legs.json` names it; where the unit does not write the tripping path at HEAD,
   correct Files touched instead. `[cite]`: re-cite `path:line` as `path#symbol`, read from the file at HEAD.
2. **The tree.** Read each spec whole. Check every claim it makes about code, a file, a verb, a flag, a function and
   its arguments, a policy key, a leg, a printed line, an exit code, a record's shape or a guide's section against
   HEAD. `git diff --stat 418a4dfed HEAD -- <path>` says whether a cited file moved, and `git log -S` finds what
   replaced a name. Order of authority: the landed code; then the deviation and red-fix records in the owning build's
   `build/` folder; then the owning unit's spec. Re-cite code as `path#symbol` and a spec by its heading, never by line.
3. **Behaviour, which no checker reads.** For each acceptance criterion's command, read the code or run it where it
   only reads, and state its real output and exit code. For each function or file the unit changes, grep its callers
   and the suites and fixtures that copy it, and widen Files touched where one would break. For each new rule or
   refusal the unit adds, state what the readers of that input do with it today.
4. **Built already.** A scope item landed code now serves is narrowed to what is left and cites the symbol that
   serves the rest. A unit with nothing left to build keeps its text and its status, and is returned as
   `already-built` with the symbols that serve each scope item: retiring it is the main loop's act.
5. **Forks.** Re-open no resolved fork. Where the tree contradicts a resolved one, or a revision needs a choice the
   tree does not settle, add a new F-item under Open questions with its options, pick by the build method's M3 rule,
   and mark it in place in the shape `memory/TEMPLATE-SPEC.md` states for section 8, dated 2026-12-26. Leave it open
   only where the pick needs an act of a class in "What still waits for the owner" of
   `memory/guides/UNATTENDED-PROTOCOL.md`. Return every pick and every open fork.
6. **The header and the log.** A spec whose text changes gets one rev bump, the header date 2026-12-26 and the
   header `base 04fefcde`, every other cell kept, and one revision-log line at the end, in the log's existing form,
   naming the headings touched, what moved, and this brief by its file stem, `2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief`. A spec that needs no change
   is left byte-identical and returned as `unchanged`.
7. **Kept bytes.** Every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every
   clause token a carried clause quotes, every criterion's label, and everything between the `gen:spec-records`
   markers stay as they are.
8. **Figures.** A count you write or keep carries DERIVED or PINNED on its own line, or is reworded away; a red-when
   clause is no exception.
9. **Siblings.** Other writers hold the other batches at the same time. A fact of yours that another spec of this
   build contradicts, or depends on, is returned under `siblings` as spec number, sentence and correction, never edited.

### The batches

**Batch a, lead `TOOL-dIndexedDesign-9`:** specs 9, 12, 16, 1, 35, 7.

- spec 9: checker `[guards]`; cites `TOOL-dLinkedLibrary-3`; names a path that is gone: `replay-phrases.py`
- spec 12: checker `[guards]`; cites `TOOL-dLinkedLibrary-22`
- spec 16: checker `[guards]`
- spec 1: checker `[guards]`
- spec 35: checker `[guards]`
- spec 7: checker `[guards]`

**Batch b, lead `TOOL-dIndexedDesign-36`:** specs 36, 39, 44, 2, 45, 50, 6, 8, 13.

- spec 39: checker `[guards]`
- spec 44: checker `[guards]`
- spec 2: checker `[guards]`
- spec 50: checker `[guards]`
- spec 8: cites `TOOL-dLinkedLibrary-13`
- spec 13: checker `[guards]`; cites `TOOL-dLinkedLibrary-2`, `TOOL-dLinkedLibrary-3`

**Batch c, lead `TOOL-dIndexedDesign-20`:** specs 20, 32, 5, 33, 34, 42, 4, 31, 43.

- spec 20: checker `[guards]`
- spec 5: checker `[guards]`; cites `TOOL-dLinkedLibrary-13`, `TOOL-dLinkedLibrary-2`, `TOOL-dLinkedLibrary-30`
- spec 33: cites `TOOL-dLinkedLibrary-2`
- spec 4: cites `TOOL-dLinkedLibrary-1`, `TOOL-dLinkedLibrary-2`, `TOOL-dLinkedLibrary-3`
- spec 31: cites `TOOL-dLinkedLibrary-2`

**Batch d, lead `TOOL-dIndexedDesign-14`:** specs 14, 10, 11, 15, 3, 37.

- spec 14: checker `[guards]`; cites `TOOL-dFurnishedOrders-4`, `TOOL-dLinkedLibrary-2`, `TOOL-dLinkedLibrary-24`
- spec 10: checker `[guards]`
- spec 15: checker `[guards]`
- spec 37: checker `[guards]`

**Batch e, lead `TOOL-dIndexedDesign-38`:** specs 38, 40, 41, 46, 47, 48, 49, 51, 52, 53.

- spec 38: checker `[guards]`; names a path that is gone: `replay-phrases.py`
- spec 40: checker `[cite]`
- spec 46: checker `[guards]`
- spec 52: checker `[guards]`
- spec 53: checker `[guards]`

### Acceptance

- `python tools/check-spec-tokens.py --run-checks <your specs>` prints no red line naming a spec of your batch, and
  `python tools/playbook/positional.py check` names no unlisted citation in one.
- Every spec of your batch is in your return as `revised`, `unchanged` or `already-built`, a revised one with one
  sentence on what moved.
- `git diff --stat -- memory/builds/dIndexedDesign/spec/` shows, of your doing, only specs of your batch.

### Gates

None in the pass beyond the checks named above. The main loop runs the rest.

### Non-goals

- No product code, no suite, no self-test, no bar, no commit, no stage, no index render, no record and no ask row.
- No spec of another batch or build, and no CLOSED or WONTDO spec.
- No criterion dropped, and no change to what a unit builds beyond what the tree forces.
- No review of the design, the wording or the size. A spec ending over 49152 bytes (PINNED, the ceiling the
  checker's size join prints) is named in your return and not trimmed.
- Scratch files go under `D:/tmp/claude/s/887031122417/scratchpad/dIndexedDesign-<batch letter>/` alone.
