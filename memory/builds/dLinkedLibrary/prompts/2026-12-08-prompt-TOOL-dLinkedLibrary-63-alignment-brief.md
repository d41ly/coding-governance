**Serves:** journal TOOL-dLinkedLibrary-63
**Caused-by:** TOOL-dLinkedLibrary-63

# Alignment brief — TOOL-dLinkedLibrary-63, re-aligned to the run branch's head ahead of its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Re-align `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-63.md` (rev-2, base `5fede642`) to the run branch's head `3998d5c99`, so its build pass can build it as written. Since
its base, the units of this build that closed have rewritten files its Files touched names; `git log 5fede642..3998d5c99` over
those paths derives which. TOOL-dLinkedLibrary-51, which this unit follows in build order, closed at `3998d5c99`. The status
stays `DEFERRED`.

### Items

- **R1 — the preconditions.** Re-verify every precondition of section 2 and every claim about current code at the
  head, each by full path and symbol. A precondition that no longer holds is an R item of its own, named in the
  revision line; one that is not built at the head is a divergence, named.
- **R2 — the shared files.** Re-read each Files touched path at the head and restate every S-item that edits one to
  the file as it now stands: a check number, a record kind, a leg, an item step or a catalogue row another unit took
  is re-derived, never reused.
- **R3 — unit 51's surface.** The spec widens TOOL-dLinkedLibrary-51, CLOSED at `3998d5c99`: `tools/memory-tree/adopt_program.py#derive_ci_line`, `tools/memory-tree/adopt_program.py#read_ci_grant`, the nested `read_job_refusal` of `tools/memory-tree/adopt_program.py#read_ci_jobs`, `tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`, the `ci-census` plant (`FX_CI_TREE`, `FX_CI_STATES`, `check_ci_census_plant`) and the `ci-job` row of `help/adopt.md`. Restate every S-item to those as unit 51 landed them, by path and symbol; a rule unit 51 already built is a divergence, named, and its acceptance criterion becomes a staged regression check.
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

- Unit 63 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-63` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 63, save an Edges mirror the re-alignment moves, named in the return.
