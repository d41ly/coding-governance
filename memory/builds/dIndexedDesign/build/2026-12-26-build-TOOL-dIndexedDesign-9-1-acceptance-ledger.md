# TOOL-dIndexedDesign-9 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-9
**Caused-by:** TOOL-dIndexedDesign-9

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `5d8f444b81` with the pass's edits
and renders in place. Scratch files and repositories stood outside the tree.

**Evidences:** TOOL-dIndexedDesign-9
- AC1 — `python tools/memory-tree/design_lib.py --section section.open-questions` — the four scratch specs each printed
  the F1 line and no rev line, exit 0; the spec tagging the title as gates printed `has no section.open-questions section`,
  exit 1.
- AC2 — `design_lib.py --section section.gates` — printed the first unfenced heading's body, the CR heading's, and neither
  the fenced text nor the later duplicate's.
- AC3 — `SPEC_TAGS_CUTOFF=2026-11-01` — the engine over the suite arm's own scratch tree: the tagged pair past the date clean,
  the numbered pair and both mixed specs red naming the canon, the tagged pair before it red; key blank, the reverse.
  With the date test held at false in a copy of the engine the arm printed five failures.
  Note, TOOL-dIndexedDesign-38 S33: `SPEC_TAGS_CUTOFF` stays blank past this build, until the arming ask of TOOL-dIndexedDesign-7 is answered.
- AC4 — `check-memory-hygiene.sh --only 12` — the five planted findings printed for the numbered copy and for the tagged
  one. With the tag cut from two sites in a copy, the arm named both on the tagged copy alone.
- AC5 — `plan_state` — sliced and sourced: `FORKED` on the tagged Tier-1 spec, `READY` with the item resolved, and
  `read_consumes_from` printed the edge's id.
- AC6 — `python -c "import model; print(model.extract_open_questions(open(p).read()))"` — the F1 line for the numbered and
  the tagged Tier-1 spec, the rev line for neither.
- AC7 — `x.md:AC2` — it and `x.md:section 5` read `section.acceptance` over the Tier-1 subject, and `x.md:[section.scope] S5`
  read `section.scope`; the adapter's inline arms all passed in process, and two failed with `ITEM_SECTIONS` mapped by number.
  The flag's own run, the factory's git-reading arms with it, is owed to the close.
  Note, TOOL-dIndexedDesign-38 S34: a direct probe answers this criterion, both `x.md:AC2` and `x.md:section 5` reading `section.acceptance`; the flag's
  own run is the close's.
- AC8 — `check-spec-tokens.py` — its `main` called in process from a scratch repository printed the same leg and path lines
  for the pair; the other readers agreed on every row of the contract's table; both `diff` calls printed nothing.
- AC9 — `python tools/memory-tree/gen_build_index.py --new-spec tFix-1 --tier 1` — run as `TOOL-tFix-1`: under the set key
  every heading tagged on both tiers, and with the key blank today's numbered headings.
- AC10 — `grep -nE "sections?[- ][0-9]" tools/workflows/lenses.toml` — nothing; the four units hold no section number and
  the tags `[section.scope]`, `[section.gates]` and `[section.reuse-audit]`; the render, run again, printed `wrote 0 of`.
- AC11 — `check-memory-hygiene.sh --only 12` — contract 4's lines run alone from the harness's bytes: every reader agreed on
  every row; with `plan_state`'s Open questions literal staged back to an ordinal, it misread the Tier-1 row, and with the
  fence test cut, `read_consumes_from` read the fenced one.
- AC12 — `grep -n "SPEC_TAGS_CUTOFF" tools/memory-tree/SPEC-TEMPLATE.template.md` — the section and the rule stand in it and
  in its render, which the kit's own renderer wrote.
  Note, TOOL-dIndexedDesign-38 S37: `grep -n "SPEC_TAGS_CUTOFF" tools/memory-tree/SPEC-TEMPLATE.template.md` stands whole on the criterion's first line.
- AC13 — `read_section_tag` — `section.acceptance` for both forms and None for the mismatched one; `check_spec_sections`
  printed no finding over the registry and one naming `section.acceptance-criteria` with that tag staged back. The
  `record_kinds.py --check` run itself is a gate leg, owed to the close.

Over every tracked spec, the engine's check 12, `plan_state`, `read_consumes_from`, `read_rev_log`, `read_spec_edges` and the
two section slices gave the verdicts they gave at base. `extract_open_questions` moved on Tier-1 specs alone, and
`read_seam_finding` now reads a Reuse audit that is not the tenth section.

One suite ran by mistake: `marker-contract.test.sh`, handed a help flag it does not read, before contract 4 was written; it
passed. The slow suites and the legs of the spec's Gates section did not run.
