**Serves:** journal TOOL-dLinkedLibrary-19
**Caused-by:** TOOL-dLinkedLibrary-19

# Revision brief — TOOL-dLinkedLibrary-19, after its pass diverged

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-19.md` (rev-7) to rev-8 so its
pass can build as written against the 34 dossiers under `memory/map/features/` at `792fb8118` (DERIVED: `git
ls-files memory/map/features/ | grep -c "\.md$"`). Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18) and record it as
an §8 item RESOLVED (agent) with its options line. The status stays `INPROGRESS`.

### Items

The diverged pass measured the real dossiers with a probe and wrote nothing. Re-measure each claim at
`792fb8118` before writing it.

- **R1 — what a seam is.** S3 reads "each `seam:` line" and §10 sends it through
  `tools/codebase-map/map_lib.py#parse_affordance`, which reads only the leading run of consecutive `seam:` lines
  and stops at the first other line. Real seams wrap over two to four lines, so that parser yields 36 seams over
  the 34 dossiers (PINNED, the pass's probe at `792fb8118`), while §4 Migration and §5 pin 87 `seam:` lines.
  Define a seam as the paragraph from one `seam:` line to the next `seam:` line or blank line, read over the whole
  affordance section; say how the wrapped lines join into the seam text that `--text`, the `<phrase>` cut and the
  `tools/playbook/instruction_units.py#BUDGET_BYTES` budget read; and re-point §10's seam reader.
- **R2 — the block the dossier keeps.** S3's kept "block" and the block S4's `scan_prose_offenders` exempts are
  not defined, and two dossiers hold non-seam prose inside `## Reuse affordance`: agent-cap and build-method
  (PINNED, the pass's probe). Define the kept block, say where a non-seam paragraph inside the affordance section
  goes, and make S4 exempt exactly what S3 keeps.
- **R3 — prose before the first section.** 13 dossiers hold prose between the TOML fence and their first `## `
  heading (PINNED, the pass's probe; roles, playbook and unattended-mandate the largest). S3 routes it nowhere and
  §4 Destinations has no row for it, so S4 flags it and AC7 reds after S6. Route it, for example into the moved
  record ahead of the sections, byte for byte, and add its Destinations row.
- **R4 — AC3's member count.** `tools/memory-tree/reuse_entries.py` holds the fixture anchor `gov:feature
  feature.uploader` in its source, and the landed `tools/playbook/record_extract.py#extract_feature` already
  extracts it, so the `feature` namespace holds one member more than the dossier count. Make AC3 count members
  derived from dossier headers, or name the extra anchor, and keep the figure DERIVED.
- **R5 — two smaller defects.** AC2 runs `python record_extract.py`, which has no CLI or fixture mode and which
  no scope item gives one: state AC2's observation as a probe calling `extract_feature`, or add the mode to scope
  and Files touched. `read_feature_nodes(root)` cannot call `load_map_tree` or `parse_dossier` without the
  project's inventory ids, which only `tools/codebase-map/map_extractors.py` supplies: give S1 the signature
  that takes them, or say where they come from.
- **R6 — what the pass verified stands.** `REQUIRED_HEADINGS` readers, the two test functions, the blob-pinned
  lines of `replay-phrases.py`, the kit README and `memory/map/README.md`, `ASK_F1`, `derive_part_name`,
  `run_propose`, `read_ask_refusal`, the valued `--feature`, the 600-byte budget and the absence of relative
  links all held. Change nothing outside R1 to R5.
- Name each hand-off change to units 38, 39, 50 and 52 that R1 to R3 force, in the rev-8 line.
- List R1 to R5 and this brief in the §9 rev-8 line. Write no numeric fact without an id, a path#symbol, PINNED or
  DERIVED on its line, and cite every `file#symbol` by its full tracked path.

### Acceptance

- Unit 19 is at rev-8 with R1 to R5 folded; its §9 line names this brief.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-19` admits it.

### Gates

Run no gate leg, no suite and no bar. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly,
outside any code span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. The builder runs after this.
- Any spec but unit 19.
