# DEPL-dBlankedReceipt-4 acceptance ledger

**Serves:** log DEPL-dBlankedReceipt-4
**Made-by:** lease-dBlankedReceipt
**Caused-by:** DEPL-dBlankedReceipt-4

The gov-builder pass over base `a5cc06df7`. `K` and the `python -` probes were run as §6 spells them,
from the worktree root; `FIX` was `$TEMP/dbr4`, holding the `del` worktree of the base with
`tools/check-kit-placeholders.py` removed. The unit adds two suite arms in `tools/govkit/selftest.py`,
the staged breaks in `check_descriptor_key_arms` and `check_selftest_guard_inputs`; their RED-first
observation, their seen-red lines and the suite's run are the main loop's, at the close.

Both arms were also called in process over a scratch gov copy, `$TEMP/dbr4/gc`, a copy of the tree,
with `run_selfcheck` stubbed: every check of `check_descriptor_key_arms` held, the moved-aside
`check-kit-placeholders.py` was restored byte-identically, and `FAILURES` stayed empty. With the leg
factory loaded from that copy only and `GOV_COPIES` holding it, `check_selftest_guard_inputs` printed
`ok` on its six checks, its `regen.py` liveness met through the copy's root. `add_leg_reader` was
probed over a scratch gov shaped as the subject ratchet's with a `[[gate_leg]]` row carrying
`reads.paths`: arm 3e's function printed six `leg_factory.py does not exist` findings without the
helper and none with it; with `leg_factory.py` alone copied it printed five `product_tests.py`
findings, so the helper copies every reader `DESCRIPTOR_KEYS` cites under run-gates (deviation 8).
That no other selfcheck arm changes its verdict over the four scratch govs, and the full run's
loaded set against the widened guard, are owed to the close's suite run.

**Evidences:** DEPL-dBlankedReceipt-4
- AC1 — `K . adopt argv '{prefix}/no-such-kit/x.py'` — printed one finding, `DESCRIPTOR_KEYS table adopt key 'argv': its reader tools/no-such-kit/x.py does not exist`, and `graded 3518 ungraded []`
- AC2 — `K "$FIX/del"` — printed the `why_no_adopter` and `placeholders` findings, each naming `tools/check-kit-placeholders.py` and ending `does not exist`, and `graded 3518 ungraded []`
- AC3 — `K "$FIX/del" files direction '{prefix}/check-kit-placeholders.py'` — printed AC2's two findings and a third for `table files key 'direction'`, and `graded 3518 ungraded []`
- AC4 — `K . files direction '{prefix}/no-such-kit/x.py'` — printed no finding and `graded 3518 ungraded ['tools/no-such-kit/x.py']`
- AC5 — `K .` — printed no finding and `graded 3518 ungraded []`; `grep -n "no registry row names"` printed the arm 3e note line, and no line holds `of a kit absent from this tree`
- AC6 — `python -` over a deep copy of `settings-merge` with top-level `gaurd = {"argv": [], "why": "x"}` — printed `1` and `entry 'settings-merge' table <top>: undeclared key 'gaurd'`
- AC7 — `python -` calling `add_leg_reader` on `$FIX/alr` — printed `True` for the copied `leg_factory.py` and a row opening `[[exempt]]` naming `{prefix}/run-gates`; `grep -c "add_leg_reader("` printed `5`, the definition and the four builders of §4, and a listing of every `[[gate_leg]]` plant in `selftest.py` found no further builder whose tree a selfcheck run grades
- AC8 — `python -` over the `#:` block above `DESCRIPTOR_KEYS: dict` — printed `True` for `STEP_KEYS`, `OUTCOME_PROBE_KEYS`, `FORK_RULE_KEYS` and `descriptor walk`, and `False` for `never in this declaration`
- AC9 — `git grep -n -E 'kit\.toml' -- 'tools/*.py' 'tools/**/*.py' 'tools/*.sh' 'tools/**/*.sh' 'tools/*.js' 'tools/**/*.js' | grep -E 'write_text|write_bytes|\.write\(|open\([^)]*, *.[wa]'` printed 66 lines in 13 files (DERIVED by the grep on this line), each a fixture descriptor written into a temporary tree by an in-module self-test, `tools/govkit/selftest.py`, `tools/govkit/matrix.py` or the govkit fixtures; `git grep -n -E 'render_row_after\(' -- tools | grep -v 'def render_row_after'` printed 10 call sites, all in `tools/loop/factories.py`, of which three write a kit descriptor: `write_command` (`[[command]]`: `verb`, `run`), `write_hook` (`[[files]]`: `include`, `role`, `to`) and `write_hand_plant` case `command-hand` (`[[command]]`: `verb`, `run`); the other seven write `scenarios.toml`, the roles kit's `workflows.toml`, `loop.toml` or the policy catalogue; the `python -` probe of `DESCRIPTOR_KEYS["command"]` and `["files"]` printed `True`, so no hit writes an undeclared key and this discharges spec 2 §4's UNVERIFIED writers line
- AC10 — the preamble's `sorted(st.scan_literal_inputs(src))` — printed 51 paths holding `tools/drift-audit/kit.toml`, `tools/workflows/kit.toml`, `tools/unattended/kit.toml`, `tools/memory-tree/tree_lib.py` and `.githooks/pre-push`; the two-line string printed `['a/b', 'tools/lexicon/lexicon.py']`
- AC11 — the preamble after `derive_catalog_gaps`, the leg factory's `render_rows` and `load_kit_roster` — the loaded set held `regen.py`, `product_tests.py`, `resolve_remote.py` and `id_grammar.py`, and the misses printed `[]`; against the guard before the widening the same probe printed 36 misses, §4's census of 39 less `precommit.py`, `held_halves.py` and `profile_bar.py`, which S9's own load registers
- AC12 — the AC12 probe — printed `['tools/drift-audit/kit.toml', 'tools/run-gates/regen.py']`, `{'tools/run-gates/x.py'}` and `set()`
- AC13 — `leg_factory.py --check` printed `fresh · 234 legs, the manifest is what --write renders`; the `ast` probe printed `1` and `1`; `grep -n "check_selftest_guard_inputs" tools/govkit/registry.toml` printed the guard's comment line
- AC14 — `grep -c "either table does not declare"` and `grep -c "each reader catalog it lists"` over `govkit.py` each printed `1`; `grep -n "only once its row is added" WIRE-INTO-PROJECT.md` printed line 234 of the descriptor-authoring paragraph; the `git grep` for the two old phrasings printed nothing
- seen-red — `govkit selftest` — red `5513ab01a` — green `5513ab01a` — `check_descriptor_key_arms`, by direct check over a scratch gov copy without `memory/builds/`: with the skip restored to the kit-directory test the AC1, AC2 and AC3 checks failed; with the undeclared-key continue cut the AC6 check failed
- seen-red — `govkit selftest` — red `5513ab01a` — green `5513ab01a` — `check_selftest_guard_inputs`, by direct check over a scratch gov copy without `memory/builds/`: with the leg's guard of 731f3499 two checks failed, the inputs outside it named
