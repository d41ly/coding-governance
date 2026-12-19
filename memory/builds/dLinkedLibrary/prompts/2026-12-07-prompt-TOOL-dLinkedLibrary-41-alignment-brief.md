**Serves:** journal TOOL-dLinkedLibrary-41
**Caused-by:** TOOL-dLinkedLibrary-41

# Alignment brief — TOOL-dLinkedLibrary-41, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-41.md` (rev-1) to rev-2 so its build pass
can build it as written against the tree at the run branch's head, `TOOL-dLinkedLibrary-17` and `TOOL-dLinkedLibrary-18`
CLOSED. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as a
section 8 item RESOLVED (agent) with its options line. The status stays `DEFERRED`.

### Items

- **R1 — unit 17 landed the span arm.** `TOOL-dLinkedLibrary-17` is CLOSED at `cc1c23b17` (merged `6eceed2a8`): find
  `check_note_spans`, `derive_note_span` and `SPAN_FAMILY` in `tools/memory-tree/annotations.py` by symbol, and read
  which depth it refuses as `nested` and which leads it passes `tree_lib.scan_family`. For each of S2 and S3, say
  whether the landed arm already holds it; a scope item the tree already holds is dropped, its criterion with it, and
  named in the revision line.
- **R2 — unit 18's factory.** `TOOL-dLinkedLibrary-18` is CLOSED: re-read its family walk by symbol in its landed file
  (its depth origin and name grammar) and whether `tools/memory-tree/marker-contract.test.sh` already pins a
  top-level pair at depth 1. If S1 is already pinned, drop it as R1 says.
- **R3 — what is left.** If nothing is left to build, keep the spec DEFERRED and open a section 8 fork whose
  recommendation is to retire the unit through `--rescope --act retire`, with its options line; the main loop acts on
  it. Otherwise restate sections 2, 3, 4's Files touched, 6 and 7's `New arm:` line to what is left.
- Leave every `KIT_*_VERSION` constant and `gov:kit` marker to the lander. Re-verify every other claim the spec makes
  about current code at the run branch's head and cite it as `path#symbol`; a claim that no longer holds is an R item
  of its own, named in the revision line. Name each hand-off change to the units its Edges block lists in that line.
- List the items and this brief in the section 9 rev-2 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path. No bare `path:line` anywhere, a fixture or expected-output string included.

### Acceptance

- Unit 41 is at rev-2 with every item folded; its section 9 rev-2 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-41` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 41.
