**Serves:** journal TOOL-dFurnishedOrders-15
**Caused-by:** TOOL-dFurnishedOrders-15

# Brief: dFurnishedOrders's unbuilt specs re-grounded on the tree and on its landed parents, batch b

## The prompt

> Run a spec re-ground but do not resume any builds yet.

— the owner, 2026-12-03, who then chose the scope "Mixed depth": the spec-token hits fixed in all eleven unbuilt
chain builds, and a cross-read against the landed parents for the four builds whose parents have all landed.

## The brief

### Goal

Revise each spec listed under Items in place, one rev bump and one revision-log line each, so that two things
hold on this branch, whose HEAD is `7c685cecc`: `python tools/check-spec-tokens.py --spec <that spec>` prints
no hit for it, and every row of the cross-check record that names it is folded into its text, written as an
open fork, or refused with the line that refutes it. The record is
`memory/builds/dFurnishedOrders/build/2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck.md`: each row gives the spec, the parent unit, what the spec assumes, what the parent built, and
the change the reader proposes.

### Items

The spec your handoff names leads this batch. Revise every spec of the batch, and no other: the handoff's one
unit id is the batch's name, not its bound.

1. The checker's hits. Run `python tools/check-spec-tokens.py --spec <path>` for each spec below and fix every
   hit it prints for that spec:
   - `[guards]`: add the named leg to the leg line under the Gates heading, spelled as `tools/gate-legs.json`
     names it; where the unit does not write the tripping path at HEAD, correct Files touched instead.
   - `[leg]`: replace the token with the leg that now carries that check, or drop it when none does.
   - `[path]`: re-point the citation at the tracked file that holds the fact, or reword it so it no longer
     reads as a path; a `{prefix}/` spelling of a kit path is written `tools/` here.
   - `[cite]`: re-cite a `path:line` citation as `path#symbol`, the symbol read from the file at HEAD.
   - `[bar]`: rewrite the observation as the staged break, `--selftest` flag or fixture the checker's message
     names, keeping the suite on a `New arm:` line. `[ac-order]`: reorder the criteria, every label kept.
2. The record's rows. Read each row listed for your specs, then re-read both sides at HEAD before you edit:
   the spec's sentence, and the code or record the row names. The readers ran no skeptic, so you are the check.
   - A row whose change is a rename, a re-citation, a re-pointed path, a restated fact or a dead branch to
     remove: make it. Cite code as `path#symbol` and a parent spec by its heading, never by line.
   - A row whose change needs a choice the spec cannot derive from the parent as built (a new reader, a moved
     responsibility, an ask whose owning build has landed, a dependency on a parent unit that ended DEFERRED):
     state the as-built fact where the assumption stood, and write the choice as a fork under the spec's
     open-questions heading, with its options and a recommendation, left open for the owner. Decide none
     silently, and re-open no fork the owner already resolved: a resolved fork the parent contradicts gets a
     new fork that names it.
   - A row whose verdict is UNKNOWN UNTIL BUILT: add its question under the open-questions heading as one
     the build run settles before the unit is dispatched.
   - A row the code does not bear out today: leave the spec as it is and return the row under `refused`
     with the line that refutes it.
3. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every
   clause token a carried clause quotes, byte-identical: the coverage join matches them literally.
4. Each status header keeps its status and every other cell: bump only `rev-<n>`, once per spec. Add one line
   at the end of the revision log, in the log's existing form: `- rev-<n> · 2026-12-03 · <headings touched> ·
   <what moved>, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-15-reground-brief and the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck, rows <numbers>.`
5. The batch, 22 specs (DERIVED from the sweep and the record), each
   `memory/builds/dFurnishedOrders/spec/*-spec-TOOL-dFurnishedOrders-<n>.md`, with the checker's hit counts and the record's row numbers:

- spec 15: checker 2 `[guards]`; rows 33, 34, 35, 36
- spec 16: checker 5 `[guards]`; rows 37, 38, 39
- spec 17: checker 2 `[guards]`; rows 40, 41, 42
- spec 18: checker 2 `[guards]`; rows 43, 44
- spec 19: checker 1 `[guards]`; rows 45, 46
- spec 20: checker 5 `[guards]`; rows 47
- spec 22: checker 2 `[guards]`; rows 48
- spec 24: checker 2 `[guards]`
- spec 26: checker 2 `[guards]`
- spec 27: checker 3 `[guards]`
- spec 28: checker 2 `[guards]`
- spec 29: checker 2 `[guards]`, 1 `[leg]`; rows 49, 50
- spec 30: checker 1 `[guards]`
- spec 31: checker 2 `[guards]`
- spec 32: checker 2 `[guards]`
- spec 33: checker 2 `[guards]`
- spec 34: checker 2 `[guards]`
- spec 37: checker 2 `[guards]`, 1 `[leg]`; rows 51, 52
- spec 39: checker 2 `[guards]`
- spec 42: checker 4 `[guards]`, 1 `[leg]`; rows 53, 54, 55, 56
- spec 46: checker 1 `[cite]`, 5 `[guards]`
- spec 57: checker 1 `[cite]`

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` prints no hit line naming a spec of this batch.
- Every row number listed above is named in your return as folded, forked or refused.
- Each revised spec carries its next rev and one new revision-log line naming this brief by its file stem.
  A spec that ends over 49152 bytes (PINNED, the spec size ceiling the checker's size join prints) is named
  in your return with its size, and is not trimmed.
- `git diff --stat -- memory/builds/dFurnishedOrders/spec/` names only spec files of this batch and of its sibling batches.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No file outside the batch's spec files. No commit, no stage, no index render, no record, and no row in any
  `BACKLOG.md`: the main loop writes those, so an ask a fork needs is named in your return.
  Scratch files go under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/fold-dFurnishedOrders-b/` and nowhere else, and nothing outside that folder is deleted.
- No spec of another build or another batch, and no CLOSED or WONTDO spec. A parent spec that looks wrong is a
  line in your return, not an edit.
- No acceptance criterion dropped, and no change to what a unit builds beyond what a row's change states.
