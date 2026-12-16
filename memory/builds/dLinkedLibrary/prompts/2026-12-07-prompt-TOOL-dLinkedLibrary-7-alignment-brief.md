**Serves:** journal TOOL-dLinkedLibrary-7
**Caused-by:** TOOL-dLinkedLibrary-7

# Alignment brief — TOOL-dLinkedLibrary-7, revised to rev-5 against the units its leg runs, now landed

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-7.md` (rev-4) to rev-5 so its build pass
can build it as written against the tree at the run branch's head. Every unit whose arm its leg runs is now CLOSED:
`TOOL-dLinkedLibrary-4`, `TOOL-dLinkedLibrary-11` (merged at `de531c465`, its red fix at `4dbe6079b`),
`TOOL-dLinkedLibrary-12`, `TOOL-dLinkedLibrary-17` and `TOOL-dLinkedLibrary-44`. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — the arms as landed.** Re-read `tools/memory-tree/annotations.py#ARMS` and each arm it holds by symbol
  (`check_marker_words`, `check_grammar`, `check_resolve`, `check_feature_anchors`, `check_note_spans`,
  `check_block_budget`), `scan_annotations`, `main`'s verbs and flags (`check --only`, `--base`, `--measure`,
  `--selftest`, `--fixture --plant`), and the generated `memory/map/generated/annotations.json`. Restate every
  precondition and design claim that reads a signature, a return shape, an arm key or a verb to what landed, and cite
  each by full path and symbol.
- **R2 — unit 11's populations.** The two `[[ledger]]` tables in `tools/memory-tree/kit.toml` (populations
  `annotation-resolve-legacy` and `untouched-long-blocks`) name `leg = "annotations"`; confirm S1's leg name matches
  them, and that the leg's run over the seeded homes is green at the head, or say what S1 must do where it is not.
  `help/annotations.md` now carries unit 11's budget section and its `legacy_ledger.py` usage anchors: restate S9 to
  extend that page as it stands, anchoring no key or verb another page under `help/` already anchors.
- **R3 — the leg factory and the manifest.** S1 renders `tools/gate-legs.json` through
  `python tools/run-gates/leg_factory.py new` and `--write`. Re-read the factory's flags and the manifest keys its gate
  grades at the head. `memory/guides/SESSION-KICKOFF.md` lists `tools/gate-legs.json` under `watch:`, so a commit
  changing that file is refused (`MANIFEST check 5`) until that manifest's `last-audit:` line is re-stamped: name that
  manifest in Files touched, its re-stamp and nothing else in it, as TOOL-dLinkedLibrary-1 (`97e6a26f2`) and
  TOOL-dLinkedLibrary-6 (`68bc8e3d5`) did. Check every other Files touched path against that `watch:` list the same way.
- **R4 — the hooks kit as landed.** Re-read `tools/hooks/scratch-guard.js` for `resolvePolicyHelper`,
  `buildCommandView`, `readTokenAt`, `buildComparablePath`, `buildNativePath` and its `module.exports`, and
  `tools/hooks/agent-cap.js#POLICY_HELPER`. Restate S3 and section 8 F5 to what exists: an export it needs that the file
  does not have is a change this unit makes, named in Files touched.
- **R5 — positional cites.** Section 1 and section 2 cite records and code as bare `path:line` ranges
  (`tools/policy/policy-mirror.js@a338c19c:6`, `tools/policy/catalogue.toml@c2eb8bb2:1338` among them); re-spell each as a path with a
  symbol, a section or a heading, and so every other bare `path:line` in the spec, a fixture or expected-output string
  included. Spell a section sign before a digit by name.
- **R6 — generated outputs.** `memory/map/generated/symbols.json` and `memory/map/generated/annotations.json` are
  admitted to a pass undeclared: keep them out of Files touched, saying the pass runs their generators and stages what
  they rewrite. Declare no generated index together with its generator (`tools/unattended/unattended.sh#verb_dispatch`,
  check 49).
- **R7 — the kit versions.** Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander, which mints at
  landing; drop any Files touched note that exists only to move one.
- Re-verify every other claim the spec makes about current code at the run branch's head and cite it as `path#symbol`;
  a claim that no longer holds is an R item of its own, named in the revision line. Re-derive the section 7 leg line
  from the paths left. Name each hand-off change to the units its Edges block lists in that line.
- List the items and this brief in the section 9 rev-5 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, and cite every `file#symbol` by its full tracked path.

### Acceptance

- Unit 7 is at rev-5 with every item folded; its section 9 rev-5 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-7` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 7.
