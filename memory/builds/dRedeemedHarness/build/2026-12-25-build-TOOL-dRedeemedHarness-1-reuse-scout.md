**Serves:** research TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11
**Caused-by:** TOOL-dRedeemedHarness-1
**Answers:** memory/builds/dRedeemedHarness/prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-1-2-reuse-scout.md task-sha=1e32d62ffd60

# Reuse scout: dRedeemedHarness's eleven units, its return

The return of the gov-reuse-scout dispatched from `memory/builds/dRedeemedHarness/prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-1-2-reuse-scout.md`, run direct/a80385349e0a4198e, extracted from its transcript by script. It ran after the build and its closing review, before the landing, so it shaped no spec: its findings are asks.

**outcome:** seam
**seam:** `tools/lib/read_open.py`
**Index:** c3dfc4cb

## Matches

- tools/lib/read_open.py — deciding which `open` audit event is a read, and of which file (`derive_kit_files`, unit 1) — carry its gated `read_open_py` block instead of the hand-written `note_open`. The policy checker and the spec-token checker already do.
- tools/unattended/landing_run.py#write_kit_files — copying every tracked file of a sibling kit into a fixture (the `--whole` branch of `seed_fixture_kits`, unit 1) — a partial match in the same kit. Extract one lister if a third caller appears.
- tools/workflows/tier2-review.test.sh#scanAgentCalls — finding the end of a `runWithRetries(` call in JavaScript text (`readCall`, unit 6) — a partial match. It is local to another suite, so reuse means moving it to a shared file first.


## Evidence

No built helper duplicates an older helper whole. I found three partial duplicates (F1 to F3) and two related problems (F4, F5). None breaks behaviour today, and I see no reason here to hold the landing. That call is yours.

**The four you named**
1. **`seed_fixture_kits`**: `none-fits` as a whole; two parts overlap older code (F1, F2).
2. **`read_row_ids`**: `none-fits`. It is `row_ids_of` moved out of `unattended.sh`. The old definition is gone and every caller uses the new name.
3. **`read_owner_stop`**: `none-fits`. It replaced two private readings of the same row, one in the verdict and one in check 2. Both now call it.
4. **`write_ready_spec`**: `none-fits`. No earlier function wrote this file, but eight inline copies of its exact output remain (F4).

**Findings**
- **F1, low.** `tools/unattended/fixture-kits.sh#derive_kit_files` (its `note_open`) re-implements `tools/lib/read_open.py#derive_read_path`.
  - That file says reads are to be "judged by one rule, never two". Unit 1's section 10 does not weigh it.
  - I ran both filters over the memory-tree, policy and loop reads. The file lists were identical, so this is a drift risk, not a bug.
  - The block has an apostrophe in a comment, so it cannot be pasted into the current single-quoted `python -c` string. A quoted heredoc would work.
  - `tools/run-gates/py_reads.py#render_trace_hook` also records opens plus loaded modules. It is built as a `sitecustomize` for a traced leg in another kit, so it does not fit as it is.
- **F2, low.** `seed_fixture_kits --whole` overlaps `tools/unattended/landing_run.py#write_kit_files` and `tools/runtime/lifecycle_fixture.py#write_kit_copies`.
  - Both are older, and both copy a kit's tracked files into a fixture.
  - Neither is a drop-in: they are Python, use fixed kit lists, keep the install path and do not drop the suites. `--whole` has one suite caller, `cross-component.test.sh`.
- **F3, low.** `readCall` in `tools/workflows/unattended-build.test.sh` repeats the bracket walk in `tools/workflows/tier2-review.test.sh#scanAgentCalls`. The older one returns only the options argument, and `readCall` needs the whole call.
- **F4, low.** The comment on `write_ready_spec` says it is "the one writer every fixture spec meant READY goes through". That is not true.
  - `tools/unattended/unattended.test.sh` still prints the same bytes by hand at lines 8091, 8229, 8290, 11554, 19932, 20749, 21216 and 25711.
  - Line 8663 is the same body with an `order` tail, which the third argument already covers.
  - The fix is to call the helper at those lines or narrow the comment.
- **F5, note.** `.githooks/pre-push.test.sh#write_policy_kit` (TOOL-dSteadyBar-5) also derives the policy kit's file list, from import lines plus `*.toml`.
  - It was not in unit 1's history and arrived with the later merge from main, so unit 1 did not miss it.
  - The tree now holds two derivations of one list.

**Candidates checked and cleared for `seed_fixture_kits`**
- `seed_slug_grammar` and both `seed_driver_kit` functions copy every `*.py` of the memory-tree kit. That brings in `gov_record.py`, `build_records.py` and `gen_build_index.py`. The driver looks up all three and behaves differently when they are present, so unit 1's stated reason holds.
- `write_kits` in `straggler-guard.test.sh` copies the whole memory-tree and lib kits, with the same effect.
- `derive_module_closure` in `import_walk.py` skips computed imports by its own docstring, so it cannot see `load_sibling`.

### Rows

