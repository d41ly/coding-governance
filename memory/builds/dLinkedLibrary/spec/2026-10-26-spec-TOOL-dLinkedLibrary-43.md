# TOOL-dLinkedLibrary-43 — the region census stated exactly, its exclusions written as rules, and the parsers it finds outside the factory re-pointed

**Status:** CLOSED · rev-3 · 2026-12-05 · node d · Tier-2 · base 5fede642 · streams tooling · order 3 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-43-deviation-431.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-43-deviation-431.md) | deviation | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-43-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-43-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-43-deviation-432.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-43-deviation-432.md) | deviation | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-43-red-fix-5.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-43-red-fix-5.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-43-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-43-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-43-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 20 at HIGH**, report item **R7**. No other id shares the item; id 30 (item R9, govkit's
`find_block`) is `TOOL-dLinkedLibrary-45`'s.

`TOOL-dLinkedLibrary-18` built the census, `tools/lib/region.py#scan_census`, and closed with it printing
65 sites outside the factory at HEAD `3e309fa7a` (DERIVED by `python tools/lib/region.py --census`), none
of them a row of its own table. Its §8 F9 hands this unit the tree-wide `region census — 0 site(s)`
assertion, and its §8 F7 hands this unit the exclusion of the install-site scan,
`tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE`. The census also misses a parser: no arm reads an awk
equality test, so the flag slice of `tools/check-microformats.sh@b2f9e51b:307` is not printed.

This unit widens the census by the two arms it lacks, writes each exclusion as a rule the census prints
rather than hides, re-points the parsers left once the rules apply, and adds the tree-wide assertion to
the census arm. It repairs `TOOL-dLinkedLibrary-18` and builds one step after it (order 3).

## 2. Scope (IN)

- **S1** — The predicate. `scan_census` keeps its three arms as built: the module-level marker constants
  `tools/lib/region.py#scan_python_sites` reads with `ast`, the JavaScript constants
  `tools/lib/region.py#scan_js_sites` reads, and `SHELL_SITE_RE` over every line. The factory stays the
  three files beside `region.py` and every line `tools/lib/region.py#read_block_lines` holds inside a
  `region_py`, `region_sh`, `gen_region_awk` or `region_js` block. Two arms widen. `JS_CONSTANT_RE`
  admits leading whitespace, so an indented `const`, `let` or `var` is read. `SHELL_SITE_RE` gains an awk
  equality test that raises a flag, `\$0 ?== ?[A-Za-z_]\w* *\{ *[A-Za-z_]\w* *= *1\b`, the shape of a flag
  slice; an equality test that records a line number or prints one line is no hit. Observed by AC2 and
  AC3.
- **S2** — The exclusions. `check_exclusion` applies five rules to each hit outside the factory, the
  first match winning, in the order X3, X2, X4, X6, X5. The census prints an excluded hit as
  `excluded X<n> — <path>:<line> — <why>` and counts it beside the site count, never in it, the summary
  reading `region census — <n> site(s) outside the factory · excluded X2 <a> · X3 <b> · X4 <c> · X5 <d> ·
  X6 <e>`. The exit stays 1 exactly when a site is left. Observed by AC1 and AC4.
  - **X1** has no rule at rev-3. The census counts a constant's use and never its definition
    (`tools/lib/region.py#scan_python_sites`), so a constant its module writes and never locates is no
    hit, and no code ever spelled the rule.
  - **X2**, a heading constant: a Python or JavaScript hit whose constant's value begins `## `.
  - **X3**, a comment: the hit's line begins `#` or `//` after its leading whitespace.
  - **X4**, a copy discovery or an opener test. The hit's `>>> ` pattern is the argument of a `grep` or
    `git grep` run with `-l`, `-c` or `-q`, with no `|` or `;` between the grep and the pattern, in a
    shell line or a Python argv list. Or, in a `.py` file, the hit's line reads `>>> ` and holds no
    `<<< `. The second shape is the install-site scan's rule (`TOOL-dLinkedLibrary-18` §8 F7).
  - **X6**, a parity-block read. Every stem the hit's `>>> ` pattern names is a row of `PARITY_ROWS`,
    read by `read_parity_stems` from `resolve-python.test.sh` beside the census. A stem is the text
    after `>>> ` up to the first character that is not a letter, a digit, `_`, `(`, `|` or `)`, one
    parenthesized alternation read as its members. Such a line slices the block whole or skips it to
    grade the rest, and the block's bytes are held identical to its canonical by its parity row. What
    X6 does not check: the slicing reader's own contract, which reads the block as loosely as it is
    written.
  - **X5**, a presence test: a Python hit that is an operand of `in`, `not in` or `==`, the comparison
    being the test of an `if`, `elif`, `while` or conditional expression, an operand of `and`, `or` or
    `not`, or a comprehension's condition. A comparison bound to a name, and every string-method hit,
    stays a site.
