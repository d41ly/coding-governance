# Reuse scout — TOOL-dEarlyRed-5, its return

**Serves:** research TOOL-dEarlyRed-5
**Caused-by:** TOOL-dEarlyRed-5
**Answers:** memory/builds/dEarlyRed/prompts/2026-12-19-prompt-TOOL-dEarlyRed-5-4-reuse-scout.md task-sha=be9b57fa2f3a

The return of the gov-reuse-scout dispatched from
`memory/builds/dEarlyRed/prompts/2026-12-19-prompt-TOOL-dEarlyRed-5-4-reuse-scout.md`, run
direct/ab5898bc2aba3a4f8. It ran at the close, after the unit was built, so it reports duplicates and
informed no design. Its line citations are pinned and its field labels are headings; nothing else is changed.
The duplicates it found are filed as TOOL-dEarlyRed-14.

outcome: seam

Short answer:
- **Verdict cache:** it extends `derive_attribution` and the run record, and no existing store could hold it whole. Inside it, four pieces repeat code this house already has, one of them in the same kit.
- **Aged-directory removal:** it repeats a seam. It calls the canonical `remove_tree`, but the prune policy around it is a further copy of `HistoryStore.remove_aged`.


## Matches

Behaviour 1, the attribution verdict cache and its caller
- `tools/run-gates/run-gates.sh#derive_attribution` — where a cached verdict replaces the R run — EXTENDED. The read sits after KF3 and the comparator rule and before `add_attr_worktree`.
- `tools/run-gates/run-gates.sh` run record (`<git-dir>/gate-run/<run>/`: `header`, `<i>.leg`, redacted `<i>.out`) — source of each leg's status, rc and output — EXTENDED. The writer captures nothing new.
- `tools/run-gates/run-gates.sh` `rowhashes[$i]` — row identity in the key — EXTENDED. The held-tier last-run records use the same value.
- `tools/run-gates/lib-attribute.sh#write_normaliser` — normalising the cached output over its own root — EXTENDED, by a call.
- `tools/run-gates/held_halves.py#write_replace` — write through a temp file, then replace — DUPLICATE, same kit. `tools/run-gates/attr_cache.py@678e4c65:187`, `write_replaced`, re-implements it. The docstring of `write_replace` calls it "the kit's one temp-then-replace writer", and `measure_legs.py#write_atomic` imports it. Fix: import `held_halves` and drop the copy.
- `tools/run-gates/run-gates.sh#derive_attribution`, its own R-run tail (empty-body guards, `cmp`, `sort -u`/`comm` counts) — rule 5's comparison — DUPLICATE. The cached branch spells the guards, byte comparison and MIXED counts a second time in the same function. Fix: extract one compare helper that takes the two sets and the wording.
- `tools/run-gates/verdict_flow.py#read_leg_attempts` — reading status and rc from `.leg` rows, retries included — PARTIAL DUPLICATE. `attr_cache.py#read_leg_row` parses the same row; it differs in being by index, preferring the retry, and checking the status word.
- `tools/drift-audit/drift_report.py#read_git_dirs` — the common dir, then each `worktrees/*` in sorted order — PARTIAL DUPLICATE. `attr_cache.py#resolve_run_record` walks the same layout. It is in another kit, so sharing it needs a canonical block; run-gates.sh also globs the layout in its tail and verdict sweeps.
- `tools/lib/history_store.py#HistoryStore` (with `write_staged`, `derive_key`, `parse_item`) — sharded, versioned, sha256-keyed verdict store in the git common dir, where a bad item is a miss — NEAREST STORE, NOT A DROP-IN. It is keyed by leg, code digest and fields, holds one text body, and has no per-sha directory, `.out` sibling or run-record binding.
- `tools/run-gates/run-gates.sh` reuse cache, `<common dir>/gate-cache/` (inline writer, tools/run-gates/run-gates.sh@678e4c65:6380) — per-leg verdicts from clean, unmoved bars — NEAREST IN KIT, DOES NOT FIT. It stores only `ok`, keyed by inputs, and attribution needs reds. The new caller repeats its clean/unmoved gate and its skip-word list.
- `<common dir>/gate-verdict/<tree hash>` with `gate-tails/` — per-tree verdict and failing tails — DOES NOT FIT. The spec's section 4 rejects it because tails are cut and green legs are absent; I did not re-check that.
- `tools/lib/git_env_leaks.py` (`git_env_leaks_py`), or in-kit `product_tests.derive_git_env` as `keep_tails.py#run_git` uses it — git child environment — NOT USED. `attr_cache.py#run_git` passes the ambient environment through. I did not test whether a leaked `GIT_*` variable reaches it.

