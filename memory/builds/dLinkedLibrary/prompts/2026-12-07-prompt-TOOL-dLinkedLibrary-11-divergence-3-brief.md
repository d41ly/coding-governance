**Serves:** journal TOOL-dLinkedLibrary-11
**Caused-by:** TOOL-dLinkedLibrary-11

# Divergence brief — TOOL-dLinkedLibrary-11, revised to rev-7 after its third builder handed the spec back

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md` (rev-6) to rev-7 so its build pass
can build it as written at the run branch's head. Its third builder (run `wf_c1eeab85-dbc`) built S1 to S8 and the
nine S7 plants, then returned a divergence at `9e014c1b2` and committed nothing; the items below are what it found.
Settle any fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), recorded as a section 8
item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.

### Items

- **D5 — the seeded `annotation-resolve-legacy` home reds hygiene check 14.** The home S3 and S5 put at
  `memory/project/annotation-resolve-legacy.txt` keys its rows by (path, ref), each ref a dangling id. Check 14 of
  `tools/memory-tree/corpus_ids.py` (orphan ids, the `memory hygiene` leg) reads `memory/project/` as present-tense
  corpus (the `_present` list in `tools/memory-tree/corpus_ids.py`), so the tracked home itself cites ids no record
  defines. The builder measured `python tools/memory-tree/corpus_ids.py --report` at `orphan ids : 2` with the seeded
  homes staged and `orphan ids : 0` without them, the two ids `TOOL-dUnstalledConvoy-21` and
  `TOOL-dUnstalledConvoy-22` (DERIVED at `9e014c1b2`). The waiver home `memory/project/id-orphan-waiver.txt` arms the
  check by being present but reads `# unarmed · dead probe` with no row, so each id reds. A second symptom:
  `python tools/memory-tree/gen_build_index.py --write` counts the home's citation as an id of another build and
  rewrites the derived `ids:` line of `memory/builds/dUnstalledConvoy/README.md`. Its builder offered (a) re-seed
  `id-orphan-waiver` at the pass so the cited ids are waived, `memory/project/id-orphan-waiver.txt` joining Files
  touched with a line on `ratchet (never gains)`; (b) take a registered ledger home out of check 14's present-tense
  citations in `tools/memory-tree/corpus_ids.py` and out of the `ids:` derivation of
  `tools/memory-tree/gen_build_index.py`, both joining Files touched with a `New arm:` line; or (c) another shape,
  settled as a section 8 fork. Settle it, naming every path the pick adds to Files touched, and whether the generated
  `memory/builds/dUnstalledConvoy/README.md` is rewritten or must not be.
- **D6 — the pass's own edits touch two long comment blocks S1 grades.** At a tip carrying the pass, `check --only
  budget` reds two touched blocks over `BLOCK_MAX_LINES`: the module docstring of `tools/memory-tree/annotations.py`,
  which S6's verb deletion edits, and the comment block beside the deleted section of
  `tools/drift-audit/drift_report.py`. Say what the pass does with them (shorten each to the cap, or another rule the
  spec states), so the arm is green at the pass tip once TOOL-dLinkedLibrary-7's `annotations` leg runs it.
- The builder found every other claim it probed true at `9e014c1b2`, and kept its built work as a patch,
  `C:/Temp/claude/s/585128233364/scratchpad/TOOL-dLinkedLibrary-11-pass3/tracked.patch`; the next pass applies it.
  Its silent-spec calls, which the spec may adopt: a population no `[[ledger]]` table registers is graded as before
  and holds no row; the seed-command line prints only where an absent or unarmed home leaves a finding; `run_plant`
  gained a `carry` arm and a None-deletes rule for `then` files, for `legacy-renamed`. Re-verify only what these items
  move.
- List the items and this brief in the section 9 rev-7 line. Write no numeric fact without an id, a path#symbol,
  PINNED or DERIVED on its line, spell a section sign before a digit by name, and cite every `file#symbol` by its
  full tracked path.

### Acceptance

- Unit 11 is at rev-7 with both items folded; its section 9 rev-7 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-11` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside
any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs again after this.
- Any spec but unit 11.