- **S3** — The parsers re-pointed, every site §4 names, each keeping its name, its callers and its
  messages, and each refusing a malformed pair where it read one loosely. Observed by AC5, AC6 and AC7.
  - `tools/check-microformats.sh` carries the `region_sh` block of `tools/lib/region.sh` once, byte
    for byte, and reads its definition block with `region "$FILE" "$OPEN" "$CLOSE"`. Its
    exactly-one-pair count still runs first and exits 2 as today. Where `region` exits 3 on a pair the
    count admits, the gate exits 2 with one line naming the pair. No line of the gate names a path
    under `lib/`. `.lexicon.conf`'s `VERB_OFFENDER_PIN` is re-measured with `region` and `splice`
    named as arrivals, the `TOOL-dLinkedLibrary-18` §8 F6 precedent.
  - `tools/govkit/shims.py#extract_shim_block` carries the `region_py` block once and returns the
    block's span, its open line through its close line's newline, from `scan_pair`, or `None` where no
    line is the open mark. A malformed pair is a `govkit.Refusal` in `tools/govkit/shims.py#write_shims`
    and a finding in `tools/govkit/shims.py#check_shim_parity`, each naming the `RegionError`'s rule.
  - `tools/memory-tree/record_kinds.py#derive_region_span` reads the pair with `scan_pair` from
    `tree_lib`. It returns the span it returns today for a well-formed pair and `None` where either
    marker line is absent. Its two callers report a malformed pair where they report a missing region,
    naming the rule.
  - `tools/playbook/instruction_units.py#check_charter_practices` reads the practices region with
    `read_region`, imported from `render_playbook` beside `read_envelopes`. A `RegionError` is its one
    fault, naming the rule.
  - `tools/playbook/render_playbook.py#derive_bullet_keys` reads the one-line regions with
    `scan_regions`, as `tools/playbook/render_playbook.py#check_one_line_regions` does, a `RegionError`
    raised as that function raises it.
  - `tools/playbook/render_playbook.py#remove_drive_section` ends the section at the close line of the
    `scan_regions` pair that holds the `{{DRIVE}}` line, and at the line's end where no pair holds it.
- **S4** — The census arm. Part `2s` of `tools/lib/resolve-python.test.sh` gains the tree-wide
  assertion `TOOL-dLinkedLibrary-18` §8 F9 hands here: `region.py --census` over the repository exits 0
  printing `region census — 0 site(s) outside the factory`. It gains the plants of AC2, AC3 and AC4
  beside the plants unit 18 added, and its `WHAT THIS DOES NOT CHECK` comment names X6's gap in place of
  the owed assertion. Observed by AC1.

## 3. Non-goals (OUT)

- govkit's `find_block` and `write_block`, which take synthesized markers no constant names, and the
  behavioural census arm: `TOOL-dLinkedLibrary-45`'s (id 30).
