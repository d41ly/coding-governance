**Serves:** journal TOOL-dLinkedLibrary-8
**Caused-by:** TOOL-dLinkedLibrary-8

# Alignment brief — TOOL-dLinkedLibrary-8, re-aligned to the run branch's head ahead of its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Re-align `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-8.md` (rev-6, re-grounded at `f4c945f01`, its
section 8 F6 settled at `65dc97382`) to the run branch's head, so its build pass can build it as written. Since rev-6, the units of this build
that closed have rewritten the shared files R2 names: TOOL-dLinkedLibrary-1, -4, -6, -11, -13, -21, -22, -43 and -106
(DERIVED, `git log f4c945f01..HEAD` over those files). TOOL-dLinkedLibrary-7's pass, merging beside this one, adds an
`annotations.lookup` row to `tools/policy/catalogue.toml` and touches no other file R2 names. The status
stays `DEFERRED`.

### Items

- **R1 — the preconditions.** Re-verify every precondition of section 2 and every claim about current code at the
  head, each by full path and symbol. A precondition that no longer holds is an R item of its own, named in the
  revision line; one that is not built at the head is a divergence, named.
- **R2 — the shared files.** `tools/memory-tree/check-memory-hygiene.sh`, `tools/memory-tree/record_kinds.py`,
  `tools/memory-tree/record-kinds.toml`, `tools/loop/item-schema.toml`, `tools/loop/loop.toml`,
  `tools/policy/catalogue.toml` and `help/README.md` were edited by the closed units above. Re-read each at the head
  and restate every S-item that edits one to the file as it now stands: a check number, a record kind, an item
  step or a catalogue row another unit took is re-derived, never reused.
- **R3 — unit 1's surface.** The spec's only `consumes-from` is TOOL-dLinkedLibrary-1, CLOSED. Restate what S-items
  read from it to what unit 1 landed, by path and symbol.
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
- List the items and this brief in the section 9 rev-7 line.

### Acceptance

- Unit 8 is at rev-7; its section 9 rev-7 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-8` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 8, save an Edges mirror the re-alignment moves, named in the return.
