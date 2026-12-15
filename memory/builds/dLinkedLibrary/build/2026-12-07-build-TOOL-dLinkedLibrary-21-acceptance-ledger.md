# TOOL-dLinkedLibrary-21 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-21
**Caused-by:** TOOL-dLinkedLibrary-21

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. Its probes ran on
2026-12-07 from base `20f615f33b04f44b1293a1aa29783c8a4ff414a7`, at spec rev-5: one scratch probe that imports
`tools/playbook/code_record.py`, writes the stub text `tools/playbook/code_record.py#run_selftest` writes (cut from
the module's own source) behind a `.cmd` shim on a private `PATH`, and derives a fixture repository under
`%TEMP%/cr21`, removed after. This node has no ctags. Every line marked OWED is the main loop's at the close, as are
the legs of the spec's Gates section, the `New arm:` arm's seen-red line, and the kit version the lander mints.

**Evidences:** TOOL-dLinkedLibrary-21
- AC1 — `ctags exuberant` — the stub staged to answer `Exuberant Ctags 5.8, Copyright`, then an empty answer that exits non-zero, each made `tools/playbook/code_record.py#read_code_config` raise naming `memory.code-languages` and saying the binary `is not Universal Ctags`, the second naming the exit code (DERIVED by the probe). The arms `ctags exuberant` and `ctags version fails` hold the same over `--check`. OWED: the `--selftest` run of the arms and the `New arm:` seen-red line.
- AC2 — `ctags overloads` — canned tags for `b.java`, listed out of line order, gave the `code_row` keys `b.java::Shop`, `b.java::Shop.add`, `b.java::Shop.add#2` and `b.java::Shop.add#3` in line order (DERIVED by the probe, through `tools/playbook/code_record.py#read_ctags_defs`). OWED: the `--selftest` run and the seen-red line.
- AC3 — `ctags no end` — a `c.rs` tag for `main` with no `end` gave one row whose `end_line` equals its `line` and whose hash equals `tools/playbook/extract_code.py#derive_range_hash` over that one line (DERIVED by the probe). OWED: the `--selftest` run.
- AC4 — `ctags anchors` — under `ctags`, with `d.py`'s `main` tagged `entry`, `code_edge` held the `calls` edge from `d.py::entry` to `d.py::helper` (DERIVED by the probe, through `tools/playbook/code_record.py#extract_facts`); the arm `builtin none` reads `code_meta`'s `languages` as `python,shell,javascript,none:go` under `builtin` and `python,shell,javascript,ctags` once the value is `builtin+ctags` (DERIVED by the probe, through `tools/playbook/code_record.py#build_derivation`). OWED: the `--selftest` run and the seen-red line.
- AC5 — `ctags options` — with `.ctags.d/extra.ctags` committed and `CTAGS` and `ETAGS` set, the stub's log held the `--version` spawn and one run whose argv opens `--options=NONE`, whose working directory is a scratch directory outside the repository, and to which neither variable reached (DERIVED by the probe). OWED: the `--selftest` run and the seen-red line.
- AC6 — `builtin+ctags` — `grep -n "builtin+ctags" code-languages.md` in `help/` found the page, which names the three values, the stop on a missing or non-Universal ctags, and `none:<ext>`; `grep -n "code-languages.md" help/README.md tools/playbook/README.md` found the line in both (DERIVED by the criterion's own commands). `tools/govkit/docs_leg.py#check_page_links` found no broken link or fragment on the page and `tools/govkit/docs_leg.py#read_page_commands` no page command. OWED: the `docs` leg.

No function name was minted, and `python tools/lexicon/lexicon.py --check` printed `lexicon OK`. `python tools/codebase-map/gen_map.py --write` rewrote no generated file.
