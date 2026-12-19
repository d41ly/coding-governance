**Serves:** journal TOOL-dLinkedLibrary-11
**Caused-by:** TOOL-dLinkedLibrary-11

# Divergence brief — TOOL-dLinkedLibrary-11, revised to rev-5 after its builder handed the spec back

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md` (rev-4) to rev-5 so its build pass
can build it as written at the run branch's head. Its builder (run `wf_83275f5f-b0a`) returned a divergence at
`c125e99c2` and wrote nothing; the three items below are what it found. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), recorded as a section 8
item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.

### Items

- **D1 — AC3's `read` verb.** `tools/memory-tree/legacy_ledger.py` carries the canonical's `seed` verb alone, and any
  other verb prints its usage and exits 2 (its module docstring, and `python tools/memory-tree/legacy_ledger.py read
  drift-pins`). The `read`, `compare` and `carry` verbs live in `tools/lib/legacy_ledger.py#main`
  (`tools/lib/legacy_ledger.py#cmd_read`), where `python tools/lib/legacy_ledger.py read drift-pins` exits 0. Restate
  AC3's observation to a verb the tree has; giving the kit copy a `read` verb is outside this unit (section 3, the
  factory's CLI is TOOL-dWitnessedBar-13's and -15's).
- **D2 — `legacy_ledger.py carry`.** S4 and S8 name `legacy_ledger.py carry <population>` with no path, and S8 hands it to
  an adopter through `help/annotations.md`. The verb is `tools/lib/legacy_ledger.py#cmd_carry`, and the kit copy's
  docstring says gov's lib dir ships nothing, so an adopter's install has no carry verb. Say which copy and path each
  sentence means, and what an adopter runs after a rename, or say that the page names gov's own verb only.
- **D3 — section 2, stale since unit 44's merge.** `TOOL-dLinkedLibrary-44` is CLOSED at `fbd9c860f`, merged at
  `f61d22393`: `tools/memory-tree/annotations.py#scan_comment_lines` is landed and `check_resolve` calls it, so restate
  it as a landed precondition. `tools/memory-tree/annotations.py#read_scan` takes `paths=None` as well; restate its
  row of the landed-shape table.
- The builder found every other claim it probed true at `c125e99c2`; re-verify only what these items move. It also
  noted that `shrink_only_lists_not_shrinking`, report-only with tolerance 0, can carry the re-pointed drift self-test
  arm of S6; adopt it if it holds.
- List the items and this brief in the section 9 rev-5 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.

### Acceptance

- Unit 11 is at rev-5 with every item folded; its section 9 rev-5 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-11` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs again after this.
- Any spec but unit 11.
