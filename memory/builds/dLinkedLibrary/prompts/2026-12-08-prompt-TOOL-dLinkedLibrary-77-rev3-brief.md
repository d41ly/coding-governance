**Serves:** journal TOOL-dLinkedLibrary-77
**Caused-by:** TOOL-dLinkedLibrary-77

# Revision brief — TOOL-dLinkedLibrary-77, rev-3 against the reader as it landed

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-77.md` (rev-2) to rev-3 at the run branch's head `5be88fb48`, so its build pass can build it as written. Rev-2 was written on 2026-10-27 against rev-2 texts of TOOL-dLinkedLibrary-73 that no longer describe the code: four units have since landed on its one File touched, `tools/memory-tree/adopt_program.py`. The status stays `DEFERRED`.

### Items

- **A1 — what landed.** TOOL-dLinkedLibrary-71 (`a1722d0d2`), -72 (`b485c5a2a`) and -73 (`3d46d5f91`) are merged at the head; TOOL-dLinkedLibrary-76's pass commit `200fe564a` is built and merges next, so read its `read_ci_jobs` too (`git show 200fe564a:tools/memory-tree/adopt_program.py`): it lifts 71's per-line indirection test into a nested `read_opaque_step` and adds a file-wide `default:` test. 73 landed as plants only (`FX_CI_TREE`'s `blank-script`, `item-script` and `blank-run` jobs, `FX_CI_STATES`' `TOOL-dLinkedLibrary-73 AC1` and `AC2`); the block reader is TOOL-dLinkedLibrary-8's nested `read_block` of `tools/memory-tree/adopt_program.py#read_ci_jobs`. Restate every precondition, S-item and criterion that cites "73 S1" or "73 S2" against the code that exists, by `path#symbol`.
- **A2 — is the gap still open.** `read_block` does not parse a block-scalar header: it reads every line after the head until the first non-blank, non-comment line indented no deeper than the head, whatever the key line ends in. Probe `read_ci_jobs` in process over S4's four texts (`script: | # release`, `script: &rel |`, `run: !!str |2-`, `- &up |- # upload`, each holding a publish) at the head and at `200fe564a` before you write: if each already refuses, S1 to S3 state a reader that is not there, and the unit is the plants alone (S4, AC1, AC2 as regression pins) or nothing. Record the probe's rows as DERIVED.
- Settle any choice the re-reading opens as a new fork under the delegated mandate, including retiring the unit if every S-item is already held: say so in section 1 and section 9 and leave the retirement to the main loop, which runs `--rescope`.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List A1, A2 and this brief in the section 9 rev-3 line, with any Edges mirror moved. TOOL-dLinkedLibrary-78 is revised beside you; name none of its symbols as yours.

### Acceptance

- Unit 77 is at rev-3; its section 9 rev-3 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-77` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this.
- Any spec but unit 77, save an Edges mirror the revision moves, named in the return. TOOL-dLinkedLibrary-78 is revised in parallel: do not write its spec.
