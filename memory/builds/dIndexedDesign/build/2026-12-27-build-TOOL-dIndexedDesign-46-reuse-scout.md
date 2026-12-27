**Serves:** research TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-37
**Caused-by:** TOOL-dIndexedDesign-46
**Answers:** memory/builds/dIndexedDesign/prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-5-reuse-scout.md task-sha=a9c3acc397d1

# Reuse scout: six seams this build took, its return

The return of the gov-reuse-scout dispatched from `memory/builds/dIndexedDesign/prompts/2026-12-27-prompt-TOOL-dIndexedDesign-46-5-reuse-scout.md`, run direct/a7c59c22262339f27, extracted from its transcript by script. It ran after the build, so it grades the seams the build took and chose none of them.

**outcome:** seam
**seam:** `tools/lib/run_bounded.py`
**Index:** 00f4f531

## Matches
- tools/lib/run_bounded.py :: run_bounded — item 1, a child read under a bound no grandchild can outlive — taken: the canonical block is carried inline and byte-identical in tools/memory-tree/design_lib.py
- tools/memory-tree/tree_lib.py :: unfenced_lines — item 2, reading the headings and Specs lines of an audit — taken: read_blocked_units walks it
- tools/memory-tree/shape_run.py :: parse_shape_line — item 2, the blocker count — taken through read_audit_shape
- tools/run-gates/run-selftests.sh :: check_plant_tokens — item 3, a budget row that has gone stale against its suite — taken as a sibling arm: same population and budgets files, same --check caller
- tools/memory-tree/extract_code.py :: resolve_lex_profile — item 4, a file's language — taken; the block's definition readers, parse_shell_defs and parse_ts_defs, are not
- tools/memory-tree/design_lib.py :: check_writes_intersect — item 5, whether two write sets meet — taken: derive_write_meet calls it over the words check_meet_path admits
- tools/memory-tree/tree_lib.py :: unfenced_lines — item 6, a section end with fenced text left out — taken: scan_section_ends walks it

## Evidence

Read whole: the handed house index and the brief. Read in part: the unit 46 spec, up to S19. Code read at 00f4f531. No bug-class CLI run, no gate run, nothing written. (PINNED at 00f4f531.)

