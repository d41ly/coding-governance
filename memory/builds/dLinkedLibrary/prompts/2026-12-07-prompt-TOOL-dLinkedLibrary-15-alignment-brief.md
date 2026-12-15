**Serves:** journal TOOL-dLinkedLibrary-15
**Caused-by:** TOOL-dLinkedLibrary-15

# Alignment brief — TOOL-dLinkedLibrary-15, revised to rev-4 against the units landed since its rev-3

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-15.md` (rev-3) to rev-4 so its build pass
can build it as written against the tree at the run branch's head. Since its rev-3, `TOOL-dLinkedLibrary-4`,
`TOOL-dLinkedLibrary-11` and `TOOL-dLinkedLibrary-17` closed, `TOOL-dLinkedLibrary-21` (rev-5, building now) added
`#<n>` overload keys to `code_row`, and `TOOL-dLinkedLibrary-14` (being aligned beside this) owns the `gov_code.py`
this unit's S8 extends. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — the record and its keys.** Re-read `tools/playbook/code_record.py#CodeRecord` and the hash cell of
  `code_row`; `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md` (rev-5) S3 makes a ctags
  overload a key of its own, `<path>::<name>#<n>`. Restate every claim that keys a purpose by a definition key to hold
  for such a key, citing unit 21's S3 rather than restating it.
- **R2 — `gov_code.py` and the cross-kit read.** `tools/memory-tree/gov_code.py` does not exist until
  `TOOL-dLinkedLibrary-14` builds; S8's extension is stated against unit 14's spec (cite its section by name), and
  F4's pick is checked against how unit 14 reads the record. Re-read `tools/memory-tree/tree_lib.py#read_policy_value`,
  `tools/memory-tree/annotations.py#parse_note_line` (or wherever `parse_note_line` now lives, found by grep) and
  `tools/memory-tree/record_kinds.py`, and restate each precondition to what exists, cited by full path and symbol.
- **R3 — positional cites.** Every bare `path:line` in the spec (the night-pass record included, and any fixture or
  expected-output string) is re-spelled as a path with a symbol or a section, or
  blob-pinned; an expected output that must print a line spells it through a formatter. Spell a section sign before
  a digit by name.
- **R4 — the kit versions.** Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander, which mints at
  landing; drop each Files touched note that exists only to move one, and a path left with no other change.
- **R5 — the help page and usage rows.** `help/code.md` is `TOOL-dLinkedLibrary-14`'s new page, which this unit extends: a command it shows in a fence or code span needs a
  `[[usage]]` verb row in `tools/govkit/usage.toml` and one anchor with the fingerprint
  `py -3.15 tools/govkit/docs_leg.py --fingerprints` prints; anchor no `policy:` key or `script:` verb another page
  under `help/` already anchors (`tools/govkit/docs_leg.py#read_docs_state` refuses TWICE). Name `tools/govkit/usage.toml`
  in Files touched if a row is owed.
- **R6 — registries and policy.** Re-read the `[[ledger]]` and `[[generated]]` tables of `tools/memory-tree/kit.toml`
  as unit 11 left them, `.memory-tree.conf`'s `PROJECT_REGISTRY_EXTRA`, and the `memory.code-enrich` row of
  `tools/policy/catalogue.toml`; `.governance/policy.json` is a generated render, so say how the pass regenerates it
  rather than declaring its generator beside it. Check every Files touched
  path against the `watch:` list of `memory/guides/SESSION-KICKOFF.md`; a watched path owes that manifest's re-stamp,
  named in Files touched with nothing else.
- **R7 — generated outputs.** `memory/map/generated/symbols.json` is admitted to a pass undeclared: keep it out of
  Files touched, saying the pass runs its generator and stages what it rewrites. Declare no generated index together
  with its generator (`tools/unattended/unattended.sh#verb_dispatch`, check 49).
- Re-verify every other claim the spec makes about current code at the run branch's head and cite it as `path#symbol`;
  a claim that no longer holds is an R item of its own, named in the revision line. Re-derive the section 7 leg line
  from the paths left. Name each hand-off change to the units its Edges block lists in that line.
- List the items and this brief in the section 9 rev-4 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, and cite every `file#symbol` by its full tracked path.

### Acceptance

- Unit 15 is at rev-4 with every item folded; its section 9 rev-4 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-15` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 15.
