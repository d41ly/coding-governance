# TOOL-dLinkedLibrary-64 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-64
**Caused-by:** TOOL-dLinkedLibrary-64

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-13 in the
pass tree cut from `040f241b8`, each the criterion's own command or a `python -c` probe of the code it
names, every fixture under the system temp directory. Every `New arm:` line of the spec's Gates section is
OWED to the main loop at the close: its red on the staged break named there, then its green. Every line
marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-64
- AC2 — `accept-unanchored` — `python tools/memory-tree/reuse_entries.py --fixture --plant accept-unanchored` printed `refused · anchor not in the tree — accepting it reds the annotations leg until the line is written: gov:feature feature.uploader` with the record unmarked, then accepted the proposal whose anchor `src/carried.py` carries with no flag, then accepted `uploader` under `--anchor-absent-ok`, and printed `PASS`. The `accept-unproven`, `propose`, `reject` and `entry` plants printed `PASS` too, and the annotations plants `proposed-unanchored`, `accepted-unanchored`, `feature-joined`, `entry-no-anchor`, `feature-no-entry` and `feature-twice` printed the lines `check_feature_anchors` printed before `annotations.py#derive_unanchored` was lifted out of it. OWED: the arm's red, `run_accept` with the `derive_unanchored` call skipped, and the `gen_build_index` self-test leg that runs every plant.
- AC3 — `TOOL-dLinkedLibrary-64` — `grep -n` over `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-53-acceptance-ledger.md` printed one re-observation line for each of AC1, AC3 and AC8, each dated 2026-12-13 and naming S4, written from this pass tree, which holds 52's merge `a1f8160a2` (DERIVED, `git merge-base --is-ancestor`).
- AC4 — `TOOL-dLinkedLibrary-37-spec-audit#8` — `grep -n` over `memory/gotchas/amendment-leaves-its-other-half-standing.md` printed its `from:` line, and its `## Where it bit` gained the paragraph on unit 40's ledger-answer repair of unit 23.
- AC7 — `ci-census` — `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` read `ungranted`, which runs `gh pr merge` with no `permissions:` key, `refused: no permissions block — default token grant unknown`, `bracketed`, reading `secrets['NPM_TOKEN']`, `refused: secrets.npm_token`, `inherited`, keyed `secrets: inherit`, `refused: secrets inherit`, and the plain `test` job `importable`, and printed `held`; the `census` plant, whose `test` job now grants `contents: read`, printed `held` too. OWED: the arm's red, unit 51's grant rule alone in `read_ci_jobs`.
- AC9 — `find_block` — a `python -c` in `tools/govkit` over a text whose only open and close lines carry a trailing tab: `find_block` raised `Refusal` naming the line as `a malformed marker`, `write_block` raised the same, and a text with no marker line still returned None. OWED: the `govkit selftest` leg running `check_malformed_only_block`, and its red, `find_block`'s exact-match test through `check_marker_line`.
- AC10 — `set_region` — a probe exec'd the `region_py` block of `tools/lib/region.py` and of each copy `git grep -l '^# >>> region_py' -- tools skills` lists, 9 files (DERIVED, that listing at the pass), and each `set_region` raised `RegionError` under the rule `body`, its message opening `body line`, over `<open>\t`, `<open>x` and `<open>`, and wrote a plain body. OWED: the `marker contracts` leg's two new body cases and their red, `set_region`'s marker-only body test, and the `python resolver (behaviour + inline parity + idiom ban)` leg's byte parity of the copies.
- AC11 — `bad-values` — `python tools/codebase-map/dossier_move.py --fixture` printed `fixture bad-values · PASS` beside every other plant's `PASS`: `apply` and `plan` with `--build ..` and with `--unit TOOL-tFixture-1/../y` each exited 2 naming the value, the scratch map unchanged and no `propose` call made. At gov's root `python tools/codebase-map/dossier_move.py plan --build .. --unit TOOL-dLinkedLibrary-64` exited 2 printing `--build '..' is no build slug under this tree's slug grammar`, and the same `plan` with `--build dLinkedLibrary` exited 0. OWED: the `codebase-map kit selftest` leg, which runs every plant of `dossier_move.PLANTS`, and the arm's red, an unvalidated join.
- AC14 — `derive_observe_verdict` — a `python -c` in `tools/memory-tree` printed `('unobservable', 'clean past 2s')` and then `('unobservable', 'past 2s')`. OWED: the `gotchas selftest` leg's `observe-clean-hang` arm and its red, the single `past <n>s` spelling.

## Held rows

Copied from the spec's section 2 table, each held at `4f7382255` by the unit or file it names and observed by no criterion of this unit.

- S1 — held — unit 48's cases run in `tools/memory-tree/annotations.py#run_selftest`, and `tools/memory-tree/annotations.py#main` parses `--fixture --plant` once, over `tools/memory-tree/annotations.py#derive_plants`.
- S3 — held — `TOOL-dLinkedLibrary-39` at its rev-3 has no AC4, so no ledger answer is owed.
- S6 — held — `tools/memory-tree/gotchas.py#resolve_observed_argv` (`TOOL-dLinkedLibrary-67`) resolves a leading `bash` and `python3`, its `observe-resolves` self-test arm reds with the call gone, and this pass lands no `resolve_bash` call of its own: the line `TOOL-dLinkedLibrary-86` S19 reads.
- S7 — held — 52's S39 is HELD by `TOOL-dLinkedLibrary-19`, whose skip is `tools/codebase-map/dossier_move.py#read_seams`; no proposal record is tracked and `propose` refuses under `tools/memory-tree/reuse_entries.py#ASK_F1`, so nothing is re-filed.
- S8 — held — the dossiers' seam paragraphs wait on S7's ask: `dossier_move.py plan --build dLinkedLibrary --unit TOOL-dLinkedLibrary-64` listed 87 seams to propose (DERIVED, this pass's run), none proposed.
- S10 — held — `tools/memory-tree/kit.toml`'s `adopt program selftest` guard holds `{kit}/`, `{prefix}/playbook/` and `{prefix}/policy/`.
- S11 — held — no `code record selftest` leg exists, and the `playbook render selftest` leg guards `{prefix}/policy/` in `tools/playbook/kit.toml`.
- S15 — held — 52's AC16 at its close and its S33 to S36 dossier rows hold, and `tools/run-gates/ceiling-evidence.txt` is the runner's to write.
- S16 — held — `region.py --census` names each exclusion by its why, and `tools/lib/region.py` names no third arm.
- S18 — held — `tools/drift-audit/drift_report.py` holds no `<!-- gen:` constant the census reads, and unit 43's ledger AC1 line reconciles the census with its table.
- S19 — held — `tools/codebase-map/kit.toml` names neither `rank_harness` nor `replay-phrases`; 52's S41 is HELD by `TOOL-dLinkedLibrary-3`.
- S20 — held — S10's declaration is spelled in descriptor tokens, and S11 has none to spell.
- S21 — held — `help/annotations.md`'s `markers` bullet and `tools/memory-tree/README.md`'s registry paragraph state `not installed` and red only on an owned row.
- S22 — held — `python tools/codebase-map/gen_map.py --check` exited 0 at `4f7382255`, `CARDS.md` among its renders; this pass's map is the main loop's to re-check.
- S23 — held — 52 built its S44: `.codebase-map.conf` and `tools/codebase-map/.codebase-map.conf.example` carry no `HOUSE_INDEX_` key.