ROWS
- 1 · read both blocks, compared bytes, searched run_bounded across tools/, skills/ and .githooks/ · seam · extended: the copy in tools/memory-tree/design_lib.py equals tools/lib/run_bounded.py, as do those in census.py, roles_lib.py and regen.py, and resolve-python.test.sh lists run_bounded_py in its parity table. Second copies outside that block: tools/memory-tree/gotchas.py#run_bounded, in the same kit, is the same file-backed wait and tree kill returning the exit code alone; tools/govkit/steps/unattended_dissolve.py#run_bounded is a variant that adds a Windows job object, which the canonical lacks. tools/unattended/unattended.sh#run_bounded is the shell runner of the same name.
- 2 · searched the Specs line, severity-word and shape-line readers across tools/ · seam · extended: it reads through unfenced_lines and shape_run, and both readers, read_lens_readings and cmd_audit_pins, call the one function. I found no second parser of a report's Specs lines; tier2-review.js only orders the line written.
- 3 · searched the FLOOR_ASSERTIONS, SELFTEST_FLOOR and git blame readers · seam · extended: a sibling of check_plant_tokens under --check, advisory where that one reds. No other tool found compares a floor with the commit that moved its row. The catalogue already names the class, budget-row-not-remeasured-after-added-arms. Its plumbing repeats a parse of git blame --porcelain held by tools/playbook/positional.py#read_line_commits and tools/drift-audit/drift_report.py#_build_blame_dates, both in other kits and with different blame options.
- 4 · read check_symbol_defined, the extract_code block and positional.py; ran a read-only comparison over at most 25 sampled files per language · seam · extended in part: the language profile and the identifier lexer come from extract_code.py, but DEFINITION_SHAPES and read_python_names restate what a definition is. extract_code.py already holds parse_shell_defs, parse_ts_defs and _python_defs for functions and types; _python_defs returns no assigned names, so the seam as it stands does not cover constants. A second copy of the behaviour is tools/playbook/positional.py#read_symbol_defs, dated 2026-11-03, before check_symbol_defined; it answers for py, sh and js and lives in another kit. In the sample, check_symbol_defined accepted all 256 shell and 621 Python names extract_code reported and all but 2 of 335 JavaScript names (`some` and `string` in workflows/unattended-unit.js, cause not traced). It denied 40 of 999 JavaScript names positional.py reported; the three I looked up, LENSES, MAX_VERIFIERS and meta, were comment or string text. (PINNED at 00f4f531.)
- 5 · read derive_write_meet, derive_design_overlaps, plan_streams.py, derive_parallel_step and the shell overlaps; searched every caller · seam · extended: derive_write_meet wraps check_writes_intersect, dated 2026-10-24, and is called by plan_streams.py and derive_parallel_step. The overlap reader does not call it: derive_design_overlaps calls check_writes_intersect directly, over words already filtered by check_meet_path in parse_live_design, so the rule is one and the entry points are two. Second copy: tools/unattended/lib-unattended.sh#overlaps, the dispatcher's shell twin of the containment rule, held to it by the check_overlap_pair arm of tools/check-spec-tokens.test.sh over two rows. That arm does not cover the word filter. tools/run-gates/precommit.py#check_guard_trips is a namesake, one direction only. (PINNED at 00f4f531.)
- 6 · searched every `## ` section reader in Python across tools/ · seam · extended: scan_section_ends walks unfenced_lines, and read_spec_section, read_spec_edges and read_rev_log share it. Second copies: design_lib.py#extract_gates, in the same file, has its own fence-aware GATES_END regex, carried inline by tools/memory-tree/seen_red.py. tools/check-spec-tokens.py#extract_acceptance, carried inline by tools/unattended/fix_keeps.py, ends at any `## ` line, so a heading quoted in a fence cuts the section short there. tools/check-spec-tokens.py#extract_section has the same fence blindness and no caller I could find.

## Establishes

- seam-1 · seam · tools/lib/run_bounded.py :: run_bounded
- seam-2 · seam · tools/memory-tree/tree_lib.py :: unfenced_lines
- seam-3 · seam · tools/memory-tree/shape_run.py :: parse_shape_line
- seam-4 · seam · tools/run-gates/run-selftests.sh :: check_plant_tokens
- seam-5 · seam · tools/memory-tree/extract_code.py :: resolve_lex_profile
- seam-6 · seam · tools/memory-tree/design_lib.py :: check_writes_intersect
- seam-7 · seam · tools/memory-tree/tree_lib.py :: unfenced_lines
- finding-1 · finding · item 1: tools/memory-tree/gotchas.py#run_bounded is a second file-backed bounded runner in the same kit as tools/memory-tree/design_lib.py#run_bounded, outside the parity-gated block
- finding-2 · finding · item 4: tools/memory-tree/tree_lib.py#check_symbol_defined and tools/playbook/positional.py#read_symbol_defs each define what a definition is, beside the definition readers of tools/lib/extract_code.py
- finding-3 · finding · item 6: tools/check-spec-tokens.py#extract_acceptance and its inline copy in tools/unattended/fix_keeps.py end a section at a `## ` line inside a fence, which tools/memory-tree/design_lib.py#scan_section_ends does not
- finding-4 · finding · item 5: tools/unattended/lib-unattended.sh#overlaps is the shell twin of tools/memory-tree/design_lib.py#check_writes_intersect, held to it by two rows in tools/check-spec-tokens.test.sh
- repair-1 · repair · handed=cmd:379a5c6efebc:cfc473e0a2f0 · found=the overlap reader does not ask derive_write_meet; derive_design_overlaps calls check_writes_intersect directly over words check_meet_path already filtered · read=blob:tools/memory-tree/design_lib.py@882fb555f362:1359-1384
