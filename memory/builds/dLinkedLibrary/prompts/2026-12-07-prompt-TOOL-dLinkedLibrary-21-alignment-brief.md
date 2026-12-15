**Serves:** journal TOOL-dLinkedLibrary-21
**Caused-by:** TOOL-dLinkedLibrary-21

# Alignment brief — TOOL-dLinkedLibrary-21, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-21.md` (rev-3) to rev-4 so its build pass
can build it as written against the tree at the run branch's head, `TOOL-dLinkedLibrary-4` CLOSED and
`TOOL-dLinkedLibrary-17` building now. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — section 8 F3 is resolved (a) and the body still builds (c).** The fork sweep of 2026-12-04 picked (a): re-scope
  to what the landed ctags arm of TOOL-dTotalRecall-8 lacks, each a change to `read_code_config`, `read_ctags_defs` or
  `derive_language` (find each by symbol; name its file by its full tracked path), with no `code_ctags.py` module.
  Rewrite section 2's S items, section 3, section 4's Files touched, section 6's criteria and section 7's `New arm:`
  lines to that scope: the Universal Ctags check, `--options=NONE` with `CTAGS` and `ETAGS` stripped, overload
  suffixes, re-anchoring call sites under `ctags`, the per-language `none` entry TOOL-dLinkedLibrary-14 reads, S3's
  empty-hash rule and AC3's empty-hash half restated to the landed one-line row, and S8's help page.
- **R2 — F1's premise.** F1 resolved (b), a `code_ctags.py` module of its own; F3 (a) voids that premise. Re-resolve
  F1 with its options line, or mark it superseded by F3 (a), and keep F2 unless the landed arm's
  `CTAGS_FUNCTIONS` and `CTAGS_CLASSES` void it.
- **R3 — the kit version.** Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander, which mints at
  landing; drop a Files touched row that exists only to move one.
- Re-verify every other claim the spec makes about current code at the run branch's head and cite it as
  `path#symbol`; a claim that no longer holds is an R item of its own, named in the revision line. Name each hand-off
  change to the units its Edges block lists, TOOL-dLinkedLibrary-14 first, in that line.
- List the items and this brief in the section 9 rev-4 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path. No bare `path:line` anywhere, a fixture or expected-output string included.

### Acceptance

- Unit 21 is at rev-4 with every item folded; its section 9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-21` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 21.
