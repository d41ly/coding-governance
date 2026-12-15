**Serves:** journal TOOL-dLinkedLibrary-3
**Caused-by:** TOOL-dLinkedLibrary-3

# Alignment brief — TOOL-dLinkedLibrary-3, re-aligned to the run branch's head ahead of its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Re-align `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-3.md` (rev-5, base `5fede642`) to the run branch's head `ec09996f4`, so its build pass can build it as written. Since
its base, the units of this build that closed have rewritten files its Files touched names; `git log 5fede642..ec09996f4` over
those paths derives which. The status stays `DEFERRED`.

### Items

- **R1 — the preconditions.** Re-verify every precondition of section 2 and every claim about current code at the
  head, each by full path and symbol. A precondition that no longer holds is an R item of its own, named in the
  revision line; one that is not built at the head is a divergence, named.
- **R2 — the shared files.** Re-read each Files touched path at the head and restate every S-item that edits one to
  the file as it now stands: a check number, a record kind, a leg, an item step or a catalogue row another unit took
  is re-derived, never reused.
- **R3 — the landed units over its files.** Since `5fede642` these units of this build rewrote paths its Files
  touched names (DERIVED, `git log 5fede642..ec09996f4` over them): TOOL-dLinkedLibrary-4, -5, -6, -7, -8, -9, -13,
  -15, -16, -17, -18, -19, -22, -24, -25, -38, -47, -48, -50 and -62. Restate every S-item that edits a shared
  file to that file as those units left it, by path and symbol; a reader of `reuse_lookup.py` or of its agent
  that a landed unit added since rev-5 joins the rewrite S-items, and one a landed unit already removed leaves
  them. TOOL-dLinkedLibrary-2 (rev-5, DEFERRED, aligned 2026-12-08) builds the replacement this unit retires into:
  read its spec and consume its names as it mints them. Every leg the Files touched paths trip (`check-spec-tokens.py
  --legs-for`) is re-derived at the head; a self-test leg a landed unit added beside them (TOOL-dLinkedLibrary-9's
  `record origin` legs, TOOL-dLinkedLibrary-47's `adopt program selftest`, TOOL-dLinkedLibrary-10's `retrofit
  progress selftest`) is named where a path trips its guard. Settle this spec's open F4 and F5 under the delegated
  mandate.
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
- List the items and this brief in the section 9 rev-6 line.

### Acceptance

- Unit 3 is at rev-6; its section 9 rev-6 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-3` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 3, save an Edges mirror the re-alignment moves, named in the return.