Unit 1
- seed_fixture_kits · read all listed kit copiers · none-fits · whole job is new; `--whole` overlaps (F2)
- derive_kit_files · read `read_open.py`, `py_reads.py`, `import_walk.py`; ran the comparison · seam · event filter exists in `tools/lib/read_open.py` (F1)
- load_fixture_home · read body · none-fits · thin wrapper that calls the existing `resolve_kit_dir` and `resolve_position_engine`
- print_fixture_refusal · read body · none-fits · one-line message printer for this file

Unit 3
- read_row_ids · old body, all callers, first-id search · none-fits · a move; `_ids_of` and `unit_ids_of` take every id on a row, a different question
- read_owner_stop · unit diffs, verdict and check 2 · none-fits · merged two inline readers
- check_stop_path · unit diffs · none-fits · lifted from the `--owner-stop` writer, which now calls it
- read_round_dates · searched `blame` and date readers · none-fits · `read_first_commit_date` dates a file; the `positional.py` and `drift_report.py` blame readers are Python in other kits
- scan_chain_rounds · unit diff · none-fits · the inline awk of check 2, moved and extended; old copy gone
- check_witness_sha · read callers of `check_derived_landed` · none-fits · calls the existing `check_rev` and `check_derived_landed`
- scan_rescope_gaps · unit diff · none-fits · replaces check 24's two inline loops
- add_chain_row · read body and `write_round_fixture` · none-fits · split out of `write_round_fixture`, which calls it
- write_second_run_round · read body · none-fits · composes existing `mkdisp`, `write_rot_archive` and `write_rot_commit`

Unit 4
- build_closable_run · searched `keepalive-reaped` fixtures · none-fits · the other suites edit their own records and share no file with this one
- measure_suite_legs · searched leg-manifest readers · none-fits · replaces an inline grep; the `govkit/selftest.py` predicate is inline and asks about any suite

Unit 7
- write_pinned_driver · searched `KIT_DIR` cuts and driver copies · none-fits · replaces three hand-made cuts and uses the existing `mutate`

Unit 9
- write_ready_spec · compared `build_specced_tree`, `write_cs_spec`, `write_rc_tree` and all inline specs · none-fits · no earlier function, but eight exact inline copies remain (F4)

Unit 10
- write_generator_stub · searched stub generators · none-fits · replaces two inline stubs; the held-ask stub answers only `tRun` with three keys and sits at a different path

Units with no listed function
- unit 2 · commit definitions · none-fits · no new function
- unit 5 · commit diff · none-fits · one `export PYTHONDONTWRITEBYTECODE=1`, an existing idiom
- unit 6 · commit definitions · seam · three new functions the list missed: `readCall` overlaps `scanAgentCalls` (F3); I found no older equivalent of `readConst` or `readUnit`
- unit 8 · commit definitions · none-fits · extends `write_writer_binding`
- unit 11 · commit definitions · none-fits · no new function

**Not checked:** I ran no suites. The searches were by name and concept, so an equivalent under unrelated wording could be missed. I did not trace small awk or Python functions nested inside the helpers separately.

## Return

```json
{"outcome":"seam","matches":"- tools/lib/read_open.py — which open audit event is a read (derive_kit_files) — carry its read_open_py block in place of note_open\n- tools/unattended/landing_run.py#write_kit_files — copying a kit's tracked files into a fixture (seed_fixture_kits --whole) — partial; extract one lister at the next caller\n- tools/workflows/tier2-review.test.sh#scanAgentCalls — finding the end of a runWithRetries call (readCall) — partial; needs a shared file first","index":"**Index:** c3dfc4cb","seam":"tools/lib/read_open.py","evidence":"No whole duplicate among the listed helpers; three partial overlaps, one untrue comment with eight inline copies, one parallel derivation merged from main. Per-member rows are in the Rows section of this report. The read_open filter and derive_kit_files gave identical lists for memory-tree, policy and loop. No suite was run.","establishes":["f1 · finding · tools/unattended/fixture-kits.sh#derive_kit_files hand-writes the read filter tools/lib/read_open.py#derive_read_path already owns; output is identical today","f2 · finding · tools/unattended/fixture-kits.sh#seed_fixture_kits --whole partly repeats tools/unattended/landing_run.py#write_kit_files and tools/runtime/lifecycle_fixture.py#write_kit_copies","f3 · finding · tools/workflows/unattended-build.test.sh#readCall partly repeats tools/workflows/tier2-review.test.sh#scanAgentCalls","f4 · finding · tools/unattended/unattended.test.sh#write_ready_spec claims to be the one READY writer while eight exact inline copies remain at lines 8091, 8229, 8290, 11554, 19932, 20749, 21216 and 25711","f5 · finding · .githooks/pre-push.test.sh#write_policy_kit, merged from main after unit 1, derives the same policy kit file list as tools/unattended/fixture-kits.sh#derive_kit_files","r1 · repair · handed=blob:memory/builds/dRedeemedHarness/prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-1-2-reuse-scout.md@d25983b55fde:679-679 · found=unit 6 added readCall, readConst and readUnit, which the list says it did not · read=blob:tools/workflows/unattended-build.test.sh@40bd44afa909:3861-3884"]}
```
