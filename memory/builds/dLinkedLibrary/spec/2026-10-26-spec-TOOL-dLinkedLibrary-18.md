# TOOL-dLinkedLibrary-18 — the region-parser factory in `tools/lib`, and every region parser re-pointed to it

**Status:** CLOSED · rev-6 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 2 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0255@c0b78911 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-1 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-18-deviation-181.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-18-deviation-181.md) | deviation | — |
| [2026-12-04-build-TOOL-dLinkedLibrary-18-acceptance-ledger.md](../build/2026-12-04-build-TOOL-dLinkedLibrary-18-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-18-red-fix-1.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-18-red-fix-1.md) | red-fix | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-18-red-fix-2.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-18-red-fix-2.md) | red-fix | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-18-red-fix-3.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-18-red-fix-3.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-18-red-fix-34.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-18-red-fix-34.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-1-prompt-writer.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-1-prompt-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-2-spec-writer.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-2-spec-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-3-prompt-writer.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-3-prompt-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-4-spec-writer.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-4-spec-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-build-brief.md) | journal | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief.md) | journal | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-18-revision-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-revision-brief.md) | journal | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

Eighteen sites (PINNED at base `5fede642`) in eleven kits and three languages find a slice of text between two marker lines, and
they agree on no contract: `render_playbook.py` counts substrings, `check_roles.py` takes the first
`str.find`, govkit's selftest matches a substring anywhere in a line, and only the generator and the
unattended kit's awk readers hold column 0, one trailing CR and close-after-open (gap-mem-33, the
night pass's point 4). This unit lands one factory in `tools/lib` holding that contract, in Python,
shell and JavaScript, each copy-installed kit carrying it inline under a parity row, and re-points
every region parser the query of §4 returns to it, `check_roles.py`'s roles-catalogue region and
govkit selftest's hold-region scan among them beside the register's five.

## 2. Scope (IN)

- **S1** — The contract, shared interface I14 as §8 F1 settles it. A line IS a marker when, after one
  trailing CR is stripped, it equals the marker string exactly, the marker's own leading spaces
  included; a call that admits a label also takes the marker followed by one space and any text. A line
  that begins with the marker and is not one of those is MALFORMED and refused. A pair is exactly one
  open and one close, the close after the open; anything else is refused naming the marker and the rule.
  The case table of `tools/memory-tree/marker-contract.test.sh@70fd8369:198` to :207 is this contract,
  unchanged.
  Observed by AC1.
- **S2** — The Python factory, `tools/lib/region.py`, one block between `# >>> region_py -- canonical
  copy: region.py in the gov lib dir (byte-identical; gated)` and `# <<< region_py`: `RegionError`
  (a `ValueError`); `check_marker_line(line, mark, labelled=False)`; `scan_pair(lines, open_mark,
  close_mark, labelled=False)` returning the two indexes; `read_region(text, open_mark, close_mark,
  labelled=False)` returning the lines between; `set_region(text, open_mark, close_mark, body,
  labelled=False)` returning the text with `body` written between the markers and both markers kept byte for byte; `scan_regions(text,
  open_mark, close_mark, labelled=False)` returning every pair of a repeated, non-nested region in file
  order; and `scan_family(text, families)` returning every span of a marker FAMILY, a lead followed by
  a name `[A-Za-z0-9_.-]+` and an optional space-led tail, nesting by depth across every family given,
  refusing an orphan close, an unclosed open, a crossed pair and a close naming another name. Each
  name is one the lexicon accepts for its cell (§8 F6). Observed by AC1, AC2, AC3 and AC10.
- **S3** — The shell twin, `tools/lib/region.sh`: the block `region_sh` holding `region <file> <open>
  <close>` and `splice <file> <open> <close> <payload-file>`, each exit 3 on a malformed pair, the
  bodies of today's canonical (the `kickoff_region` block, `tools/unattended/check-unattended.sh@d72f2165:416`
  to :423) and of `splice` (`tools/unattended/unattended.sh#splice`); the block `gen_region_awk` holding the one-line
  assignment `GEN_REGION_AWK='…'`, the gen family's strip, its two marker patterns anchored at the end
  of the line (§8 F3); and, outside both blocks, `print_block <open> <close> <k> <file>`, the k-th
  labelled block printed whole, which only gov-internal suites source. `region` and `splice` keep their
  names, which every caller at §4's shell sites calls; the lexicon reads both as unruled verbs, so their
  new copies move `VERB_OFFENDER_PIN` in `.lexicon.conf`, re-measured with each arrival named (§8 F6).
  Observed by AC1, AC4, AC5 and AC10.
- **S4** — The JavaScript twin, `tools/lib/region.js`: the block `region_js` between `// >>> region_js`
  and `// <<< region_js` holding `readMarkerRegion(text, openMark, closeMark)`, the lines between or
  `{ error }` naming the rule broken, on S1's contract. Observed by AC1.
