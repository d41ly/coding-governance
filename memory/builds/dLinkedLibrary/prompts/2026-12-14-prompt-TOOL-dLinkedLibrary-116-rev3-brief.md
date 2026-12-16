**Serves:** journal TOOL-dLinkedLibrary-116
**Caused-by:** TOOL-dLinkedLibrary-116

# Revision brief — TOOL-dLinkedLibrary-116, rev-3 on its builder's second divergence

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-12-14-spec-TOOL-dLinkedLibrary-116.md` (rev-2) to rev-3 at the run
branch's head, so a builder can build it as written. Its builder handed the unit back from run `wf_ea09c674-13f`
because section 8 F4's pick cannot run inside a pass. It committed nothing. The status stays `INPROGRESS`.

### Items

- **R1 — F4's pick is refused, and the pocket is live.** Three facts the rev-2 pick did not have:
  - The up's destination `$HOME/codebase-map-pocket.retired` is refused by `tools/hooks/scratch-guard.js`: a command
    may write only under the sanctioned scratch roots, which on this node are `c:/temp`, `c:/temp/claude` and
    `c:/users/daily-agent/.claude`. The task rule puts every backup under the session scratchpad, which a reboot
    can clear.
  - The pocket is still written on this node: `lookups.jsonl` (3.4 MB, PINNED, the builder's read) was last
    written 2026-12-14 16:20. `tools/codebase-map/reuse_lookup.py` is still tracked on `main` and `origin/main`;
    this build's TOOL-dLinkedLibrary-3 deleted it on the run branch (commit `b4199ec1c`). Any session on the
    primary tree's `main` checkout re-creates the pocket until this build lands, so a move made inside a pass does
    not hold to the close.
  - TOOL-dLinkedLibrary-3 already ships the retirement's upgrade step, `codebase-map/retire-reuse-lookup`
    (`tools/govkit/steps/retire_reuse_lookup.py`, its `[[upgrade]]` row in `tools/codebase-map/kit.toml`, beside
    the `[[retired]]` row `codebase-map/reuse-lookup` of `tools/govkit/registry.toml`). Its up removes the program
    and agent file from a target's kit directory and touches no pocket. Rev-2's option (d) rejected an upgrade
    step as a new public surface; this one exists.
  Re-decide F4 with these facts. Each option says when and by whom the pocket's disposal runs relative to the
  landing, where the pocket goes (or that it is deleted, with who decides), how this build's own close and bar read
  the `record-kinds` leg on node a meanwhile, and how nodes b, c and d get it. A pick that a pass cannot carry out
  under the hook names who does it instead, and that step's place in the close. Keep AC11 observable by whoever
  runs it, and re-state S6, Migration, section 5's migration and risks lines, and AC11 to agree.
- **R2 — keep the built work reusable.** The builder built S1, S2, S3, S4, S5, S7 and S9 before handing back and
  saved the patch at `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-116-wip.patch`; every probe it
  ran over that work passed. Leave those sections unchanged unless R1 forces an edit, and name any edit in the
  rev-3 line.
- **R3 — the S8 reading.** The builder read eight of the nine `adopt_program.py` plants on node a over
  `14930df59` (census 50.8 s, practices 75.8 s, split 22.0 s, floor 23.2 s, decline 35.0 s, trailers 8.7 s,
  reconstruct 66.2 s, origin 34.7 s; PINNED, its return). Leave S8 as written: the next pass takes the whole reading
  over its own base.
- The spec format's checks apply. Cite every `file#symbol` by its full tracked path. Write no numeric fact without an
  id, a path#symbol, PINNED or DERIVED on its line. Cite a build-method section by its `doc.` alias tag. A choice the
  items leave open is a fork in section 8, resolved under the delegated mandate, its mark
  `RESOLVED (agent, YYYY-MM-DD, delegated)`; a pick that deletes the owner's data or acts on another node is the
  owner's, held as an ask, not resolved.
- List R1, R2, R3 and this brief in the section 9 rev-3 line, and name every file the pick adds to Files touched:
  the main loop widens the dispatch from that list.

### Acceptance

- Unit 116 is at rev-3, and its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-116` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Moving or deleting the pocket. The spec decides who does, and when.
- Any spec but unit 116. Name any mirror the revision moves in the return.
