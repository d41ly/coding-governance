# TOOL-dIndexedDesign-46 — the closing review's round 1, the memory-tree half: what was repaired and seen

**Serves:** log TOOL-dIndexedDesign-46
**Caused-by:** TOOL-dIndexedDesign-46

Every observation is the builder's, on 2026-12-27, node d, over this tree with the pass's edits in place. Each RED was seen in a
scratch clone with that one fix taken out, and the arm GREEN again with it put back. The arms of a shell suite were cut out and run
alone, those of a Python selftest by calling the one function; no suite, no slice of one and no gate leg ran.

- M1 — `tools/memory-tree/design_lib.py#run_bounded`, the shared file-backed runner, serves the four calls. A conf whose command sleeps past the bound is
  refused at the bound, by the clock; RED over pipes, the refusal arriving when the command ended. The count of the calls that still
  bound a child through a pipe, per kit, went RED on the same break.
- M2 — `tools/memory-tree/gen_build_index.py#read_audit_default` and `check_placed_audit` each refuse where the loose blob is taken out of the scratch
  repository. RED with the failed `git show` read as no default, and with the unread placed record read as an empty one.
- M3 — `tools/memory-tree/design_lib.py#scan_section_ends`, `extract_gates` in both its copies, and `NON_GOALS_PREFIX`: contract 4 hands every reader a fenced
  `## ` line above four bodies and the title `## 3. Non-goals`. RED for the section readers, for each copy of the Gates walk alone, and
  for the title.
- M4 — `tools/memory-tree/tree_lib.py#check_symbol_defined` over each shape the item lists, each beside a twin that defines nothing. RED on the base for
  every row, and with `ast.AnnAssign` or the `.mjs` to `.tsx` rows out.
- M4, the run over the tree — over the 14490 symbols the base map holds, `tools/memory-tree/tree_lib.py#check_symbol_defined` denies 3,
  and the base denied 12. The three are functions a test suite defines in the middle of a line.
- M5 — `tools/memory-tree/gen_build_index.py#read_blocked_units`: a BLOCKED audit holds the unit its blocker names and covers the other, one with a blocker
  that names no unit holds both, and a folded unit owes a reading of its new revision, which clears it. RED with every pinned unit
  held, with a HIGH item's units taken for a blocker's, and with the tally not asked.
- M8 — `tools/memory-tree/design_lib.py#derive_tally_code`: a tally stored with the playbook kit hidden is a miss once it resolves, and equals
  `derive_whole_tallies`. RED with the mark and the two grammar modules out of the key.
- M9 — `tools/memory-tree/design_lib.py#derive_tag_bundles` over a small repository with a cold tag index prints what `gov_tag.py bundle` prints. RED with no
  lines returned, and with `BUNDLE_TIMEOUT_SECONDS` cut to one second.
- M11 — `position.py --fixture --plant witness-real` runs the shipped `WITNESS_READERS` where each witness holds and where it does not. RED
  with `read_decompose_witness` ignoring the exit code, and with `read_reentry_witness` answering held always.
- M13 — `tools/memory-tree/design_lib.py#scan_boundary_words`: the plant `boundary-root` is a finding, by the CLI and by check 12, and `boundary-key` is none
  and is named on the population line. RED with the absent root file dropped, and with every slashless word graded.
- M14 — the row `build-index selftest` of `tools/run-gates/selftest-budgets.txt` is a PINNED proxy naming each unit's arms; no reading of
  the leg was taken.
- L1 — contract 4 reads `check_chain_fold` and the awk of `print_owner_writes`, both sliced from the driver. RED for each with its
  `[section...]` alternative dropped.
- Leftover of TOOL-dIndexedDesign-15, the closed unit — `plan_streams.py check` over a plan one of whose units closed, its write set
  meeting another's by then, is clean, and a plan naming a unit no spec holds reds. RED with the closed unit read as open, and as absent.
- Leftover of TOOL-dIndexedDesign-15, the context — `plan_streams.py context` prints one `foreign` line per other build with its counts.
- The docstring of `edge_grammar.py` names `carries-clause`, `caused-by` and `implements`, the types whose `pin` reads `clause` in `edges.toml`.

Skipped at its bound: a run of `gov_tag.py bundle` over this repository's own cold index, and one render of the house index.
