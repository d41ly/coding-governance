**Serves:** journal TOOL-dMindYourWords-1
**Caused-by:** TOOL-dMindYourWords-1

# Brief: dMindYourWords's unbuilt specs revised so the spec-token checker admits them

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
   spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dMindYourWords-1-spec-tokens-brief; nothing else moved.`
4. The batch, 44 specs (DERIVED from the sweep at `7c685cecc`), each
   `memory/builds/dMindYourWords/spec/*-spec-TOOL-dMindYourWords-<n>.md`, with the hits the sweep counted per tag:

- spec 1: 2 `[guards]`
- spec 2: 2 `[cite]`, 2 `[guards]`
- spec 3: 1 `[cite]`, 2 `[guards]`
- spec 4: 2 `[guards]`
- spec 5: 2 `[guards]`
- spec 6: 3 `[cite]`, 2 `[guards]`
- spec 7: 2 `[guards]`
- spec 8: 2 `[guards]`
- spec 9: 2 `[cite]`, 4 `[guards]`
- spec 10: 2 `[cite]`, 2 `[guards]`
- spec 11: 1 `[guards]`
- spec 12: 2 `[guards]`
- spec 13: 1 `[cite]`, 2 `[guards]`
- spec 14: 1 `[cite]`, 1 `[guards]`
- spec 15: 1 `[guards]`
- spec 16: 1 `[cite]`, 1 `[guards]`
- spec 17: 3 `[guards]`, 1 `[leg]`
- spec 22: 2 `[guards]`
- spec 23: 2 `[cite]`, 2 `[guards]`
- spec 24: 2 `[guards]`
- spec 25: 1 `[guards]`
- spec 26: 2 `[guards]`
- spec 27: 3 `[guards]`
- spec 28: 2 `[guards]`
- spec 29: 5 `[cite]`, 1 `[guards]`
- spec 30: 2 `[guards]`
- spec 31: 2 `[cite]`, 2 `[guards]`
- spec 32: 2 `[guards]`
- spec 33: 2 `[guards]`
- spec 35: 1 `[cite]`, 2 `[guards]`
- spec 36: 2 `[guards]`
- spec 37: 3 `[guards]`
- spec 40: 1 `[guards]`
- spec 41: 1 `[guards]`
- spec 42: 2 `[guards]`
- spec 43: 2 `[guards]`
- spec 44: 2 `[guards]`
- spec 45: 2 `[guards]`
- spec 46: 1 `[cite]`, 2 `[guards]`
- spec 47: 2 `[cite]`, 2 `[guards]`
- spec 48: 3 `[cite]`, 2 `[guards]`
- spec 49: 2 `[guards]`
- spec 50: 1 `[cite]`, 2 `[guards]`
- spec 52: 2 `[guards]`

### Acceptance

- `python tools/check-spec-tokens.py --spec <path>` prints no hit line naming a spec of this batch.
- Each revised spec carries its next rev, one new revision-log line naming this brief by its file stem, and
  `wc -c` under 49152 (PINNED, the spec size ceiling the checker's size join prints).
- `git diff --stat` names only spec files of this batch.

### Gates

memory hygiene · spec tokens (a spec's own names resolve)

### Non-goals

- No file outside the batch's spec files. No commit, no stage, no index render, no record: the main loop writes
  those. Scratch files go under `C:/Users/d41ly/AppData/Local/Temp/claude/9acdb3f1a88176d2/9b5fe1a2-476a-4446-8fb2-6c20e4dc8835/scratchpad/tok-dMindYourWords/` and nowhere else, and nothing outside that folder is deleted.
- No spec of another build, and no CLOSED or WONTDO spec. A parent spec that looks wrong is a line in your
  return, not an edit.
- No change to what a unit builds, no fork opened or re-opened, and no acceptance criterion added or dropped.
- A hit you cannot clear without a design change is left as it is and returned under `refused`, with the hit's
  line and the reason.
