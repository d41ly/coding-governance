**Serves:** journal DEPL-dShippedRelease-1
**Caused-by:** DEPL-dShippedRelease-1

# Brief: dShippedRelease's unbuilt specs re-grounded on main at 04fefcde5c, before its build run

## The prompt

> Re-ground both

— the owner, 2026-12-26, of the specs of dIndexedDesign and dShippedRelease, the two chain builds that can start next.

## The brief

### Goal

Every spec of your batch states the tree as it is at `04fefcde5c`, so a builder can build from it without meeting a
name, a path, a verb, an exit code or a behaviour that has moved. Your batch is the one below whose lead is the unit
your handoff names: revise every spec of that batch, and no other. The last re-ground read `418a4dfed`; dWellOiledMachine, dLinkedLibrary and dFurnishedOrders all landed since the last re-ground.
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
   naming the headings touched, what moved, and this brief by its file stem, `2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief`. A spec that needs no change
   is left byte-identical and returned as `unchanged`.
7. **Kept bytes.** Every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, every
   clause token a carried clause quotes, every criterion's label, and everything between the `gen:spec-records`
   markers stay as they are.
8. **Figures.** A count you write or keep carries DERIVED or PINNED on its own line, or is reworded away; a red-when
   clause is no exception.
9. **Siblings.** Other writers hold the other batches at the same time. A fact of yours that another spec of this
   build contradicts, or depends on, is returned under `siblings` as spec number, sentence and correction, never edited.

### The batches

**Batch a, lead `DEPL-dShippedRelease-10`:** specs 10, 21, 65, 66, 23, 100, 31, 11, 12.

- spec 10: checker `[guards]`; cites `TOOL-dLinkedLibrary-8`, `TOOL-dWellOiledMachine-10`, `TOOL-dWellOiledMachine-14`
- spec 21: checker `[guards]`
- spec 23: checker `[guards]`
- spec 31: checker `[guards]`; names a path that is gone: `reuse_lookup.py`
- spec 11: checker `[guards]`; cites `TOOL-dWellOiledMachine-18`
- spec 12: checker `[guards]`; cites `TOOL-dWellOiledMachine-18`, `TOOL-dWellOiledMachine-48`, `TOOL-dWellOiledMachine-58`, `TOOL-dWellOiledMachine-60`

**Batch b, lead `DEPL-dShippedRelease-49`:** specs 49, 50, 1, 70, 71, 72, 81, 82, 93, 2, 103, 13, 4.

- spec 1: checker `[guards]`; cites `TOOL-dWellOiledMachine-58`
- spec 71: checker `[guards]`
- spec 72: checker `[guards]`
- spec 93: checker `[guards]`
- spec 13: checker `[guards]`; cites `TOOL-dWellOiledMachine-27`, `TOOL-dWellOiledMachine-4`, `TOOL-dWellOiledMachine-48`
- spec 4: checker `[guards]`; cites `TOOL-dWellOiledMachine-18`, `TOOL-dWellOiledMachine-58`, `TOOL-dWellOiledMachine-6`, `TOOL-dWellOiledMachine-60`

**Batch c, lead `DEPL-dShippedRelease-53`:** specs 53, 14, 56, 58, 59, 68, 69, 15, 51, 52, 60, 73, 92, 94.

- spec 14: checker `[guards]`; cites `TOOL-dWellOiledMachine-27`, `TOOL-dWellOiledMachine-4`, `TOOL-dWellOiledMachine-60`
- spec 58: cites `TOOL-dWellOiledMachine-6`
- spec 68: checker `[guards]`
- spec 15: checker `[guards]`; cites `TOOL-dWellOiledMachine-13`, `TOOL-dWellOiledMachine-17`, `TOOL-dWellOiledMachine-20`, `TOOL-dWellOiledMachine-27`, `TOOL-dWellOiledMachine-59`
- spec 51: checker `[guards]`
- spec 52: checker `[guards]`
- spec 94: checker `[guards]`

**Batch d, lead `DEPL-dShippedRelease-95`:** specs 95, 6, 55, 79, 80, 83, 84, 85, 90, 123, 27, 77, 86, 91, 108.

- spec 6: cites `TOOL-dWellOiledMachine-20`
- spec 27: checker `[guards]`; cites `TOOL-dWellOiledMachine-14`, `TOOL-dWellOiledMachine-33`, `TOOL-dWellOiledMachine-36`, `TOOL-dWellOiledMachine-39`