Behaviour 2, removing cache directories past their age
- `tools/lib/owned_scratch.py#remove_tree` (`remove_tree_py`) — deleting one aged directory, read-only files included — EXTENDED, through the marked canonical block (since 78d630f15f).
- `tools/lib/history_store.py#HistoryStore.remove_aged` — 30-day mtime prune, at most once a day by a `pruned` stamp, over two-character shards — DUPLICATE. `attr_cache.py#remove_aged` has the same name, 30-day and one-day constants, stamp name and shard test. It differs in removing `<sha>` directories instead of files, stamping after the walk instead of before, and raising on an I/O error instead of skipping it.
- `tools/run-gates/run-gates.sh` reuse cache prune (`cut = time.time() - 30 * 86400`, tools/run-gates/run-gates.sh@678e4c65:6441) — the same 30-day shard walk — DUPLICATE, same kit, inline. It has no daily stamp and removes files. It runs just above the new caller.
- `tools/run-gates/run-gates.sh` per-tree verdict prune (`VERDICT_GRACE_DAYS=30`) and tail sweep (`TAIL_GRACE_S`) — age-based removal that keeps whatever a retained run record names — RELATED, and arguably the better policy. Since TOOL-dEarlyRed-9 an entry is admitted only while its run record exists, and `GATE_RUN_KEEP` defaults to 5 per run root, so entries whose record was swept can only miss, yet stay on disk for up to 30 days.
- `tools/run-gates/verdict_backends.py#remove_stale_signer_temps` — age sweep of signer temps under the common dir — RELATED, NOT A FIT. One flat glob of files with a one-day grace.

**Index:** 678e4c65

seam: tools/lib/history_store.py
(This is the seam behaviour 2 should extend. Behaviour 1's is `tools/run-gates/run-gates.sh#derive_attribution`, already extended.)

## Evidence

Rows, per the row contract:
- attribution verdict cache and its caller · read `attr_cache.py` whole, `derive_attribution` and the write block; compared them with the reuse cache, held-tier records, per-tree verdict, `history_store.py` and `template_cache.py`; searched for atomic writers, `.leg` readers, run-record finders and key derivations · seam · extends `derive_attribution`, the run record, `rowhashes` and `write_normaliser`; no existing store fits whole, but the atomic writer and rule 5's comparison are repeated, and the leg-row reader and worktree walk partly so
- removal of cache directories past their age · searched `tools`, `.githooks` and `skills` for `st_mtime`, `-mtime`, `-mmin`, `86400` and prune/sweep/aged names; read each age-based removal listed above · seam · `HistoryStore.remove_aged` is the seam and is repeated; only the deletion goes through a canonical helper

Sketched pieces: store location and sharding, key, entry format and parse, atomic write, leg-row read, run-record lookup, output digest, git child, normalise and compare, clean-tree gate, CLI and exit codes, age cut, daily stamp, directory delete. The output digest and CLI turned up nothing worth extending.

Census of age prunes over stores in the common dir:
- Age bound: 30 days (4 of 5: history store, reuse cache, per-tree verdict, attribution cache); outlier the tails at 7 days.
- Daily `pruned` stamp: 2 of 5 (history store, attribution cache).
- Keep-set from retained runs: 2 of 5 (per-tree verdict, tails).

On the spec's reuse audit (TOOL-dEarlyRed-5, section 10):
- It sets `tools/unattended/history_store.py` aside as another kit's module that a copy-installed run-gates kit cannot import. The import point holds, but that file is itself a copy: the canonical is `tools/lib/history_store.py`, carried byte-identical by two kits under the parity row in `tools/lib/resolve-python.test.sh`. So the house route is a marked canonical block.
- It names neither `held_halves.write_replace` nor the two existing 30-day prunes as a seam for the removal.

Smallest changes that would end the repeats, for the caller to judge: import `held_halves.write_replace`; extract the rule 5 compare helper; extract one aged-prune block that takes the root, the age and whether it removes files or directories.

Limits:
- Static reading only; I ran no gate or test and wrote nothing in the repository.
- `tools/codebase-map/reuse_lookup.py`, which the spec cites, does not exist in this tree, so I did not repeat its query.
- Seven dEarlyRed spec files, unit 5's included, have uncommitted edits that were not in the session's opening git status. I read unit 5's spec in that working state.
