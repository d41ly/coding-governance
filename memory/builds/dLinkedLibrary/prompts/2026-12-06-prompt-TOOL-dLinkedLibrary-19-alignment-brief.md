**Serves:** journal TOOL-dLinkedLibrary-19
**Caused-by:** TOOL-dLinkedLibrary-19

# Revision brief — TOOL-dLinkedLibrary-19, aligned with the tree before its build pass

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md` (rev-6) to rev-7 so its
build pass can build it as written against the tree at `c2e7969f7`. Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it as
an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.

### Items

- **R1 — live `propose` refuses, so S6's migration cannot file a proposal.** At `c2e7969f7`,
  `python tools/memory-tree/reuse_entries.py propose --feature roles --name roles-1 --text "MUST reuse x" --need y
  --anchor "gov:feature roles" --build dLinkedLibrary --unit TOOL-dLinkedLibrary-19` prints
  `reuse-entry: refused · the instruction layer lists no reuse part yet: TOOL-dLinkedLibrary-1's ask F1 to
  dOrderedCharter, instructions_edit.py add --manifest <part>, has not landed · nothing written` and writes
  nothing. TOOL-dLinkedLibrary-1's spec states this refusal (its S3 and its external hands-off). S3 and S6 say
  nothing of it: built as written, S6's `apply` either aborts on the first seam or moves the prose and loses the
  seams, and AC7 cannot tell which. Decide what `apply` does with a refused `propose` (for instance: move the
  prose, list each refused seam under `not proposed` with the refusal, so a later `apply` files only those), and
  make S3, S5's fixture cases, S6 and AC4/AC7 observe it. Name what is left for after dOrderedCharter lands the
  ask, and where that is recorded.
- **R2 — stale line cites.** S4's Readers list and S6 cite `map_lib.py`, `test_codebase_map.py`, its template,
  `gen_map.py`, the kit README and `replay-phrases.py` by line numbers that have drifted: at `c2e7969f7`
  `tools/codebase-map/map_lib.py#REQUIRED_HEADINGS` no longer sits where S4 says. Re-verify each reader at that
  commit and cite it as `path#symbol`, or blob-pinned where no symbol fits.
- **R3 — the population.** At `c2e7969f7` `memory/map/features/` holds 34 dossiers (DERIVED). AC3 and AC7 are
  already DERIVED at observation; keep them so, and state the live count in §4 Evidence beside the pinned
  `82a392696` one.
- List the items and this brief in the §9 rev-7 line. Write no numeric fact without an id, a path#symbol, PINNED
  or DERIVED on its line. Leave every interface the Edges block hands to units 20, 4, 38, 39, 50, 52 and 74 as it
  stands unless R1 forces a change, and name any such change in §9.

### Acceptance

- Unit 19 is at rev-7 with R1 to R3 folded; its §9 line names this brief.
- `python tools/check-spec-tokens.py` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-19` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly,
outside any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 19.