- **S5** — The parity rows. `PARITY_ROWS` in `tools/lib/resolve-python.test.sh@15057afb:461` to :517
  gains `region_py`, `region_sh`, `gen_region_awk` and `region_js` rows, each canonical in `tools/lib`;
  the `kickoff_region` row is retired in their favour, its two copies renamed `region_sh`. `blk`
  (`tools/lib/resolve-python.test.sh@15057afb:637`) and the copy discovery (:642) already read the `//`
  leader beside `#` (TOOL-dWitnessedBar-26 S4), so the `region_js` row is graded as a shell or Python
  one is with no edit to either. Observed by AC4.
  **Readers:** by name: `tools/lib/resolve-python.test.sh` (its `kickoff_region` row and the two
  comments naming it), `tools/unattended/check-unattended.sh` and `skills/session-kickoff/manifest-check.sh`
  (each its `# >>> kickoff_region` and `# <<< kickoff_region` lines) · by value:
  `tools/lib/resolve-python.test.sh`'s copy discovery (:642), which greps the stem to find the copies it
  grades; `tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE`, the install-site scan, which counts each
  stem's copies as fan-in.
- **S6** — The re-points, every site the query of §4 returns at the pass, the table of §4 "The
  population" being its reading at HEAD `fd5fefa1`. Each Python site inlines the `region_py` block once
  per kit module that reads a region and calls the factory; each keeps its own names and messages. The
  memory-tree kit carries the block once, in `tools/memory-tree/tree_lib.py`, in place of
  `tools/memory-tree/tree_lib.py#check_marker_line`, whose name and `(line, mark)` call the block's
  predicate keeps, so `gen_build_index.py` and `routed_commits.py` import it from `tree_lib` unedited.
  `tools/memory-tree/gen_build_index.py#apply_region` becomes a thin caller of `set_region`, imported
  from `tree_lib` beside it. `tools/memory-tree/gen_build_index.py#_marker_index` is not edited: it
  returns the first marker line or `None` through `check_marker_line`, and its callers' absence tests
  rely on that, which `scan_pair`, raising on an absent pair, cannot give (§8 F8). Each shell site carries the `region_sh` block in place of its own
  body, `unattended.sh`'s near-copy (`tools/unattended/unattended.sh#region`) among them; the unattended
  library carries `gen_region_awk`; `format-guard.js` carries `region_js` and adds `readMarkerRegion`
  to its `module.exports`, which S8 requires. Observed by AC6, AC7 and AC9.
- **S7** — The census, `python tools/lib/region.py --census`, the query of §4 run over the tracked tree:
  it prints each region-parsing site outside the factory and its inline blocks as `<path>:<line> —
  <why>`, then `region census — <n> site(s) outside the factory`, exit 1 when `n` is not `0`. Observed
  by AC8.
- **S8** — The conformance suite. `tools/memory-tree/marker-contract.test.sh` grades the factory's three
  twins on its contract-1 case table, adds the family cases of S2 (orphan close, unclosed open, crossed
  pair, a close naming another name, a nested pair) for `scan_family` and for `GEN_REGION_AWK`'s strip,
  and its header's "why a conformance test and not a shared function" paragraph is rewritten: the
  function is now shared, and the suite proves its three languages agree. It ships in the memory-tree
  kit and `tools/lib` ships to no adopter, so it grades the twins' kit copies and reads no file of
  `tools/lib` (§8 F10): the Python twin through the `region_py` block `tree_lib.py` carries; the shell
  twin and `GEN_REGION_AWK` through the unattended kit's copies, found by the inline `resolve_kit_dir`
  the suite already runs and covered by its loud SKIP where that kit is absent; and the JavaScript
  twin through `format-guard.js`'s exported `readMarkerRegion`, the hooks kit found by the same
  resolver, one `marker-contract: SKIP` line naming that arm where the hooks kit or `node` is absent.
  In gov the rows of S5 hold each copy byte-identical to its canonical, so the suite's verdict is the
  canonical's. Its `[CR tolerance @source]`
  arm, which greps `tree_lib.py` for the one-CR strip and asserts `gen_build_index`, `routed_commits`
  and `tree_lib` share one `check_marker_line`, reads the strip from the `region_py` block that
  `tree_lib.py` now carries. Observed by AC1, AC5 and AC9.

## 3. Non-goals (OUT)

- A marker FIND that reads no region: `REGION_MARKER_RE.search(v)` in
  `tools/playbook/render_playbook.py#read_charter_table` asks whether a value carries a marker, and
  `tools/govkit/matrix.py#main` (`tools/govkit/matrix.py@71f6de99:859`) asks whether a file carries one.
  Neither slices text, and the census of S7 does not count them.
- The install-site scan, `tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE`: it counts `>>> ` openers
  as installs and reads no region, and `tools/codebase-map/selftest.py#_test_install_sites` pins that
  an indented opener and an opener with no closer each count, verdicts a strict family reader inverts
  (§8 F7). The codebase-map kit owns it; the census's exclusion of its regex is `TOOL-dLinkedLibrary-43`'s
  rule for an opener read that lists or counts and slices nothing (its S2).
- The `gov:note`/`gov:end <tag>` span rule: TOOL-dLinkedLibrary-17 reads it from `scan_family` and
  `read_region`; this unit builds the verdicts, not that grammar.
- The legacy block's marker pair, `<!-- gov:legacy src=<path> -->`: TOOL-dLinkedLibrary-23 writes it
  through `set_region`.
