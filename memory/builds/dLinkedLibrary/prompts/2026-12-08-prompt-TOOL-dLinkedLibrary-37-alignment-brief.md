**Serves:** journal TOOL-dLinkedLibrary-37
**Caused-by:** TOOL-dLinkedLibrary-37

# Alignment brief — TOOL-dLinkedLibrary-37, re-aligned to the run branch's head ahead of its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Re-align `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-37.md` (rev-2, base `5fede642`) to the run branch's head `b0836ca38`, so its build pass can build it as written. Both of its Files touched, `tools/memory-tree/record_origin.py` and `help/record-origin.md`, were created by TOOL-dLinkedLibrary-9, CLOSED at `3d5d8c78b`; `git log 5fede642..b0836ca38` over those paths derives what landed. The status stays `DEFERRED`.

### Items

- **R1 — the preconditions.** Re-verify every precondition of section 2 and every claim about current code at the
  head, each by full path and symbol. A precondition that no longer holds is an R item of its own, named in the
  revision line; one that is not built at the head is a divergence, named.
- **R2 — the shared files.** Re-read each Files touched path at the head and restate every S-item that edits one to
  the file as it now stands: a plant name, a flag, a check, an exit code or a help-page section another unit took
  is re-derived, never reused.
- **R3 — unit 9's surface.** The spec consumes TOOL-dLinkedLibrary-9 as landed at `3d5d8c78b`:
  `tools/memory-tree/record_origin.py#derive_origin`, `tools/memory-tree/record_origin.py#check_origin`,
  `tools/memory-tree/record_origin.py#derive_origin_rank`, its plants and `--selftest`, the
  `tools/memory-tree/tree_lib.py#read_header_origin` reader, the two `record origin` legs and `help/record-origin.md`.
  Restate every S-item, criterion and plant to those as landed, by path and symbol; a rule unit 9 already built is a
  divergence, named, and its criterion becomes a staged regression check. Unit 9's acceptance ledger,
  `memory/builds/dLinkedLibrary/build/2026-12-08-build-TOOL-dLinkedLibrary-9-acceptance-ledger.md`, records what
  its pass observed. A new plant joins unit 9's `--selftest` under the `record origin selftest` leg, so a ceiling or
  budget it moves is named.
- Every bare `path:line` cite is re-spelled as a path with a symbol or a section, or blob-pinned, and a section sign
  before a digit is spelled by name. Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander. Keep
  `memory/map/generated/` outputs out of Files touched, the pass running their generator. Check every Files touched
  path against the `watch:` list of `memory/guides/SESSION-KICKOFF.md`; a watched path owes that manifest's
  re-stamp, named in Files touched. Re-derive the section 7 leg line from the paths left, and name each hand-off
  change to the units its Edges block lists in the revision line.
- Write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line, and cite every `file#symbol` by
  its full tracked path. A new fork is settled under the delegated mandate
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), its mark reading
  `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List the items and this brief in the section 9 rev-3 line.

### Acceptance

- Unit 37 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-37` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 37, save an Edges mirror the re-alignment moves, named in the return.