- The factory's contract, its twins and the parity rows: `TOOL-dLinkedLibrary-18`'s.
- Re-pointing an excluded hit. A rule's population is printed so the next reader can contest it. This
  includes the `mempause_sh` slice of `tools/run-gates/run-gates.test.sh`, an X6 read (§8 F2).
- The install-site scan's verdicts: the codebase-map kit's (`TOOL-dLinkedLibrary-18` §8 F7). This unit
  excludes its regex under X4 and edits nothing of `tools/codebase-map/`.
- A Python marker constant bound below module level, or read as an attribute: `scan_python_sites`
  reads module-level assignments and bare names, and this unit does not widen it. None exists at HEAD
  `3e309fa7a` (DERIVED by `git grep -nE "^\s+[A-Z_]*(OPEN|CLOSE|BEGIN|END|MARK)[A-Z_]*\s*=\s*['\"](<!--|#)" -- 'tools/*.py' 'skills/*.py'`).
- The microformats gate's header text: `TOOL-dLinkedLibrary-54`'s S4.
- The kit version bumps. `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) mints kit versions
  at landing through `tools/govkit/govkit.py#cmd_mint`, and a branch owes none.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-18` — `region.py --census` (`scan_census`, `read_block_lines`), the `region_py` and `region_sh` blocks with `scan_pair`, `read_region` and `scan_regions`, the install-site scan's exclusion (its §8 F7) and the tree-wide `0 site(s)` assertion (its §8 F9), whose predicate S1 states and whose population S3 completes (id 20)
- **hands-off** `TOOL-dLinkedLibrary-54` — S3's inline `region_sh` block in `tools/check-microformats.sh` and its exit 2 on a pair `region` refuses, unit 54's S1 and S3 built at this pass, so unit 54's own scope is its S4 header (id 3 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-56` — X6, under which the `mempause_sh` slice is a parity-block read this unit leaves as it stands, so no source of `print_block` from a shipped suite exists for unit 56 to replace (id 17 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — `region.py --census` and the §4 table, whose arm names and ledger reconciliation unit 64 completes (ids 10, 13 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

