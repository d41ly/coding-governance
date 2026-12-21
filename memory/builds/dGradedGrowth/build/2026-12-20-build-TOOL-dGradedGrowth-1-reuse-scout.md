# Reuse scout — TOOL-dGradedGrowth-1, its return

**Serves:** research TOOL-dGradedGrowth-1
**Caused-by:** TOOL-dGradedGrowth-1
**Answers:** memory/builds/dGradedGrowth/prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-reuse-scout.md task-sha=bc34ab260c20

The return of the gov-reuse-scout dispatched from
`memory/builds/dGradedGrowth/prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-reuse-scout.md`, run
direct/a7a93fdd9efea5592. It ran at the close, after the unit was built, so it reports duplicates and
informed no design. Its field labels are headings and its line citations name functions; nothing else is changed.

outcome: seam

Paths are relative to the repository root, this run's worktree. I searched and read only; I ran no test and changed no file.

**Short answer**
- **Ownership (`check_source_owned`):** repeats seams the house already has. The closest is a canonical library, `tools/lib/home_graded.py`, which the spec's reuse audit does not name.
- **Growth (`read_base_source`, `measure_role_growth`):** extends the compare-base seam. The blob read inside it repeats existing readers, but its absent-or-failed distinction is new.

## Matches

Behaviour 1, `check_source_owned`
- `tools/lib/home_graded.py` (`derive_home_graded`) — does a path still hold the bytes gov installed, per `.governance/install.json` — **duplicate in purpose, not drop-in.** It is the canonical block, inlined in `tools/gate-lint/sh_hygiene.py`, `tools/lexicon/lexicon.py` and `tools/memory-tree/check-arms.py`, so a shipped checker can carry it. The differences are under evidence.
- `tools/policy/policy.py` (`derive_census_tree`) — is this tree gov's source or an adopter — **duplicate of the `mode == "source"` test.** It is reachable in process, because the growth rule already uses `sys.modules["budgets"].policy`. It is stricter: a source-mode receipt with no govkit registry is a `Refusal`, and arm 55's bare `{"mode": "source"}` fixture would hit that.
- `tools/run-gates/check-receipt.py` (`read_receipt`, `check_engine_rows`, `derive_source_rows`) — compare a file with its receipt row's `sha256`, tolerating line endings — **duplicate of the comparison.** It ships to adopters, but as a leg script. It settles line endings through the target's clean filter and `oid`, not by hashing three forms.
- `tools/govkit/govkit.py` (`check_render_edited`) — has an installed file been edited, line endings aside — **same algorithm:** raw, LF-folded and CRLF forms hashed against the recorded value. It is gov-only, so a shipped checker cannot call it.
- `tools/lib/render-doc.sh` — treat a source-mode receipt specially — another inline `mode == "source"` reader, also present in `tools/memory-tree/adopt-memory-tree.sh` and `tools/unattended/adopt-unattended.sh`. No shared helper owns the test.

Behaviour 2, `read_base_source` and `measure_role_growth`
- `tools/lib/compare_base.py` (`resolve_compare_base`) — which revision to compare against — **extended correctly.** It is called through the policy kit's copy, with no new base rule.
- `tools/policy/policy.py` (`read_blob_at`) — read `<rev>:<path>` — **partial duplicate.** It is in the module already loaded and strips git's leaked environment variables. It answers None for any git failure, so it cannot tell absent from failed.
- `tools/roles/roles_lib.py` (`read_head_text`) — read `<rev>:<path>` — **partial duplicate inside the same kit**, already imported as `lib`. It unsets `GIT_` variables and has the same None-for-everything limit.
- `tools/memory-tree/tree_lib.py` (`read_blobs_at`) — read `<rev>:<path>` in a batch — **partial duplicate.** Its docstring calls it "THE one `<rev>:<path>` bytes reader", and roles declares `memory-tree` in `requires`. A failed call is `OSError`, but a `missing` reply is None.
- `tools/memory-tree/ratchet.py` (`read_base_paths`) — list the paths at the base — sibling `ls-tree` idiom. It lists the whole tree and is bound to the ledger run, so it is not a fit.
- `tools/lib/legacy_ledger.py` (`compare_to_base`) — refuse a value that grew since the base — nearest growth rule. It compares registered ledger rows, not a file's size, so it is not a fit without a role-size ledger.
- `tools/drift-audit/drift_report.py` (`ratchet_findings`) — refuse a weakened value against the base — compares one keyed scalar in a file, so it is not a fit.
- `tools/govkit/upgrade_steps.py` (`blob_at`) and `tools/lib/history_store.py` (`BatchReader`) — revision-blob readers — the first is gov's deployer and the second is built for many reads, so neither suits one read here.

**Index:** aa841ce0

seam: tools/lib/home_graded.py

## Evidence

### Rows
- `check_source_owned` · index read whole; every `install.json`, `gov_oid` and `"mode": "source"` reader under tools/ and skills/ searched; the five matches above opened · **seam** · repeats `derive_home_graded`'s question, `derive_census_tree`'s source test and `check_render_edited`'s three-form hash; extends none of them in code.
- `read_base_source`, `measure_role_growth` · `git show`, `cat-file`, `ls-tree`, `resolve_compare_base` and growth or shrink rules searched across tools/; the matches above opened · **seam** · extends `resolve_compare_base`; repeats the blob read; the listing-first absence test and the role-size measure have no existing equivalent.

### The reuse audit
Section 10 of `memory/builds/dGradedGrowth/spec/2026-12-20-spec-TOOL-dGradedGrowth-1.md` says that for ownership "no existing seam fits", because the deployer's comparison lives in govkit, which adopters do not receive. That is true of govkit. The audit names neither `home_graded.py` nor `check-receipt.py`. It does cite `derive_census_tree`'s source test as reused, but the code spells the test again and does not call it.

### Why `derive_home_graded` is not a straight swap
- **No receipt or an unreadable one:** it answers the empty set, so everything is graded. `check_source_owned` answers "not graded".
- **Which rows count:** it needs an `engine` row with `oid` equal to `gov_oid`. `check_source_owned` accepts any row for the path with a `sha256`. So a file whose update merged local edits, its row re-stamped, reads as kit-owned here but stays graded there. The comment at the call site names that merge case as unchecked.
- **Cost:** it spawns one `git hash-object`. The unit deliberately asks ownership before any git call.
- **Agreement:** gov's source-mode rows carry no hash, so both end up grading gov's own sources.

Calling it would therefore change behaviour. Whether to inline it, widen it or record why not is the caller's decision.

### What is new in `read_base_source`
`git show` fails alike for an absent path and a lost object, so it lists first. It then separates three states: file present, kit present without the file, and no kit at the base. None of the readers above gives those three answers. Only the final `show` call overlaps them.

### One difference to check (from reading, not reproduced)
`read_base_source` runs git with the inherited environment. `read_blob_at` and `read_head_text` strip git variables, as do two other git calls in `check_roles.py`. An inherited `GIT_DIR` could point the base read at another repository. The `resolve_compare_base` call beside it does not strip them either; `policy.py` has `run_without_git_env` for that case.

### Pieces sketched and searched
Receipt path constant, receipt parse, source-mode test, row lookup, line-ending-tolerant hash, base resolution, base listing, blob read, git failure text, size measure, growth comparison, and the not-graded reasons. The size measure builds on `roles_lib.FRONT_MATTER_RE`; I found no other measure that drops a `budget` key.

Not searched: `memory/` records beyond this unit's own spec and build files. The index reports no reuse entries (`*.reuse.toml`) in this repository.
