**Serves:** journal TOOL-dLinkedLibrary-14
**Caused-by:** TOOL-dLinkedLibrary-14

# Alignment brief — TOOL-dLinkedLibrary-14, revised to rev-5 against the units landed since its rev-4

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-14.md` (rev-4) to rev-5 so its build pass
can build it as written against the tree at the run branch's head. Since its rev-4, `TOOL-dLinkedLibrary-2`,
`TOOL-dLinkedLibrary-4`, `TOOL-dLinkedLibrary-11` and `TOOL-dLinkedLibrary-17` closed, and `TOOL-dLinkedLibrary-21`
(rev-5, building now) fixed the record state this unit reads. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — unit 21's contract.** `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md` (rev-5)
  S5 appends `none:<ext>` entries to the header's `languages` cell, read back as `code_meta`'s `languages`; there is no
  separate per-language extractor key. Restate this unit's Edges bullet, its S6 and every criterion that reads that
  state to the `none:<ext>` spelling, and cite unit 21's S5 rather than restating its mechanism.
- **R2 — the record as landed.** Re-read `tools/playbook/code_record.py#CodeRecord`, `#parse_code_record`,
  `#derive_code_record` and the `degraded` path, and restate every precondition that reads a row shape, a header
  cell or a function name to what exists, cited by full path and symbol.
- **R3 — positional cites.** Every bare `path:line` in the spec (`tools/drift-audit/drift_report.py`,
  `tools/codebase-map/map_lib.py`, `tools/branch-reconcile/branch_reconcile.py`, the research record, and any
  fixture or expected-output string such as the `a.py` line of section 4 "The lines") is re-spelled as a path with a symbol or a section, or
  blob-pinned; an expected output that must print a line spells it through a formatter. Spell a section sign before
  a digit by name.
- **R4 — the kit versions.** Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander, which mints at
  landing; drop each Files touched note that exists only to move one, and a path left with no other change.
- **R5 — the help page and usage rows.** `help/code.md` is new: a command it shows in a fence or code span needs a
  `[[usage]]` verb row in `tools/govkit/usage.toml` and one anchor with the fingerprint
  `py -3.15 tools/govkit/docs_leg.py --fingerprints` prints; anchor no `policy:` key or `script:` verb another page
  under `help/` already anchors (`tools/govkit/docs_leg.py#read_docs_state` refuses TWICE). Name `tools/govkit/usage.toml`
  in Files touched if a row is owed.
- **R6 — shared primitives.** `tools/lib/grep_words.py` and its `tools/lib/resolve-python.test.sh` row: re-read that
  suite's populations and say whether its scan picks the row up or the file needs editing. Check every Files touched
  path against the `watch:` list of `memory/guides/SESSION-KICKOFF.md`; a watched path owes that manifest's re-stamp,
  named in Files touched with nothing else.
- **R7 — generated outputs.** `memory/map/generated/symbols.json` is admitted to a pass undeclared: keep it out of
  Files touched, saying the pass runs its generator and stages what it rewrites. Declare no generated index together
  with its generator (`tools/unattended/unattended.sh#verb_dispatch`, check 49).
- Re-verify every other claim the spec makes about current code at the run branch's head and cite it as `path#symbol`;
  a claim that no longer holds is an R item of its own, named in the revision line. Re-derive the section 7 leg line
  from the paths left. Name each hand-off change to the units its Edges block lists in that line.
- List the items and this brief in the section 9 rev-5 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, and cite every `file#symbol` by its full tracked path.

### Acceptance

- Unit 14 is at rev-5 with every item folded; its section 9 rev-5 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-14` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 14.
