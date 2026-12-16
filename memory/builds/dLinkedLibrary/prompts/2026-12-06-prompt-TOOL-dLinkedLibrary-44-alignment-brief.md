**Serves:** journal TOOL-dLinkedLibrary-44
**Caused-by:** TOOL-dLinkedLibrary-44

# Alignment brief — TOOL-dLinkedLibrary-44, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-44.md` (rev-1) to rev-2 so its build pass
can build it as written against the tree at `88e32930e` and against TOOL-dLinkedLibrary-4 at rev-7, which builds now.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as an
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — its producer moved after rev-1.** TOOL-dLinkedLibrary-4 is at rev-7. Re-verify by symbol every name this
  spec takes from it: `check_resolve(root, conf)` (its S7, whose `every-comment-ref` population is the comment lines
  of the files S3 scans), `scan_annotations` and its `gov:` narrowing (S3), `extract_comment_spans` and
  `resolve_lex_profile` (S4), and the summary and `unarmed` contract of its S9, which exits 0. A claim that
  diverges is an R item of its own.
- **R2 — positional cites.** Section 4 cites code as a bare `path:line` (2 hits DERIVED by
  `grep -c -E '[.](py|sh|js|toml|md):[0-9]'` on the spec at `88e32930e`); re-cite each as `path#symbol`, or
  blob-pinned where no symbol fits, and re-read the figure each cites.
- **R3 — the section 8 fork F1.** Keep its resolution unless R1 voids its premise.
- Re-verify every other claim the spec makes about current code at `88e32930e` and cite it as `path#symbol`; a
  claim that no longer holds is an R item of its own, named in the revision line. Name each hand-off change to the
  units its Edges block lists, in that line.
- List the items and this brief in the section 9 rev-2 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.

### Acceptance

- Unit 44 is at rev-2 with every item folded; its section 9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names, a name TOOL-dLinkedLibrary-4 rev-7
  mints excepted where the spec says it is unit 4's.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-44` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 44.
