**Serves:** journal TOOL-dLinkedLibrary-76
**Caused-by:** TOOL-dLinkedLibrary-76

# Alignment brief — TOOL-dLinkedLibrary-76, re-aligned to the run branch's head ahead of its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Re-align `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-76.md` (rev-2, base `5fede642`) to the run branch's head `ec09996f4`, so its build pass can build it as written. Since
its base, the units of this build that closed have rewritten files its Files touched names; `git log 5fede642..ec09996f4` over
those paths derives which. TOOL-dLinkedLibrary-63, which widened the same census, closed at `014f91342`. The status stays `DEFERRED`.

### Items

- **R1 — the preconditions.** Re-verify every precondition of section 2 and every claim about current code at the
  head, each by full path and symbol. A precondition that no longer holds is an R item of its own, named in the
  revision line; one that is not built at the head is a divergence, named.
- **R2 — the shared files.** Re-read each Files touched path at the head and restate every S-item that edits one to
  the file as it now stands: a check number, a record kind, a leg, an item step or a catalogue row another unit took
  is re-derived, never reused.
- **R3 — the CI census as landed and as its siblings will leave it.** The spec widens the CI census as
  TOOL-dLinkedLibrary-51 (CLOSED at `3998d5c99`) and TOOL-dLinkedLibrary-63 (CLOSED at `014f91342`) landed it:
  `tools/memory-tree/adopt_program.py#read_ci_jobs`, `tools/memory-tree/adopt_program.py#derive_ci_line`,
  `tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`, `tools/memory-tree/adopt_program.py#GITLAB_DEFAULT_KEYS`,
  `tools/memory-tree/adopt_program.py#CI_OPAQUE_KEYS`, the `ci-census` plant (`tools/memory-tree/adopt_program.py#FX_CI_TREE`,
  `tools/memory-tree/adopt_program.py#FX_CI_STATES`, `tools/memory-tree/adopt_program.py#FX_CI_DEFAULT`,
  `tools/memory-tree/adopt_program.py#check_ci_census_plant`) and the `ci-job` row of `help/adopt.md`. Restate every
  S-item to those as landed, by path and symbol; a rule unit 63 or 51 already built is a divergence, named, and its
  criterion becomes a staged regression check. TOOL-dLinkedLibrary-71 (rev-5), -72 and -73 (rev-3), aligned and
  DEFERRED, build before this unit over the same file: read their specs, and mint no constant, function, plant job,
  `FX_CI_STATES` key or help row any of them mints; where one of them already covers a rule this spec states (71 adds
  `extends` and `<<` to `CI_OPAQUE_KEYS["gitlab"]` and mints `derive_ci_file_refusal`), the overlap is a divergence,
  named, with this spec restated to consume theirs. The `ci-census` plant runs under TOOL-dLinkedLibrary-47's `adopt
  program selftest` leg, so a budget row in `tools/run-gates/selftest-budgets.txt` a new plant job moves is named
  in Files touched.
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

- Unit 76 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-76` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 76, save an Edges mirror the re-alignment moves, named in the return.