Read at HEAD `3e309fa7a`. The census printed 65 sites (DERIVED by `python tools/lib/region.py --census`)
and the flag arm of S1 one more (DERIVED by `git grep -nE` with S1's pattern over `tools` and `skills`).
Each hit's line was opened, and S2's rules were applied to it by a scratch prototype and by hand, the two
agreeing. The dispositions are PINNED at that commit; the built census re-derives them.

| Disposition | Hits | Where |
|---|---|---|
| X2 | 4 (PINNED) | `tools/workflows/replay_scorer.py`, `APPENDIX_HEADING` |
| X3 | 1 (PINNED) | `tools/lib/pyrun.sh`'s header comment |
| X4 | 23 (PINNED) | `tools/lib/resolve-python.test.sh` 10 (PINNED); `tools/govkit/shims.py` and `tools/unattended/unattended.test.sh` 2 each (PINNED); one each (PINNED) in `tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE`, `tools/check-slow-suites.py`, `tools/lib/python_floor.py`, `tools/lib/refuse-wrong-shell.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`, `tools/memory-tree/merge-rows.test.sh`, `tools/run-gates/run-gates.sh`, `tools/run-gates/run-held-wsl.sh`, `tools/run-gates/run-selftests.sh` |
| X6 | 21 (PINNED) | `tools/unattended/unattended.test.sh` 8 (PINNED); `tools/lib/resolve-python.test.sh` 4 (PINNED); `tools/run-gates/run-gates.test.sh` 3 (PINNED), the `mempause_sh` slice among them; `tools/lib/refuse-wrong-shell.sh` 2 (PINNED); one each (PINNED) in `skills/session-kickoff/card-store.fixture.sh`, `tools/hooks/scratch-guard.test.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`, `tools/run-gates/run-selftests.test.sh` |
| X5 | 8 (PINNED) | `tools/playbook/render_playbook.py` 5 (PINNED), two of them in `derive_bullet_keys`; `tools/playbook/instruction_units.py#check_charter_practices` 2 (PINNED); `tools/memory-tree/gen_build_index.py` 1 (PINNED), a selftest's adjacency assertion |
| site: S3 | 9 (PINNED) | `tools/playbook/instruction_units.py#check_charter_practices` 3 (PINNED); `tools/memory-tree/record_kinds.py#derive_region_span` 2 (PINNED); one each (PINNED) in `tools/playbook/render_playbook.py#derive_bullet_keys`, `tools/playbook/render_playbook.py#remove_drive_section`, `tools/govkit/shims.py#extract_shim_block`, `tools/check-microformats.sh` |

Re-pointing S3's sites also removes the four X5 hits inside `derive_bullet_keys` and
`check_charter_practices`, so 53 hits stay excluded at the tip (PINNED by the table above).

### The rules' order

A comment that quotes a discovery grep is X3, never X4, so X3 reads first. A discovery grep naming a
parity stem is X4, which says what it does, before X6 could claim it. X5 reads last because it alone
needs the `ast` node, and it applies only to a comparison that no earlier rule took.

### The flag arm

An awk equality test is the idiom of a one-line find as often as of a slice: at HEAD fifteen lines hold
`$0 == <var>` (DERIVED by `git grep -nE '\$0 ?== ?[a-zA-Z_]+[ ;{)]' -- tools skills`), and only
`tools/check-microformats.sh` raises a flag on it to print what follows. Reading the flag shape adds no
rule to tell the other fourteen apart. What the arm does not read: a flag raised by any statement but
the first of the action, or by a value other than `1`.

### Why rules and not a path list

A path list exempts a line and keeps exempting whatever moves onto it; a rule exempts a SHAPE, so a new
hit is graded by what it does. Every excluded hit is printed, so an exemption is never read as coverage.

### Files touched (estimate)

- `tools/lib/region.py`: S1, S2
- `tools/lib/resolve-python.test.sh`: S4
- `tools/check-microformats.sh`: S3
- `.lexicon.conf`: S3
- `tools/govkit/shims.py`: S3
- `tools/memory-tree/record_kinds.py`: S3
- `tools/playbook/instruction_units.py`: S3
- `tools/playbook/render_playbook.py`: S3

### Alternatives rejected

- **Re-pointing each X4 and X6 hit.** A discovery grep slices no text, and a parity-block read reads a
  block whose bytes are already graded identical. The shipped suites cannot source `tools/lib/region.sh`,
  so each would carry a `print_block` copy under a new parity row (§8 F2).
- **Sourcing `tools/lib/region.sh` from the microformats gate**, as rev-2 wrote.
  `tools/govkit/entries/check-microformats.kit.toml` ships the gate as role `engine` and `<prefix>/lib/`
  travels to nobody, so the source line would name a file no adopter holds (§8 F3).
- **Exempting by path.** §4 "Why rules and not a path list".

## 5. Production-readiness checklist

- security — the census is read-only. Each re-point refuses a malformed pair its reader once read
  loosely, and reads a well-formed one as before.
- perf / scale — one pass over the tracked tree, as `TOOL-dLinkedLibrary-18` S7; the rules read the hit's
  line, and X5 the `ast` the Python arm already built.
- error / empty / loading states — a census over no hit prints `0 site(s)` and each rule's count.
- observability — each site, each exclusion and its rule printed.
- risks — a rule too wide hides a parser; AC4 plants one hit per rule beside slices shaped like it.
  X6 trusts the parity leg for the block it reads.
- testing — the census plants and the tree-wide assertion in part `2s`; each re-pointed module's own leg.
- migration — none.
- user docs — none under `help/`.

## 6. Acceptance criteria

- **AC1** — When `python region.py --census` runs from `tools/lib` at this pass's tip, it exits 0 and
  prints `region census — 0 site(s) outside the factory` with each rule's count. It prints one
  `excluded X<n>` line per excluded hit, among them an `excluded X4` line naming
  `tools/codebase-map/map_lib.py` and an `excluded X6` line for the run-gates canary's `mempause_sh`
  slice.
  Red when: a site of §4 is left outside, or an exclusion is applied without its line.
  figure: DERIVED at the pass by the census; §4's reading gives 53 excluded hits at the tip, PINNED at
  `3e309fa7a`.
- **AC2** — When a scratch copy of the tree gains a planted JavaScript tool module whose function body
  holds an indented `const FOO_OPEN = '<!-- foo -->'` and `lines.indexOf(FOO_OPEN)`, `python region.py --census`
  exits 1 naming the `indexOf` line.
  Red when: an indented JavaScript constant is missed.
- **AC3** — When a planted shell tool script in the scratch tree gains `awk -v o="$OPEN" '$0 == o {f=1; next} f' "$F"`
  and, on another line, `awk '/^# >>> foo/,/^# <<< foo/' "$F"`, the census exits 1 naming both lines.
  With `awk -v w="$W" '$0 == w { print NR }' "$F"` alone, it names nothing.
  Red when: an awk region read outside the factory passes, or a one-line find is counted.
  figure: two sites (PINNED by the plant).
- **AC4** — When the scratch tree holds a copy of the parity suite, whose `PARITY_ROWS` X6 reads, beside
  `region.py`, and the planted script carries a comment quoting `/^# >>> foo/`, a
  `git grep -l '^# >>> foo'` line, a `sed -n '/^# >>> resolve_python/,/^# <<< resolve_python/p' "$F"`
  line, the range of AC3, and the same range piped to `grep -q x`, and a planted Python module holds `FOO_OPEN = "<!-- foo -->"`,
  `HEAD_MARK = "## Foo"`, `text.split(HEAD_MARK)`, `if FOO_OPEN in text:` and `at = line == FOO_OPEN`,
  then the census names the two ranges and the bound comparison as sites. It excludes the comment as X3,
  the discovery grep as X4, the `resolve_python` slice as X6, the heading split as X2 and the `if` test
  as X5.
  Red when: a rule excludes a line that slices a region, or an excluded hit goes unprinted.
  figure: three sites and five exclusions (PINNED by the plants).
- **AC5** — When `grep -c "^# >>> region_sh" tools/check-microformats.sh` runs it prints `1`, and
  `grep -nE "lib/region" tools/check-microformats.sh` prints nothing. `bash tools/check-microformats.sh`
  exits 0 over the charter as at `3e309fa7a`, and over a scratch copy of the charter with its
  `<!-- microformats -->` pair reversed it exits 2 naming the pair.
  Red when: the gate keeps its own slice, names a path under `lib/`, or grades a reversed pair.
- **AC6** — When a probe calls each re-pointed Python function over its file at this pass's tip and at
  `3e309fa7a`, each returns the same value. The calls are `derive_region_span` over the record-kinds
  template, `check_charter_practices` over the rendered charter, `derive_bullet_keys` and
  `remove_drive_section` over the charter template, and `extract_shim_block` over each `verb` row's
  script. Over a copy holding its open marker twice, each refuses naming the `RegionError`'s rule.
  Red when: a verdict moves on a well-formed file, or a doubled marker passes.
- **AC7** — When `python tools/lexicon/lexicon.py --suggest <name> --as py.function` runs for
  `read_parity_stems` and `check_exclusion`, each prints `OK`; and `python tools/lexicon/lexicon.py
  --measure` prints the verb pin `.lexicon.conf`'s `VERB_OFFENDER_PIN` holds, its comment naming
  `region` and `splice` arriving in `tools/check-microformats.sh`.
  Red when: a minted name is refused, or the pin differs from the measure.
  figure: the pin DERIVED at the pass by `--measure`.

## 7. Gates

`micro-format definitions` · `micro-format gate selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor arms` · `record-kinds` · `instruction units selftest` · `playbook render selftest` · `policy fixtures` · `lexicon naming predicates` · `straggler-guard arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/lib/resolve-python.test.sh · covers AC1 AC2 AC3 AC4 · the tree-wide `0 site(s)` assertion of part `2s`, red at `3e309fa7a` where the census prints 65 sites (DERIVED by the census), and the plants, the failing case an X4 test matching a grep piped after a slice · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 18 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How are the suites' reads of a parity-gated block disposed (R2)?** At HEAD `3e309fa7a` 21 hits
  slice or skip a block `PARITY_ROWS` names (PINNED, §4), the `mempause_sh` slice rev-2's S3 re-pointed
  among them. Options: (a) X6, widened from skips to every read of a parity block, each printed; (b)
  re-point each to `print_block`. `print_block` sits outside the parity blocks of `tools/lib/region.sh`
  and `<prefix>/lib/` travels to nobody, so (b) gives each shipped suite a new `print_block` parity row,
  which §3 leaves to `TOOL-dLinkedLibrary-18` (veto 1). Recommendation (a). RESOLVED (agent, 2026-12-05,
  delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — How does the microformats gate read its block (R4)?** Rev-2's S3 sourced `tools/lib/region.sh`
  on the premise that the gate is gov-internal; `tools/govkit/entries/check-microformats.kit.toml` ships
  it as role `engine`. Options: (a) the gate carries the `region_sh` block inline, unit 54's S1 and S3
  built here; (b) the source line as rev-2 wrote it; (c) the site left for unit 54. (b) needs `<prefix>/lib/`
  at every adopter, a new install location (veto 2). (c) leaves a site at this pass's tip, failing AC1
  (veto 1). Recommendation (a). RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (c) > (b) ·
  pick: (a) · admitted-by: principle.p18
- **F4 — Are the Python parsers the census found outside unit 18's table re-pointed here (R2)?** Five
  functions slice a region at HEAD `3e309fa7a` (§4). Options: (a) re-pointed here (S3); (b) a new unit
  for them; (c) a rule excluding them. (c) excludes lines that slice a region, failing AC4 (veto 1). (b)
  leaves sites at this pass's tip, failing AC1 (veto 1). Recommendation (a). RESOLVED (agent, 2026-12-05,
  delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 20
  (HIGH, item R7).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-54, TOOL-dLinkedLibrary-56, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-12-05 · §1 · §2 S1 S2 S3 S4 · §3 · §4 · §5 · §6 AC1 to AC7 · §7 · §8 F2 F3 F4 · §10 ·
  re-read at HEAD `3e309fa7a` on `TOOL-dLinkedLibrary-18`'s factory and census as built. R1: the
  factory's renamed functions replace every old spelling, the Edges block's included, and the shell
  `print_block` is no longer consumed, the `mempause_sh` re-point leaving with it. R2: S1 states the predicate against
  `scan_census` and `read_block_lines`, adding the indented JavaScript and awk flag arms; §4 dispositions
  the census's HEAD output by rule; X1 is retired and X4, X5 and X6 are restated (F2); S3 gains the five
  Python parsers the census found (F4). R3: X4 excludes the install-site scan, and S4 adds the tree-wide
  assertion to part `2s`. R4: the microformats gate ships, so S3 carries `region_sh` inline (F3); rev-2's
  S4, a closed unit's ledger edit, is dropped; §3 states the kit version bumps owed to nobody; AC7 asks the
  lexicon for the two minted names. By the brief 2026-12-05-prompt-TOOL-dLinkedLibrary-43-revision-brief,
  rows none.

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-18`'s census, `tools/lib/region.py#scan_census`, and its arm in
part `2s` of the parity suite; the re-points call the `region_py` and `region_sh` blocks each kit already
carries or copies. `python tools/codebase-map/reuse_lookup.py "census of region parsers outside a factory,
exclusion rules"` ranked `parse`, `parse_args`, `census` (`merge-rows.py`, a row census) and the factory's
own `region` seam, so no existing seam fits beyond the one being repaired.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