- Changing what any region holds, or any marker's spelling. The govkit hold markers stay indented, read
  as indented markers (S1).
- `deviation_join.py`'s reader of `GEN_REGION_AWK` (`tools/memory-tree/deviation_join.py#read_gen_region_awk`): it
  reads the assignment from the unattended library as today, and that line is now the factory's copy.
- The kit version bumps. `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) says kit versions
  are minted at landing and a branch owes no bump; `tools/govkit/govkit.py#cmd_mint` writes them into
  the prepared merge, as commit `63f049dd6` did for another unit. This unit touches no
  `KIT_*_VERSION` constant and no `gov:kit` marker.
- The query's hits at HEAD outside §4's table: `TOOL-dLinkedLibrary-43` states the census predicate,
  writes its exclusions and re-points the parsers among them (its S2 to S4).

### Edges

- **hands-off** `TOOL-dLinkedLibrary-17` — `read_region`, with `scan_family`'s orphan, unclosed, crossed and mismatched verdicts, the contract its `gov:end <tag>` span refusals apply
- **hands-off** `TOOL-dLinkedLibrary-23` — `read_region` and `set_region`, the contract its legacy block is read and written through
- **hands-off** `TOOL-dLinkedLibrary-41` — `scan_family`, whose depth origin unit 41 pins with a family case (id 4)
- **hands-off** `TOOL-dLinkedLibrary-43` — `region.py --census` and `print_block`, whose predicate unit 43 states and whose population it completes, its arm gaining the whole-tree `0 site(s)` assertion (§8 F9); this unit's ledger answers AC8 citing it (id 20)
- **hands-off** `TOOL-dLinkedLibrary-45` — `scan_pair` and `set_region`, through which unit 45 re-points govkit's `find_block` (id 30)
- **hands-off** `TOOL-dLinkedLibrary-52` — `set_region`, which unit 52 makes refuse a body holding its own marker (id 78)
- **hands-off** `TOOL-dLinkedLibrary-54` — `region_sh`, the block unit 54 carries inline in `tools/check-microformats.sh` (id 3 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-56` — `print_block`, which unit 56 wraps in its own parity-gated block for `tools/run-gates/run-gates.test.sh` (id 17 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — `region_py` and the MALFORMED prefix test, which unit 64 applies to `find_block` and `set_region` (ids 32, 33 of the spec audit of units 37 to 53)

## 4. Design

### The population

The query is the two commands below, run over the tracked tree; a hit inside `tools/lib/region.*` or
inside a `region_py`, `region_sh`, `gen_region_awk` or `region_js` block is the factory, not a site.

```bash
# Python and JavaScript: a module-level marker constant, a string opening `<!--` or `#`, used as the
# argument of a string method (find, rfind, index, count, split, startswith, endswith, partition,
# indexOf) or as an operand of `in`, `not in` or `==` — read with `ast` for Python, a regex for JS.
git grep -nE "^[A-Z_]*(OPEN|CLOSE|BEGIN|END|MARK)[A-Z_]*(, [A-Z_]+)? *= *['\"](<!--|#)" -- 'tools/*' 'skills/*'
# Shell and awk: a marker test written `index(ln, o) == 1`, a `GEN_REGION_AWK=` assignment, and a
# `>>> ` opener read by a regex.
git grep -nE "index\(ln, ?[oc]\) ?== ?1|^GEN_REGION_AWK=|\^# >>> |\(\?:#\|//\) >>> " -- 'tools/*' 'skills/*'
```

Its reading at base `5fede642` was eighteen sites (PINNED). Re-read at HEAD `fd5fefa1`, each site
cited by symbol or by blob-pinned line and its contract verified there, the table is unchanged in its
sites but for the memory-tree row, whose predicate moved into `tree_lib.py`, and one sibling reader
of `roles_lib.py`'s that the query now returns. At HEAD the two commands return 34 files (DERIVED by
the two commands above; 20 at `5fede642`): the table's files among them, every other hit one §3
names as a find that slices no text or hands to `TOOL-dLinkedLibrary-43`. At rev-6 the install-site
scan leaves the table for §3 (§8 F7).

| Site | Contract today | Re-pointed to |
|---|---|---|
| `tools/memory-tree/tree_lib.py#check_marker_line`, shared by `tools/memory-tree/gen_build_index.py#apply_region`, `tools/memory-tree/gen_build_index.py#_marker_index` and `routed_commits.py` | column 0, one CR, one pair, order | the block's `check_marker_line`, `set_region`; `_marker_index` unedited (§8 F8) |
| `tools/playbook/render_playbook.py#build_region` | substring count, no order check | `scan_pair` and `set_region`; an absent pair still appends |
| `tools/playbook/render_playbook.py#run_charter_scope`, its `REGION_MARKER_RE.split` (`tools/playbook/render_playbook.py@f27046bb:4219`) | a regex split around the pair | `scan_pair`, the text outside it |
| `tools/playbook/render_playbook.py#check_one_line_regions` | `.strip()`, so indented; nesting refused | `scan_regions` |
| `tools/playbook/render_playbook.py#check_fences`, `tools/playbook/render_playbook.py#remove_fenced` | a regex over `kit:` and `when:`, whitespace tolerated, one stack | `scan_family` over both families |
| `tools/roles/check_roles.py@9559d38b:258` (`REGION_OPEN`), `tools/roles/check_roles.py#check_catalogue_region`, the write in `tools/roles/check_roles.py#check_roles` (:1006 to :1009) | first `str.find`, no doubled check | `read_region`, `set_region` |
| `tools/roles/roles_lib.py#parse_charter`, its `PLAYBOOK_OPEN` slice | `find` and a count of one, else the whole text | `scan_pair`; no pair keeps the whole text, a malformed pair is a `RolesError` |
| `tools/roles/roles_lib.py#parse_charter`, its `PRACTICES_OPEN` slice | `in`, `.index` | `read_region` |
| `tools/roles/roles_lib.py#extract_microformat_shapes` | `in lines`, `lines.index` | `read_region` |
| `tools/runlog/prose.py#read_charter_shapes` | `in lines`, `lines.index`, no CR | `read_region` |
| `tools/govkit/selftest.py#scan_hold_region` | substring in a line, indented and labelled markers | `scan_pair` with the indented marks, `labelled=True` |
| `tools/drift-audit/drift_report.py#build_readme_mechanism_drift`, its `_GEN_MARK` cut | the first line opening `<!-- gen:` | `scan_family`, the first span's open line |
| `tools/unattended/check-unattended.sh` `region`, the `kickoff_region` block (`@d72f2165:416` to :423) | the canonical, column 0, exit 3 | the `region_sh` copy |
| `skills/session-kickoff/manifest-check.sh@2f7a616a:3668` to :3675 | a parity copy of it | the `region_sh` copy |
| `tools/unattended/unattended.sh#region`, `tools/unattended/unattended.sh#splice` | a near-copy outside any marker, so parity never saw it | the `region_sh` copy |
| `tools/unattended/lib-unattended.sh@0405c6bb:1276` (`GEN_REGION_AWK`) | a regex family strip, unanchored at the end | the `gen_region_awk` copy |
| `tools/lib/resolve-python.test.sh@15057afb:637` (`blk`) | a prefix regex over the `# ` and `// ` leaders, the k-th block | `print_block`, sourced from `tools/lib/region.sh` |
| `tools/hooks/format-guard.js#readCharterShapes` | `indexOf` of an exact line, close after open | `readMarkerRegion` |

### The factory, in one place

```python
# >>> region_py -- canonical copy: region.py in the gov lib dir (byte-identical; gated)
class RegionError(ValueError): ...
def check_marker_line(line, mark, labelled=False): ...   # one trailing CR stripped, then == mark,
                                                          # or startswith(mark + " ") when labelled
def scan_pair(lines, open_mark, close_mark, labelled=False): ...   # -> (o, c) or RegionError
def read_region(text, open_mark, close_mark, labelled=False): ...
def set_region(text, open_mark, close_mark, body, labelled=False): ...
def scan_regions(text, open_mark, close_mark, labelled=False): ... # -> [(o, c), …]
def scan_family(text, families): ...   # families: [(open_lead, close_lead, tail | None), …]
                                        # -> [Span(family, name, open, close, depth), …]
# <<< region_py
```

The factory exports no marker constants. Shared interface I14 proposed `REGION_OPEN` and
`REGION_CLOSE` in `region.py`; a default pair would be a guess at every caller's markers, so the two
names stay what the clause uses them for, each consumer's own constant pair
(`tools/playbook/render_playbook.py@f27046bb:334`, `tools/roles/check_roles.py@9559d38b:258`), and the
census query reads them. I14's `apply_region(text, open, close, body)` is spelled `set_region` here:
`tools/memory-tree/gen_build_index.py#apply_region` already exists with another signature, which the
marker-contract suite calls, and a factory name equal to it would shadow it where `gen_build_index.py`
imports the factory from `tree_lib`; `write_region` is `tools/playbook/render_playbook.py#write_region`'s,
a module that carries the block, and the lexicon refuses `splice` as an unruled verb (§8 F6).

`tail` pins what follows the name: `" -->"` for the HTML-comment families, `None` for the copy
families, whose openers carry a free label. A Python consumer that already defines one of these names
is refused by the census, so the block never shadows a local; at HEAD `7f8df5f83` no tracked file
under `tools/` or `skills/` defines any of them but the one the block replaces
(`git grep -nE "def (read_region|set_region|scan_pair|scan_regions|scan_family|check_marker_line)\b" -- tools skills`
prints `tools/memory-tree/tree_lib.py#check_marker_line`'s line alone).

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `tools/lib/region.py`, `tools/lib/region.sh`, `tools/lib/region.js` | canonical files | none |
| `RegionError` | Python type | `py.type`, OK at `7f8df5f83` |
| `check_marker_line`, `scan_pair`, `read_region`, `set_region`, `scan_regions`, `scan_family` | Python | `py.function`, each OK at `7f8df5f83` (§8 F6) |
| `print_block` | shell function | `sh.function`, OK at `7f8df5f83` |
| `readMarkerRegion` | JS function | `js.function`, OK at `7f8df5f83` |
| `region_py`, `region_sh`, `gen_region_awk`, `region_js` | parity stems | none |
| `--census` | flag of `region.py` | none |

### Migration

None for data. A malformed marker a lenient reader accepted today is refused after the re-point, naming
the marker and the rule. The census and AC6 run each re-pointed reader over every tracked file it reads
at the pass, so a refusal the tree would meet is found by the build, not at an adopter.

### Rollout

The factory and its parity rows first, then the re-points kit by kit, each commit leaving the parity
suite green. Live at landing.

### Files touched (estimate)

- `tools/lib/region.py`, `tools/lib/region.sh`, `tools/lib/region.js`: S2 to S4, S7
- `.lexicon.conf`: the `VERB_OFFENDER_PIN` re-measure and its comment naming each arrival (S3, §8 F6)
- `tools/lib/resolve-python.test.sh`: S5 and the census arm
- `tools/memory-tree/marker-contract.test.sh`: S8
- `tools/memory-tree/tree_lib.py`, `tools/memory-tree/gen_build_index.py`: S6
- `tools/playbook/render_playbook.py`: S6
- `tools/roles/check_roles.py`, `tools/roles/roles_lib.py`: S6
- `tools/runlog/prose.py`: S6
- `tools/govkit/selftest.py`: S6
- `tools/drift-audit/drift_report.py`: S6
- `tools/unattended/check-unattended.sh`, `tools/unattended/unattended.sh`, `tools/unattended/lib-unattended.sh`: S5, S6
- `skills/session-kickoff/manifest-check.sh`: S5, S6
- `tools/hooks/format-guard.js`: S6, S8

### Alternatives rejected

- **A conformance suite and no shared code**, today's choice in `marker-contract.test.sh`'s header: it
  proves four readers agree and leaves eleven others outside it; the parity rows make a shared function
  legal across kits, which is the reason the header gave for not having one.
- **Python only, the shell and JS readers left as they are.** The three awk copies are the contract's
  origin and the copy whose absence once truncated a run-state file; leaving them outside the factory
  keeps two spellings of one predicate.

## 5. Production-readiness checklist

- security — `set_region` is the write half: it refuses a malformed pair before writing, so a
  doubled or transposed marker can no longer truncate a file in any of the readers that used to accept
  one (`build_region`, `check_roles`' write).
- perf / scale — one pass over the lines per call, as each reader does now; the census reads the tracked
  tree once.
- error / empty / loading states — every refusal names the marker and the rule broken; an absent pair is
  `RegionError` where a reader had a fallback, and the reader keeps its fallback by catching it.
- observability — the census prints each site outside the factory and a count line.
- risks — a reader that tolerated an indented or doubled marker now refuses it; AC6 runs each over the
  tree first. The unattended kit's suites are waived for this landing (README rule 8), so the
  `unattended.sh` and `check-unattended.sh` re-points are observed by AC7's probe, not by those suites.
- testing — AC1 to AC10 by a pass; the arms of §7 at the close.
- migration — §4.
- user docs — no page under `help/` covers marker regions.

## 6. Acceptance criteria

- **AC1** — When a probe feeds the ten contract-1 cases of the marker-contract suite to `region.py`'s
  `read_region`, to `region.sh`'s `region` and to `region.js`'s `readMarkerRegion` by a probe of the
  three files, each accepts the `column-0` case and refuses the other nine, and the three agree on
  every case.
  Red when: any twin accepts an indented, trailing-text, unpaired, reversed or doubled pair.
- **AC2** — When `python -c "import sys; sys.path.insert(0, 'tools/lib'); import region; …"` calls
  `scan_family` over a text with `<!-- gen:a -->`, `<!-- gen:b -->`, `<!-- /gen:b -->`,
  `<!-- /gen:a -->`, it returns two spans, `b` at depth 2; over the same text with the two closes
  swapped it raises `RegionError` naming the crossed pair; over an orphan `<!-- /gen:c -->` it raises
  naming the orphan.
  Red when: a crossed, orphan or unclosed family marker is returned as a span.
- **AC3** — When `set_region` is called over a text whose open marker appears twice, it raises and the
  input is not written; with one pair it replaces only the slice, both markers kept byte for byte.
  Red when: a doubled pair is spliced, or a byte outside the slice moves.
- **AC4** — When `print_block '# >>> region_py' '# <<< region_py' 1 <file>` from `region.sh`
  prints the block of the canonical and of every copy the parity discovery finds, all are byte-identical,
  and after a one-byte edit inside the `region_js` block of a scratch copy of `format-guard.js` the
  JavaScript comparison differs; `git grep -n "kickoff_region" -- tools skills` prints nothing.
  Red when: a copy differs from its canonical, a JS copy is not found by the discovery, or the old stem
  survives.
- **AC5** — When `GEN_REGION_AWK` from `tools/unattended/lib-unattended.sh` and `scan_family` strip the
  same README carrying the nested `build-index` and `build-units` pairs, both leave the same authored
  lines; a gen marker carrying trailing text is kept as content by the strip and refused by
  `scan_family`, the one difference the case table pins.
  Red when: the two strips disagree on a well-formed README.
- **AC6** — When each re-pointed Python reader runs over the tracked files it reads at the pass —
  `python tools/memory-tree/gen_build_index.py --check`, `python tools/roles/check_roles.py`,
  `python tools/playbook/render_playbook.py --check` —
  each exits as it did at base, and `scan_hold_region` returns the same `(sites, unmarked, explicit)` over
  `tools/govkit/govkit.py` as at base.
  Red when: a re-pointed reader refuses a file the tree holds, or a verdict moves.
- **AC7** — When a probe slices the `region_sh` block out of `tools/unattended/unattended.sh`,
  `tools/unattended/check-unattended.sh` and `skills/session-kickoff/manifest-check.sh`, sources each
  alone in a fresh `bash`, and calls its `region` over a fixture README holding the units pair, all three
  print the same slice, and each exits 3 over the same README with the pair reversed.
  Red when: a copy differs from the canonical, or one exits 0 on a reversed pair.
- **AC8** — When `python region.py --census`, run from `tools/lib`, runs over a scratch copy of the
  tree with one planted `FOO_OPEN = "<!-- foo -->"` and a `text.find(FOO_OPEN)` in a tool module, it
  exits 1 naming that line, and with the same two lines inside a `region_py` block it does not name
  them; run at the pass tip, no line it prints falls inside a site of §4's table, each printed site
  being a hit §3 names or hands to `TOOL-dLinkedLibrary-43`.
  Red when: the planted parser is not found, a find inside a factory block is counted, or a site of
  §4's table is still outside the factory.
  figure: the tip's site count DERIVED at the pass; its `0 site(s)` is `TOOL-dLinkedLibrary-43`'s AC1
  (§8 F9); eighteen sites at `5fede642` (PINNED).
- **AC9** — When `git grep -nE "lib/region|region\.(py|sh|js)" -- tools/memory-tree/marker-contract.test.sh`
  runs, it prints nothing; and when `node -e` requires `tools/hooks/format-guard.js` and calls its
  exported `readMarkerRegion` over the contract-1 `column-0` case and the reversed case, it returns the
  slice for the first and `{ error }` for the second.
  Red when: the suite names a file of `tools/lib`, or `format-guard.js` exports no `readMarkerRegion`.
- **AC10** — When `python tools/lexicon/lexicon.py --suggest <name> --as py.function` runs for each of
  `check_marker_line`, `scan_pair`, `read_region`, `set_region`, `scan_regions` and `scan_family`, and
  `--as sh.function` for `print_block`, each prints `OK`; and `python tools/lexicon/lexicon.py --measure`
  prints the verb pin `.lexicon.conf`'s `VERB_OFFENDER_PIN` holds, its comment naming each arrival.
  Red when: a minted name is refused, or the pin differs from the measure.

## 7. Gates

`python resolver (behaviour + inline parity + idiom ban)` · `marker contracts` · `manifest-check self-test` · `spawn-guard self-test` · `scratch-guard self-test` · `format-guard self-test` · `routed-commits selftest` · `pre-push run-log line` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `recall floor arms` · `drift-audit selftest` · `runlog selftest` · `run-gates run-log line` · `hook destinations self-test` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `playbook render selftest` · `policy fixtures` · `roles catalogue` · `unattended kit gate` · `build-index selftest` · `kit version markers` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `unattended-build self-test` · `leak shapes (every leftover ends within its bound)` · `straggler-guard arms`

New arm: tools/lib/resolve-python.test.sh · covers AC4 AC8 · the four new parity rows and the census plants over a scratch tree, the failing cases a one-byte edit in the `region_js` copy and a planted marker find outside the factory, the tree-wide `0 site(s)` assertion owed to `TOOL-dLinkedLibrary-43` (§8 F9) · none

New arm: tools/memory-tree/marker-contract.test.sh · covers AC1 AC5 AC9 · the factory's three twins through their kit copies and the family cases, the failing case a twin accepting a reversed pair · none

## 8. Open questions

- **F1 — Which contract do the disagreeing readers settle to?** Options: (a) the generator's and the
  awk readers' column-0 exact line, one CR, one pair, close after open, a marker-prefixed line refused,
  with a `labelled` admission for the two marker shapes that carry a label (govkit's hold markers and the
  canonical-copy openers); (b) the substring readers' leniency, so no reader's verdict moves; (c) (a)
  with indentation tolerated. (b) keeps the doubled-marker truncation `marker-contract.test.sh`'s header
  records, a veto-3 widening of a write surface. (c) re-admits the indented marker the case table refuses
  because a reader rewrote a line the author wrote. (a) is the table every awk reader already passes.
  Recommendation (a). Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes:
  none
- **F2 — Does the factory serve family readers and repeated regions, or single pairs only?** Options:
  (a) single pairs only, the family and repeated readers left outside; (b) `scan_regions` and
  `scan_family` beside the pair functions. The register's five include `map_lib.py`'s opener scan and
  `resolve-python.test.sh`'s `blk`, which read families and repeated blocks, so (a) leaves two of the five
  the clause names unre-pointed (veto 1). Recommendation (b). Rung 1, the clause's "the register's five".
  RESOLVED (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none. At rev-6 the opener
  scan leaves for §3 (F7), and (b) stands on `blk` and `check_fences`, a repeated and a family reader.
- **F3 — How is `GEN_REGION_AWK` re-pointed when another kit reads its text?** `deviation_join.py`
  reads exactly one single-line `GEN_REGION_AWK='…'` assignment from the unattended library
  (`tools/memory-tree/deviation_join.py#read_gen_region_awk`). Options: (a) the assignment becomes the factory's `gen_region_awk`
  block, copied into the library under a parity row, so its reader is untouched; (b) the strip moves into
  a shell function and `deviation_join.py` calls the Python `scan_family`, a change to a parent build's
  instrument design (P0.1 row 8a); (c) it stays outside the factory. (c) fails the clause's "every region
  parser" (veto 1); (b) changes dTrueNorth's join for no gain (a) lacks. Recommendation (a), its two
  patterns end-anchored so a trailing-text marker reads as content, as AC5 pins. Rung 3. RESOLVED
  (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F4 — Is the JavaScript reader in the population?** `format-guard.js` holds the microformats pair as
  `FENCE_OPEN`/`FENCE_CLOSE` and slices by `indexOf`. Options: (a) a JS twin with a `region_js` parity
  row, `blk` reading the `//` leader `map_lib.py`'s scan already reads; (b) leave it, the parity table
  being `#`-only at base `5fede642`. (b) leaves a marker-pair find the query returns (veto 1). Recommendation (a).
  Rung 3. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none. At HEAD `fd5fefa1`
  `blk` and the copy discovery already read the `//` leader (TOOL-dWitnessedBar-26 S4), so (a) adds the
  row alone (S5).
- **F5 — Is the census a standing arm or a one-time probe?** Options: (a) a probe AC8 runs once; (b) an
  arm of the parity suite that already grades the factory's copies. (a) lets the next hand-rolled
  `str.find` of a marker pass every gate, the class the charter's `[class]` rule names; (b) is the same
  mechanism as S5, the factory's parity over its population. Recommendation (b). Rung 3. RESOLVED
  (agent, 2026-10-26, delegated): (b). widens: none · relaxes: none. Re-read at rev-6: (b) stands, the
  arm asserting the plants until unit 43's exclusions complete the population (F9).
- **F6 — Which names do the minted functions take (D1)?** At HEAD `7f8df5f83` the lexicon refuses
  `is_marker_line` and `find_pair` and reads `splice_region`, `iter_regions`, `iter_family`,
  `region_nth`, `region` and `splice` as unruled; `VERB_OFFENDER_PIN` is a two-sided equality. Options:
  (a) S2's and S3's accepted spellings, the shell `region` and `splice` kept for the callers that call
  them and the pin re-measured for their copies; (b) as (a), `region` and `splice` renamed at every
  call site; (c) the rev-5 names. (c) moves the pin by every refused name in each Python copy. (b) adds follow-ups:
  units 43, 54 and 56 call `region`, and the unattended call sites move with that kit's suites waived
  (§5). (a) is `.lexicon.conf`'s RE-MEASURED precedent (TOOL-dWitnessedBar-27): an inline copy of an
  unruled name stands, its parity row holding it. Recommendation (a). RESOLVED (agent, 2026-12-04,
  delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F7 — Is the install-site scan re-pointed (D2)?** It counts openers and reads no region, and
  `tools/codebase-map/selftest.py#_test_install_sites` counts an indented opener and an unclosed one.
  Options: (a) §3, its verdicts the codebase-map kit's and its census exclusion unit 43's opener rule;
  (b) `scan_family` with a lenient mode; (c) a strict re-point. (c) reds `codebase-map kit selftest`
  (veto 1); (b) adds a mode S1 refuses for a caller that reads no region. Recommendation (a). RESOLVED
  (agent, 2026-12-04, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F8 — What does `_marker_index` call (D3)?** Its callers rely on first-match-or-`None`. Options: (a)
  unedited, its predicate the block's `check_marker_line`; (b) `scan_pair` with `RegionError` caught
  into `None`. (b) turns a doubled marker's first match into `None`, moving `slot_violations`' verdicts
  (veto 1, AC6). Recommendation (a). RESOLVED (agent, 2026-12-04, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F9 — What does the census arm assert before unit 43 completes the population (D4)?** Options: (a)
  the plants over a scratch tree, the tree-wide `0 site(s)` owed to unit 43, whose AC1 it is; (b) a
  site count that only shrinks; (c) a path exclusion list. (c) is the list unit 43's §4 rejects for
  rules; (b) adds a pin unit 43 deletes; (a) adds nothing outside unit 43's scope, its New arm gaining
  its AC1. Recommendation (a). RESOLVED (agent, 2026-12-04, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F10 — What does the suite do where `tools/lib` is absent (D5)?** Options: (a) grade the kit
  copies (S8), a sibling kit's arm skipping loudly where it is absent; (b) grade `tools/lib`, skipping
  loudly where it is absent. (b) grades nothing at an adopter, where today's suite grades the
  generator and the awk readers. Recommendation (a). RESOLVED (agent, 2026-12-04, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 18, gap-mem-33, the brief's I14, and scout
  B's row 18, every site re-read at base `5fede642` and four more found by the query of §4.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-41, TOOL-dLinkedLibrary-43, TOOL-dLinkedLibrary-45, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-54, TOOL-dLinkedLibrary-56, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-12-03 · §4 Files touched · §7 · the leg line names `spawn-guard self-test` for `agent-cap self-test`, the leg TOOL-dBoundRoles-25 renamed when it retired `agent-cap.js`, and gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `branch-guard self-test` and `unattended-build self-test`, whose guards `tools/unattended/unattended.sh`, `tools/memory-tree/check-memory-hygiene.sh` and `tools/roles/roles_lib.py` trip; Files touched re-points `KIT_AGENT_CAP_VERSION` at `tools/hooks/scratch-guard.js`, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-5 · 2026-12-04 · §1 · §2 S1 S3 S5 S6 S8 S9 · §3 · §4 The population, the factory, Files touched · §7 · §8 F3 F4 · §10 · S9 is dropped and §3 says why: `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) mints kit versions at landing through `tools/govkit/govkit.py#cmd_mint`, so `tools/govkit/govkit.py`, `tools/hooks/scratch-guard.js`, `tools/runlog/runlog_lib.py` and `tools/memory-tree/check-memory-hygiene.sh`, edited for their version constants alone, leave Files touched and `branch-guard self-test` leaves §7, which gains `leak shapes (every leftover ends within its bound)`, whose guard `skills/session-kickoff/manifest-check.sh` trips; `kit version markers` stays, an unguarded leg every change trips; every code claim is re-read at HEAD `fd5fefa1` and cited by symbol or blob-pinned line: `check_marker_line` moved to `tools/memory-tree/tree_lib.py`, so S6 carries the memory-tree block there and Files touched gains it, S8 re-points the suite's `[CR tolerance @source]` arm, `blk` and the copy discovery already read the `//` leader so S5 drops that edit, the table gains `roles_lib.py`'s `extract_microformat_shapes`, and the query's other HEAD hits are §3's hand-off to TOOL-dLinkedLibrary-43, by the brief 2026-12-04-prompt-TOOL-dLinkedLibrary-18-revision-brief, rows none.
- rev-6 · 2026-12-04 · §2 S2 S3 S6 S8 · §3 · §4 · §5 · §6 · §7 · §8 F2 F5 F6 to F10 · §10 · the builder's D1 to D5, re-read at HEAD `7f8df5f83`: D1 renames `is_marker_line` `check_marker_line`, `find_pair` `scan_pair`, `splice_region` `set_region`, `iter_regions` `scan_regions`, `iter_family` `scan_family`, `region_nth` `print_block`, keeps the shell `region` and `splice`, and adds `.lexicon.conf` and `straggler-guard arms` (F6); units 17, 23, 41, 43, 45, 52, 56, 64, 74, 80 and 86 name the old spellings (DERIVED by `git grep -lw` over this spec folder) for the main loop's briefs; D2 moves the install-site scan to §3 (F7); D3 leaves `_marker_index` unedited (F8); D4 restates AC8, the tree-wide `0 site(s)` owed to TOOL-dLinkedLibrary-43's arm (F9); D5 grades kit copies (F10, AC9); by the brief 2026-12-04-prompt-TOOL-dLinkedLibrary-18-divergence-brief, rows none.

## 10. Reuse audit

The seams extended are the awk `region` and `splice` contract (the `kickoff_region` block,
`tools/unattended/check-unattended.sh@d72f2165:416` to :423, and `tools/unattended/unattended.sh#region`
and `tools/unattended/unattended.sh#splice`), the memory-tree kit's one marker predicate
`tools/memory-tree/tree_lib.py#check_marker_line` and the generator's
`tools/memory-tree/gen_build_index.py#apply_region`, the case table that pins them
(`tools/memory-tree/marker-contract.test.sh@70fd8369:198` to :207), and the canonical-copy route with
its parity table (`PARITY_ROWS`, `tools/lib/resolve-python.test.sh@15057afb:461` to :517, graded by
`blk` and the copy discovery at :637 to :657), which `compare_base_py` and `health_log_py` already
travel. `python tools/codebase-map/reuse_lookup.py "read the lines between an opening and a closing
marker line and refuse a doubled or reversed pair"` ranked name stems (`read`, `read_text`, a test
helper `pair`, `read_conf`), none a region reader; scout B's runs found `region` in
`check-unattended.sh`, `apply_region` in `gen_build_index.py`, `marker_pair` in `govkit.py` and
`check_gen_region_only` in `lib-unattended.sh`, and missed the rest, so the population of §4 comes from
the query, not the lookup. Scout B's table placed `kickoff_region`'s canonical in
`check-unattended.sh` (verified at base `5fede642`) and did not list `run_charter_scope`'s split,
`check_fences`, `remove_fenced` or `scan_regions`' need in `check_one_line_regions`, which §4 adds.
The recall query returned scout B's row 18, TOOL-aMouldedFolio-4 (the unit that proved one contract
across four readers and wrote the case table S1 adopts) and TOOL-aPromptedMandate-14 (the open-coded
copy that survived beside them), which is the recurrence S7's census closes.

Recall terms used: `python tools/memory-recall/query.py "one shared reader for marker-delimited regions across shell python and javascript" --terms "region marker pair REGION_OPEN REGION_CLOSE apply_region kickoff_region parity canonical copy marker-contract column-0"`
