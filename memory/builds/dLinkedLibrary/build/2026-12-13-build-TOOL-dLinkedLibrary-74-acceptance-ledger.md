# TOOL-dLinkedLibrary-74 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-74
**Caused-by:** TOOL-dLinkedLibrary-74

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 in the
pass tree cut from `a92696c8e`, each the criterion's own command or a `python -c` probe of the code it
names, every fixture under the system temp directory. Every `New arm:` line of the spec's Gates section is
OWED to the main loop at the close: its red on the staged break named there, then its green. Every line
marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-74
- AC10 — `refile-later-date` — `python tools/memory-tree/reuse_entries.py --fixture --plant refile-later-date` built a scratch build holding a live proposal of part `alpha.1` dated the day before under `TOOL-tFix-2`; `propose` of `alpha.1` under `TOOL-tFix-1` printed `refused · memory/builds/tFix/build/<yesterday>-build-TOOL-tFix-2-reuse-proposal-alpha-1.md proposes part alpha.1 with no disposition · nothing written`, the records and the map unchanged; with a `- **Disposition:**` line appended to that record the same call wrote its record, and the run printed `PASS`. The `seam-call`, `propose`, `accept-unanchored` and `entry` plants printed `PASS` too. OWED: the arm's red, `tools/memory-tree/reuse_entries.py#run_propose` with its record-name test alone, and the `gen_build_index` self-test leg that runs every plant of `tools/memory-tree/reuse_entries.py#PLANTS`.
- AC14 — `ci-census` — `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` printed `held`, every case of `tools/memory-tree/adopt_program.py#FX_CI_STATES` among them; a `python -c` of `tools/memory-tree/adopt_program.py#read_ci_jobs` over `tools/memory-tree/adopt_program.py#FX_CI_TREE`'s GitLab file read `oidc`, keyed `id_tokens:`, as `unreadable credentials id_tokens`, `vault`, keyed `secrets:`, as `unreadable credentials secrets`, `ship` still `unreadable credentials ci_release_token` and `test` still importable; a job named `secrets` read importable and an Azure step keyed `secrets:` was untouched. OWED: the `adopt program selftest` leg and the arm's red, unit 63's variable-reference read alone.
- AC17 — `cp -r` — `grep -n "cp -r" tools/run-gates/kit.toml` printed nothing, and `grep -n '^#.*run-gates\.test\.sh' tools/run-gates/kit.toml` printed the SCOPE paragraph's pointer line, `# run-gates.test.sh in this directory: the harness ships with the kit and the lib directory never`.
- AC22 — `bad-values` — `python tools/codebase-map/dossier_move.py --fixture --plant bad-values` printed `fixture bad-values · PASS`: `apply` and `plan` with a `--build` value and a `--unit` value each ending in a newline exited 2 naming the value's repr, the scratch tree unchanged and no `propose` call made, beside unit 64's `..` and separator values. OWED: the `codebase-map kit selftest` leg, whose `tools/codebase-map/selftest.py#test_dossier_move_fixture` runs every plant of `tools/codebase-map/dossier_move.py#PLANTS`, and the arm's red, `BUILD_SLUG_RE.match` in place of `fullmatch` in `tools/codebase-map/dossier_move.py#check_build_unit`.

## Held rows

Copied from the spec's Scope table, each read at `040f241b8` by the spec's rev-6 and observed by no criterion of this unit; this pass writes nothing for any of them.

- S1 — held — unit 55's ledger observes AC1's red half on the stripped-block copy; unit 55 rev-3 carries unit 66's arm, so no AMENDED answer is owed.
- S2 — goes with unit 54 — unit 54 is WONTDO and wrote no acceptance ledger, so its AC3 has no answer to amend.
- S3 — goes with unit 54 — its AC1 has no ledger, and `tools/check-microformats.sh` spells no `lib/`, so the count it amended reads green.
- S4 — held — unit 43 built the header: `tools/check-microformats.sh` says the gate ships alone and its absent-block refusal names the gov library directory; no line spells `lib/`.
- S5 — goes with units 59 and 68 — the order check and the `derive_row_re` read were never built.
- S6 — goes with unit 59 — the docstring it corrects was never built.
- S7 — held by unit 67 — `tools/memory-tree/gotchas.py#resolve_observed_argv` hands `Popen` the kit's resolved bash.
- S8 — held by unit 67 — the plant names its interpreter by the shlex-quoted `sys.executable`, and a missing pidfile fails the case as an `UNEXPECTED` exception, never as a pass.
- S9 — held — unit 61's ledger compares the two slices piped through `tr -d '\r'`.
- S10 — held — every host of the `run_tree_kill_py` block, `tools/memory-tree/gotchas.py`, `tools/run-gates/regen.py` and `tools/loop/loop_witness.py`, imports `signal` at module level (the spec's F4).
- S11 — goes with unit 57 — `tools/govkit/steps/retire_reuse_lookup.py#derive_paths` images the paths `up` writes.
- S12 — goes with unit 58 — it handled the null conf entry S11 would write, which no image holds.
- S13 — held by unit 64 — unit 64 rev-7 holds its S15 and keeps no AC12, so no AMENDED answer is owed.
- S15 — goes with unit 56 — no inline `region_nth` copy exists under `tools` or `skills` to class as factory.
- S16 — moved to unit 64 — unit 64 rev-7 S13 lands the `set_region` refusal in each `region_py` copy.
- S17 — goes with unit 56 — `tools/run-gates/run-gates.test.sh` reads no `mempause_sh` slice through a region reader.
- S19 — held — `tools/memory-tree/gotchas.py#run_bounded` writes each observed run's output to a `tempfile.TemporaryFile()`, outside the scratch clone (the spec's F4).
- S20 — held — `tools/memory-tree/reuse_entries.py#run_propose` forms the tag from the part's dotted stem, and unit 19's calls write no tag.
- S22 — held — `tools/codebase-map/kit.toml` spells no replay harness, `rank_harness` or `replay-phrases`.
- S23 — held — `python tools/codebase-map/gen_map.py --check` exits 0.
- S24 — held — `tools/run-gates/regen.py#run_command` over `bash -c "sleep 5"` with a bound of one second returned `TIMEOUT` (DERIVED, the spec's rev-6 probe).
- S25 — held, and its `region_nth` half goes with unit 56 — every `# >>> run_tree_kill_py` opener carries `canonical copy: run_tree_kill.py in the gov lib dir`, byte-identical.
- S27 — goes with unit 56 — no `mempause_sh` slice through `region_nth` exists.
- S28 — held — unit 43's refusal names both causes, `malformed: the closer precedes the opener, or a line begins with a marker and is not it` (the spec's F4).
- S29 — goes with unit 57 — it read S11's entry.