**Batch e, lead `DEPL-dShippedRelease-109`:** specs 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 129, 5, 105, 124, 130, 132, 133.

- spec 116: checker `[guards]`
- spec 5: checker `[guards]`; cites `TOOL-dWellOiledMachine-18`, `TOOL-dWellOiledMachine-47`, `TOOL-dWellOiledMachine-48`, `TOOL-dWellOiledMachine-58`

**Batch f, lead `DEPL-dShippedRelease-135`:** specs 135, 136, 137, 30, 134, 142, 143, 3, 25, 7, 61.

- spec 30: cites `TOOL-dWellOiledMachine-27`, `TOOL-dWellOiledMachine-58`
- spec 3: checker `[guards]`; cites `TOOL-dWellOiledMachine-13`, `TOOL-dWellOiledMachine-18`, `TOOL-dWellOiledMachine-48`, `TOOL-dWellOiledMachine-59`
- spec 7: checker `[guards]`; cites `TOOL-dLinkedLibrary-8`, `TOOL-dWellOiledMachine-13`, `TOOL-dWellOiledMachine-17`, `TOOL-dWellOiledMachine-48`, `TOOL-dWellOiledMachine-59`

**Batch g, lead `DEPL-dShippedRelease-62`:** specs 62, 63, 64, 16, 96, 97, 98, 99, 101, 102, 104, 20, 76, 119, 121, 17.

- spec 16: checker `[guards]`; cites `TOOL-dWellOiledMachine-17`, `TOOL-dWellOiledMachine-48`
- spec 20: cites `TOOL-dLinkedLibrary-8`
- spec 17: checker `[guards]`; cites `TOOL-dLinkedLibrary-8`, `TOOL-dWellOiledMachine-14`

**Batch h, lead `DEPL-dShippedRelease-75`:** specs 75, 28, 67, 29, 18, 24, 8, 26, 54, 57, 74, 19.

- spec 28: cites `TOOL-dLinkedLibrary-23`, `TOOL-dLinkedLibrary-8`
- spec 24: names a path that is gone: `gate-guard.fragment.json`, `stop-guard.fragment.json`
- spec 8: cites `TOOL-dWellOiledMachine-20`
- spec 26: checker `[guards]`; cites `TOOL-dWellOiledMachine-20`
- spec 19: cites `TOOL-dLinkedLibrary-51`, `TOOL-dLinkedLibrary-8`, `TOOL-dWellOiledMachine-17`

**Batch i, lead `DEPL-dShippedRelease-87`:** specs 87, 88, 89, 22, 120, 122, 9, 126, 127, 128, 78, 140, 145.

- spec 22: cites `TOOL-dWellOiledMachine-16`, `TOOL-dWellOiledMachine-17`, `TOOL-dWellOiledMachine-20`, `TOOL-dWellOiledMachine-59`
- spec 9: cites `TOOL-dLinkedLibrary-18`, `TOOL-dLinkedLibrary-52`, `TOOL-dWellOiledMachine-11`, `TOOL-dWellOiledMachine-21`
- spec 78: checker `[guards]`

**Batch j, lead `DEPL-dShippedRelease-106`:** specs 106, 125, 131, 138, 141, 144.

- spec 106: checker `[guards]`
- spec 125: checker `[guards]`
- spec 141: checker `[guards]`
- spec 144: checker `[guards]`

### Acceptance

- `python tools/check-spec-tokens.py --run-checks <your specs>` prints no red line naming a spec of your batch, and
  `python tools/playbook/positional.py check` names no unlisted citation in one.
- Every spec of your batch is in your return as `revised`, `unchanged` or `already-built`, a revised one with one
  sentence on what moved.
- `git diff --stat -- memory/builds/dShippedRelease/spec/` shows, of your doing, only specs of your batch.

### Gates

None in the pass beyond the checks named above. The main loop runs the rest.

### Non-goals

- No product code, no suite, no self-test, no bar, no commit, no stage, no index render, no record and no ask row.
- No spec of another batch or build, and no CLOSED or WONTDO spec.
- No criterion dropped, and no change to what a unit builds beyond what the tree forces.
- No review of the design, the wording or the size. A spec ending over 49152 bytes (PINNED, the ceiling the
  checker's size join prints) is named in your return and not trimmed.
- Scratch files go under `D:/tmp/claude/s/887031122417/scratchpad/dShippedRelease-<batch letter>/` alone.
