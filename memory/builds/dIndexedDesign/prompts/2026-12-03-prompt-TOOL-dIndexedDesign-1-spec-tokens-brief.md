**Serves:** journal TOOL-dIndexedDesign-1
**Caused-by:** TOOL-dIndexedDesign-1

# Brief: dIndexedDesign's unbuilt specs revised so the spec-token checker admits them

## The prompt

> Run a spec re-ground but do not resume any builds yet.

— the owner, 2026-12-03, who then chose the scope "Mixed depth": the spec-token hits fixed in all eleven unbuilt
chain builds, and a cross-read against the landed parents for the four builds whose parents have all landed.

## The brief

### Goal

Revise each spec listed under Items in place, as a rev bump with one revision-log line each, so
`python tools/check-spec-tokens.py --spec <that spec>` prints no hit for it on this branch, whose HEAD is
`7c685cecc`. The specs were written weeks ago, the tree moved under them, and no design changes here.

### Items

The spec your handoff names leads this batch. Revise every spec of the batch, and no other: the handoff's one
unit id is the batch's name, not its bound.

1. Run `python tools/check-spec-tokens.py --spec <path>` for each spec below, once per spec or with several
   `--spec` flags in one call, and fix every hit it prints for that spec. The tags it prints:
   - `[guards]`: the spec's Files touched list names a path that trips a leg's guard, and the leg is absent from
     the leg line under the Gates heading. Add the named leg to that line, spelled as `tools/gate-legs.json`
     names it. Where the path is one the unit does not write at HEAD, correct Files touched instead and say why
     in the revision-log line.
   - `[leg]`: the token is no leg name in `tools/gate-legs.json`. Replace it with the leg that now carries that
     check, found by reading `tools/gate-legs.json`, or drop it when none does.
   - `[path]`: the cited path is not tracked. Re-point it at the tracked file that holds the fact, or reword the
     citation so it no longer reads as a path. A `{prefix}/` spelling of a kit path is written `tools/` here.
   - `[cite]`: a `path:line` citation points past the file's end or at other text. Re-cite it as `path#symbol`,
     the symbol read from the file at HEAD. Blob-pin nothing that is not a code-file line citation.
   - `[bar]`: an acceptance observation spells a suite or a bar. Rewrite it as the staged break, the
     `--selftest` flag or the fixture observation the checker's message names, and keep the suite on a
     `New arm:` line.
   - `[ac-order]`: the acceptance criteria are out of ascending order. Reorder them, every label kept.
2. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every
   clause token a carried clause quotes, byte-identical: the coverage join matches them literally.
3. Each status header keeps its status and every other cell: bump only `rev-<n>`. Add one line at the end of the
   revision log, in the log's existing form: `- rev-<n> · 2026-12-03 · <headings touched> · <what moved>, as the
   spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.`
4. The batch, 32 specs (DERIVED from the sweep at `7c685cecc`), each
   `memory/builds/dIndexedDesign/spec/*-spec-TOOL-dIndexedDesign-<n>.md`, with the hits the sweep counted per tag:

- spec 1: 3 `[guards]`
- spec 2: 3 `[guards]`
- spec 3: 5 `[guards]`
- spec 4: 1 `[guards]`
- spec 5: 1 `[guards]`
- spec 6: 4 `[guards]`
- spec 7: 1 `[guards]`
- spec 8: 1 `[guards]`
- spec 9: 4 `[guards]`
- spec 10: 3 `[guards]`
- spec 11: 3 `[guards]`
- spec 12: 1 `[guards]`
- spec 13: 3 `[guards]`
- spec 14: 3 `[guards]`
- spec 15: 2 `[guards]`
- spec 16: 7 `[guards]`
- spec 31: 1 `[guards]`
- spec 32: 4 `[guards]`
- spec 33: 4 `[guards]`
- spec 34: 4 `[guards]`
- spec 35: 2 `[guards]`, 1 `[leg]`
- spec 38: 2 `[cite]`, 5 `[guards]`, 1 `[leg]`
- spec 39: 2 `[guards]`
- spec 40: 2 `[cite]`
- spec 41: 3 `[guards]`
- spec 44: 2 `[guards]`
- spec 46: 4 `[guards]`, 1 `[leg]`
- spec 48: 3 `[guards]`
- spec 49: 1 `[guards]`
- spec 50: 2 `[guards]`
- spec 51: 3 `[guards]`
- spec 53: 3 `[guards]`

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` prints no hit line naming a spec of this batch.
- Each revised spec carries its next rev, one new revision-log line naming this brief by its file stem, and
  `wc -c` under 49152 (PINNED, the spec size ceiling the checker's size join prints).
- `git diff --stat` names only spec files of this batch.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No file outside the batch's spec files. No commit, no stage, no index render, no record: the main loop writes
  those. Scratch files go under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/tok-dIndexedDesign/` and nowhere else, and nothing outside that folder is deleted.
- No spec of another build, and no CLOSED or WONTDO spec. A parent spec that looks wrong is a line in your
  return, not an edit.
- No change to what a unit builds, no fork opened or re-opened, and no acceptance criterion added or dropped.
- A hit you cannot clear without a design change is left as it is and returned under `refused`, with the hit's
  line and the reason.
