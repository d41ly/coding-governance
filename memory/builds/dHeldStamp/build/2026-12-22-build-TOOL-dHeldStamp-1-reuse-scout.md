# Reuse scout — dHeldStamp

**Serves:** research TOOL-dHeldStamp-1
**Caused-by:** TOOL-dHeldStamp-1

The scout's return over TOOL-dHeldStamp-1's reuse audit, extracted from its transcript by script. Root for every path: the run's worktree `C:/projects/coding-governance/.claude/worktrees/cranky-heyrovsky-24a350/`.

outcome: seam

## Matches
- tools/playbook/positional.py#write_list — a key the working file lacks takes the compare base's count, sha and disposition — the seam to extend in place. It already splits keys into held (keeps count, sha, disposition) or new (1, HEAD sha, `seeded`), and reads HEAD's sha once, only when some key is not held, through LL.read_head_sha. Inside that same `if any(k not in held ...)` guard, add one base read. A key the base holds takes base[k][:2]; only a key in neither the working file nor the base keeps (1, (sha, "seeded")). No new function and no new option.
- tools/memory-tree/ratchet.py#read_base_rows — read the rows at the compare base — call read_base_rows(root, reg, *LL.resolve_compare_base(root)). It returns the base's rows with each site key re-keyed (LL._run_git show + LL._parse_rows(..., ("sha","disposition"), verbatim) + LL._derive_rekeyed_rows with LL.read_renames). When there is no sha, no home at the base, or the home does not parse, it returns (None, why), which is exactly the brief's fallback set. It is the same read run_seed_laundering grades against, so the writer and the ratchet answer one question one way. positional.load_ledger() already puts memory-tree on sys.path through ti.load_memory_tree(), so `import ratchet` resolves there. ratchet.py has no import side effects beyond sys.path and dont_write_bytecode, its main sits behind __main__ (line 1730), and its LL is the same module load_ledger returns. Catch ValueError from read_renames (git diff failure) and from _derive_rekeyed_rows (rename collision), then fall back to HEAD's sha, so the writer refuses nothing new.
- tools/memory-tree/legacy_ledger.py#compare_to_base — precedent for the same primitives and the same fallbacks — do not call it and do not edit it. The block is byte-identical across three kits under a parity gate. Prefer ratchet.read_base_rows over writing a third copy of the chain in positional.py.
- tools/playbook/code_enrich.py#PLANTS — the scratch-repository test of the re-render — add one check_<name>(root) -> list[(name, held, shown)] to PLANTS. It goes through run_population_write, the real entry that calls positional.write_list. run_plant already builds the scratch repo with the code-purpose-pending registration from positional.derive_fixture_ledger([POPULATION]). On the bar it runs under `playbook render selftest`: adopt-playbook.sh --selftest -> code_record.py --selftest -> SELFTEST_MODULES includes code_enrich.py.
- tools/memory-tree/ratchet.py#write_fixture_repo — plant the compare base in a scratch repo — copy its two git calls into the new check, run through gov_tag.run_git: `remote add fx ../no-remote` and `update-ref refs/remotes/fx/main <main's commit>`. A single remote is chosen by resolve_remote's ONLY-remote rule, and the branch defaults to main. Do not import the fixture itself: its kit layout differs from code_enrich's plant.
- tools/playbook/positional.py#run_selftest — considered and rejected for the test — its rows drive gov_tag.py --fixture --plant positional-* subprocesses over a different population (positional-refs and positional-producers), and none of them has a remote or a generated-list re-render.

**Index:** f3807716

seam: tools/playbook/positional.py

evidence:

Population rows:
- seam-1 (write_list re-render) · I ran house_index.py (Index f3807716) and read it whole; its shared libraries list tools/lib/compare_base.py and canonical copies list compare_base_py. I read positional.py 1-232 (write_list 161-180), legacy_ledger.py 405-540, ratchet.py 80-130, 405-425 and 625-700, and tools/lib/compare_base.py. I grepped read_base_rows and resolve_compare_base across tools/*.py, and the write_list( callers. · seam · write_list already has the held-or-new split and a lazy one-shot sha read; ratchet.read_base_rows is the exact base read the seed-laundering leg grades against, with the brief's three fallbacks as its None return.
- seam-2 (scratch-repository test) · I read code_enrich.py 394-586 (run_population_write, PLANT_FILES, the 7 checks, PLANTS, run_plant) and positional.py 784-886 (SELFTEST_ROWS, run_selftest). I traced gate-legs.json -> adopt-playbook.sh 659-667 -> code_record.py SELFTEST_MODULES. I grepped tools for refs/remotes/origin/main and `remote add` fixtures, and read ratchet.py#write_fixture_repo 1097-1114 and resolve_remote.py's ladder. · seam · code_enrich.PLANTS already drives run_population_write -> write_list in a scratch repo on the bar; the tracking ref comes from ratchet's two-line idiom.

Census of code_enrich.PLANTS (7 plants: derive, slot, join, values, refuse, brief, heredoc):
- signature check_<name>(root) -> list[(name, held, shown)]: 7 of 7
- repo built by the shared run_plant: 7 of 7
- state moved with gov_tag.write_commit: 5 of 7
- verbs run in process through run_verb: 6 of 7
- a remote or a tracking ref: 0 of 7, so the new check adds its own and leaves run_plant unchanged.
Outliers: none.

From the bug-class CLI (gotchas.py --for-paths on positional.py and code_enrich.py) and from reading:
- fixture-inherits-ambient-machine-state: run_verb runs in process, so the check must clear GOV_REMOTE and GOV_DEFAULT_BRANCH. gov_tag.run_git strips only GIT_*.
- staged-break-substitutes-a-synthetic-value and fixture-passes-by-finding-nothing: assert main's real commit sha on the row the merge dropped, plus HEAD's sha and seeded on a key the base lacks. The staged break is the old one-line comprehension that stamps (1, (sha, "seeded")) on every unheld key.
- vacuous-any-over-an-empty-input: keep the base read inside the existing any() guard.
- Scope: write_list's other callers inherit the change: positional.py lines 334, 709 and 732, gov_tag.py line 2424, and writing_practice.py line 282.
- splitlines-cuts-a-record-at-a-unicode-break: read_base_rows splits on \n, which is one more reason to reuse it.

Paths: C:/projects/coding-governance/.claude/worktrees/cranky-heyrovsky-24a350/tools/playbook/positional.py, .../tools/memory-tree/ratchet.py, .../tools/memory-tree/legacy_ledger.py, .../tools/playbook/code_enrich.py, .../tools/playbook/code_record.py, .../tools/playbook/adopt-playbook.sh, .../tools/lib/compare_base.py
